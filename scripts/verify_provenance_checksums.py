#!/usr/bin/env python3
"""
Cryptographic SHA-256 Provenance & Integrity Verifier for CondyleSwitch.

Allows peer reviewers and editors holding the confidential Editorial Manager
supplementary files (Supplementary_Tables_S1-S10.xlsx, Supplementary_Data_S1.zip,
Supplementary_Movie_S1..S3.mp4) to verify byte-for-byte non-tampering against
the locked SHA-256 manifest without exposing unpublished secondary drug/variant
tables publicly prior to manuscript acceptance.

Usage:
  python scripts/verify_provenance_checksums.py
  python scripts/verify_provenance_checksums.py --supplementary-dir /path/to/2_Supplementary_Files
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify SHA-256 provenance of CondyleSwitch supplementary archives.")
    parser.add_argument("--supplementary-dir", type=str, default=None, help="Directory containing Editorial Manager supplementary files")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    manifest = json.loads((repo_root / "data" / "SHA256_AUDIT_MANIFEST.json").read_text(encoding="utf-8"))

    print("==========================================================================")
    print(" CondyleSwitch | Cryptographic SHA-256 Peer-Review Provenance Audit")
    print("==========================================================================")
    ens = manifest["locked_ensemble_summary"]
    print(f" Locked Single-Cell Compendium : {ens['cross_species_scrna_total_cells']:,} cells")
    print(f" Unbiased Ser/Thr Kinome Screen: {ens['unbiased_human_ser_thr_kinome_screened']} human kinases")
    print(f" Dual-Engine AF3 x Boltz-2     : {ens['dual_engine_af3_boltz2_total_models']} all-atom structures")
    print(f" 37.0 C Saline Explicit-Water  : {ens['explicit_water_37C_saline_md_total_ns']:.1f} ns total (12 x 15.0 ns)")
    print("--------------------------------------------------------------------------")
    print(" Locked Editorial Manager Confidential File Digests (SHA-256):")

    supp_dir = Path(args.supplementary_dir) if args.supplementary_dir else None
    all_ok = True
    for entry in manifest["editorial_manager_confidential_files"]:
        fn = entry["filename"]
        expected = entry["sha256"]
        mb = entry["size_bytes"] / (1024 * 1024)
        status = "LOCKED DIGEST"
        if supp_dir is not None:
            candidate = supp_dir / fn
            if candidate.exists():
                actual = sha256_file(candidate)
                if actual == expected:
                    status = "VERIFIED MATCH"
                else:
                    status = "MISMATCH"
                    all_ok = False
            else:
                status = "FILE NOT IN DIR"
                all_ok = False
        print(f"   [{status:14s}] {fn:34s} ({mb:6.2f} MB) | {expected[:16]}...{expected[-8:]}")

    print("--------------------------------------------------------------------------")
    print(" 37.0 C Physiological Saline (0.15 M NaCl) MD Occupancy Summary:")
    for r in ens["explicit_water_37C_saline_md_runs"]:
        if r["state"] in ("PHOS", "ALA_MUT"):
            print(f"   {r['run_id']:28s} | mean dist = {r['mean_pocket_salt_bridge_dist_A']:6.2f} A | <3.5 A clamp = {r['salt_bridge_3_5A_occupancy_pct']:5.1f}%")
    print("==========================================================================")
    if supp_dir is not None and not all_ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
