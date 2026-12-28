<div align="center">

<img src="./assets/hero_banner.png" alt="CondyleSwitch — 3D All-Atom Protein Folding & Single-Cell BioSwitch Atlas" width="100%" />

<br/>

[![Target Journal](https://img.shields.io/badge/Manuscript-eBioMedicine%20(Submitted)-0284c7?style=flat-square)](#)
[![Folding Engines](https://img.shields.io/badge/All--Atom%20Folding-AlphaFold%203%20%C3%97%20MIT%20Boltz--2-38bdf8?style=flat-square)](#interactive-3d-protein-folding-showcase--process-dynamics)
[![Explicit-Water MD](https://img.shields.io/badge/OpenMM%20MD-37.0%20%C2%B0C%20%C2%B7%200.15%20M%20NaCl%20(180%20ns)-f59e0b?style=flat-square)](#interactive-3d-protein-folding-showcase--process-dynamics)
[![TRIPOD+AI](https://img.shields.io/badge/TRIPOD%2BAI-Zero--Leakage%20Blind%20Human%20Validation-14b8a6?style=flat-square)](#one-command-reviewer-reproducibility-zero-dependencies--01-s)
[![Data Protection](https://img.shields.io/badge/Access%20Tier-Staged%20Peer--Review%20%2B%20SHA--256%20Verified-6366f1?style=flat-square)](#staged-peer-review-data-protection--cryptographic-provenance)

<h3>
  <a href="https://lvziming0825.github.io/CondyleSwitch/">Launch Interactive 3D WebGL Protein Viewer (3Dmol.js)</a>
  &nbsp;&middot;&nbsp;
  <a href="./docs/index.html">Offline Standalone Viewer (<code>docs/index.html</code>)</a>
  &nbsp;&middot;&nbsp;
  <a href="#one-command-reviewer-reproducibility-zero-dependencies--01-s">1-Command Blind Validation</a>
  &nbsp;&middot;&nbsp;
  <a href="https://github.com/lvziming0825/CondyleSwitch/releases/tag/v1.0.0-peer-review">Download Supplementary Data S1 (10.17 MB)</a>
</h3>

</div>

---

## Overview

**CondyleSwitch** is the companion structural systems-biology and zero-leakage translational verification repository for our study:

> **The pubertal female mechano-estrogen Ser/Thr kinome switch in condylar resorption: salivary triage and preclinical kinase blockade**  
> **Fengcong Wang, MSc**<sup>1,2,3,&dagger;,&#42;</sup> and **Yang Lyu, MEng**<sup>4,&dagger;</sup>  
> <sup>1</sup>Department of Orthodontics, Jinan Stomatological Hospital, Jinan, China &middot; <sup>2</sup>Shandong Provincial Health Commission Key Laboratory of Oral Diseases and Tissue Regeneration &middot; <sup>3</sup>Shandong Medical and Pharmaceutical University &middot; <sup>4</sup>Independent Researcher, Jinan, China

Idiopathic condylar resorption (ICR) disproportionately strikes adolescent and young females during pubertal orthodontic or orthognathic loading. **CondyleSwitch** integrates **1-Mb `AlphaGenome 2` single-cell regulatory genomics**, **cross-species mandibular condyle scRNA-seq (`131,030` cells)**, **unbiased `372`-kinase human Ser/Thr kinome screening**, **dual-engine all-atom protein co-folding (`AlphaFold 3` &times; `MIT Boltz-2`)**, **`37.0 °C` physiological saline (`0.15 M NaCl`) explicit-water molecular dynamics (`180 ns`)**, and a **pre-locked `TRIPOD+AI`-compliant Mechano-Phospho-Necroptosis Index (`MPNI`)** evaluated in a single blind pass across human surgical TMJ tissue, mechanically overloaded jaw MSCs, and non-invasive whole saliva.

> [!IMPORTANT]
> **Strict Experimental vs. Clinical Boundary:** All co-folded kinase–ligand complexes (`MAPK14`–`ARRY-797`, `RIPK1`–`GSK2982772`, `GSK3B`–`Tideglusib`) and `TLRS v2` rankings constitute **mechanistic structural proof-of-concept and preclinical tool-compound prioritization strictly for *ex vivo* and animal testing**, not clinical treatment guidelines or off-label human prescribing recommendations.

---

## Interactive 3D Protein-Folding Showcase & Process Dynamics

> **Technical Note on GitHub 3D Rendering:** GitHub sanitizes `<script>` and WebGL `<canvas>` tags inside Markdown files for security. We therefore pair **auto-playing 3D process animations (`assets/*.gif`) + compressed `720p` process videos (`assets/*_720p.mp4`) directly below** with a **zero-install standalone `3Dmol.js` WebGL application ([`docs/index.html`](./docs/index.html))**, allowing interactive 360&deg; rotation, residue inspection, and pocket-surface toggling either online via GitHub Pages or locally by opening `docs/index.html` in any browser.

### 1. Dual-Engine All-Atom Co-Folding Concordance (`AlphaFold 3` vs. `MIT Boltz-2`)

Independent all-atom folding engines converge within **`0.33–0.65 Å` kinase catalytic-domain C&alpha; RMSD** across core Ser/Thr phospho-switches, revealing electrostatic oxyanion clamps (`2.42–3.14 Å`) that dock intrinsically disordered substrate phospho-motifs (`SOX9 pSer219/pThr236`, `MLKL pThr357/pSer358`, `RIPK1 pSer320`, `RUNX2 pSer294/pSer312`) into basic priming triads.

<div align="center">
  <img src="./assets/anim_01_dual_engine_folding.gif" alt="Dual-Engine AlphaFold 3 vs MIT Boltz-2 3D Folding Superposition" width="84%" />
  <br/>
  <sub><b>Process Animation 1</b> &middot; Dual-engine 3D all-atom superposition &amp; oxyanion salt-bridge clamps (Figure 5). <a href="./assets/Movie_S1_DualEngine_Folding_720p.mp4"><b>Download / Inspect 720p HD Process Video (4.4 MB MP4)</b></a></sub>
</div>

---

### 2. Physiological `37.0 °C` Explicit-Water Saline (`0.15 M NaCl`) Molecular Dynamics

To rule out static folding artifacts, **`12 × 15 ns` (`180 ns` total) explicit-water `AMBER14/TIP3P-FB` MD trajectories at `37.0 °C` (`310.15 K`, `0.15 M NaCl`)** demonstrate **`98.8%–100.0%` persistent `< 3.5 Å` salt-bridge occupancy** in phosphorylated complexes, whereas matched `Ser/Thr → Ala` loss-of-phosphorylation mutants rapidly dissociate (`0.0%` clamp occupancy; pocket separation `7.28–23.70 Å`).

<div align="center">
  <img src="./assets/anim_02_37C_saline_md_clamp.gif" alt="37.0 C Physiological Saline MD Phospho-Clamp vs Alanine Dissociation" width="84%" />
  <br/>
  <sub><b>Process Animation 2</b> &middot; 37.0 &deg;C explicit-water MD trajectory contrast: persistent phosphorylated clamp vs. <code>Ser/Thr &rarr; Ala</code> dissociation (Figure 5e&ndash;f). <a href="./assets/Movie_S2_37C_Saline_MD_720p.mp4"><b>Download / Inspect 720p HD Process Video (2.4 MB MP4)</b></a></sub>
</div>

---

### 3. Preclinical Orthogonal Tool-Compound 3D Pocket Co-Folding

Structure-guided `MIT Boltz-2` co-folding confirms high-confidence (`ipTM 0.903–0.985`) active-site engagement of orthogonal preclinical chemical probes (`ARRY-797` in `MAPK14` DFG-out cleft, `GSK2982772` in `RIPK1` allosteric back-pocket, and `Dabrafenib` as an ATP-competitive `RIPK3` mechanistic probe) alongside orthodontic bone-remodeling safety filtering (`TLRS v2`).

<div align="center">
  <img src="./assets/anim_03_preclinical_pockets.gif" alt="Preclinical Kinase Blockade 3D Pocket Co-Folding" width="84%" />
  <br/>
  <sub><b>Process Animation 3</b> &middot; All-atom co-folded 3D binding pockets of preclinical Ser/Thr kinase tool probes (Figure 7b&ndash;e). <a href="./assets/Movie_S3_Preclinical_Pockets_720p.mp4"><b>Download / Inspect 720p HD Process Video (6.4 MB MP4)</b></a></sub>
</div>

---

## One-Command Reviewer Reproducibility (Zero Dependencies, `< 0.1 s`)

Reviewers can deterministically recompute every human external blind validation metric reported in **Figure 6b–d** directly from the permanently frozen non-human mammalian `MPNI` parameter vector ([`data/mpni_frozen_weights.json`](./data/mpni_frozen_weights.json), `N = 50` mammalian training samples, **zero** human training exposure) using only Python 3's standard library:

```bash
python scripts/verify_mpni_blind_cohorts.py
```

**Expected Deterministic Console Output:**

```text
==========================================================================
 CondyleSwitch | Pre-Locked Mammalian MPNI Blind Human Verifier (TRIPOD+AI)
==========================================================================
 Non-Human Mammalian Training Samples : 50 (GSE276088, GSE280821, GSE303194, GSE276978)
 Human Samples Used in Training       : 0 (Strict Zero-Leakage Firewall)
 Nested Leave-One-Cohort-Out Mean AUC : 0.8134 (1,000-perm p = 0.001)
 Inductive Single-Patient Max |Delta| : 0.000006 (Exact Analytic Match)
--------------------------------------------------------------------------
 Single-Pass Blind Human Cohort Reproduction (N = 30):
   1. Surgical TMJ Tissue Full MPNI (GSE205389, n=10)              -> ROC AUC = 0.9200
   2. Surgical TMJ Intracellular Necroptosis Axis (n=10)           -> ROC AUC = 1.0000
   3. Human Jaw MSC Mechanical Overload Full MPNI (GSE247273, n=6) -> ROC AUC = 1.0000
   4. Non-Invasive Whole-Saliva Shed Sub-Axis (GSE289871, n=14)    -> ROC AUC = 0.9184
   5. Salivary Stage Severity Trend (Healthy -> Moderate -> Late)  -> Spearman rho = +0.664
==========================================================================
 [PASS] All manuscript Figure 6b-d blind validation metrics verified.
```

---

## Staged Peer-Review Data Protection & Cryptographic Provenance

To balance **uncompromised peer-review auditability** with **pre-acceptance anti-scooping protection** of unpublished secondary drug-repurposing leads and variant catalogs, **CondyleSwitch** implements a two-tier staged disclosure architecture aligned with *The Lancet / eBioMedicine* data-sharing standards:

1. **Publicly Verifiable in This Repository Today:**
   - The **3 primary main-figure 3D atomic coordinate models** ([`structures/`](./structures/)) and interactive WebGL viewer ([`docs/index.html`](./docs/index.html)).
   - The **complete `Supplementary_Data_S1.zip` 3D structural archive (`10.17 MB`, `102` files)** — hosted directly as a single-file [**GitHub Release asset (`v1.0.0-peer-review`)**](https://github.com/lvziming0825/CondyleSwitch/releases/download/v1.0.0-peer-review/Supplementary_Data_S1.zip) (avoiding Editorial Manager multi-file `.zip` auto-extraction), containing top-ranked official Google DeepMind `AlphaFold 3` and multi-seed `MIT Boltz-2` structures across all `18` paired triad states (`UNMOD / PHOS / ALA_MUT`), all `19` co-folded kinase–ligand pockets, `7` binary PyMOL `.pse` sessions (`Figure 5` and `Figure 7`), and the frozen `TRIPOD+AI` `MPNI` parameter package.
   - The **complete frozen `MPNI` mathematical weights** ([`data/mpni_frozen_weights.json`](./data/mpni_frozen_weights.json)), aggregated 3-cohort human blind module scores ([`data/human_3cohorts_blind_module_scores.csv`](./data/human_3cohorts_blind_module_scores.csv)), and zero-dependency analytical verifier ([`scripts/verify_mpni_blind_cohorts.py`](./scripts/verify_mpni_blind_cohorts.py)).
   - Compressed `720p` process videos and looping 3D trajectory animations ([`assets/`](./assets/)).
2. **Confidentially Deposited in *eBioMedicine* Editorial Manager & Cryptographically Locked via `SHA-256`:**
   - To prevent premature target scooping prior to formal acceptance, the exhaustive `56`-compound `TLRS v2` screening matrix, full `133`-variant `AlphaGenome 2` catalog, and full `177`-pair Ser/Thr kinome table (`Supplementary_Tables_S1-S10.xlsx`), together with `Supplementary_Appendix.pdf` and full-resolution `2.5K QHD` `Supplementary_Movie_S1–S3.mp4`, are provided directly to *eBioMedicine* editors and peer reviewers via Editorial Manager.
   - Every supplementary archive (both the public `Supplementary_Data_S1.zip` Release asset and the Editorial Manager deposits) is cryptographically locked in [`data/SHA256_AUDIT_MANIFEST.json`](./data/SHA256_AUDIT_MANIFEST.json). Reviewers can verify byte-for-byte authenticity in one command:

```bash
python scripts/verify_provenance_checksums.py --supplementary-dir /path/to/Supplementary_Files
```

| Peer-Review Supplementary Archive | File Size | Locked `SHA-256` Digest (Prefix...Suffix) | Availability Tier |
| :--- | :---: | :--- | :--- |
| `Supplementary_Data_S1.zip` | 10.17 MB | `56f985bb8e16747c...aca2d66cf40d` | [**Public GitHub Release (`v1.0.0-peer-review`)**](https://github.com/lvziming0825/CondyleSwitch/releases/download/v1.0.0-peer-review/Supplementary_Data_S1.zip) |
| `Supplementary_Tables_S1-S10.xlsx` | 0.21 MB | `d20e5bba4a940912...6d4608b8d11e` | Confidential Editorial Manager Deposit |
| `Supplementary_Appendix.pdf` | 1.21 MB | `95509de8bd8ba1be...2354caa4b2a8` | Confidential Editorial Manager Deposit |
| `Supplementary_Movie_S1.mp4` | 47.74 MB | `5becd9034b0bc080...a74cb54f7915` | Confidential Editorial Manager Deposit |
| `Supplementary_Movie_S2.mp4` | 25.39 MB | `68d7e52884d6dfaf...c313efb27d26` | Confidential Editorial Manager Deposit |
| `Supplementary_Movie_S3.mp4` | 68.54 MB | `9c611ce7441f8174...25ea53462ecf` | Confidential Editorial Manager Deposit |

Upon formal manuscript acceptance, the complete `Tables S1–S10` CSV datasets will also be unlocked in this repository under a permanent Zenodo `v1.0.0` DOI.

---

## Repository Structure

```text
CondyleSwitch/
├── assets/
│   ├── hero_banner.png                         # 3D dual-engine folded GSK3B-SOX9 studio banner
│   ├── anim_01_dual_engine_folding.gif         # Inline 3D AF3 vs Boltz-2 superposition animation
│   ├── anim_02_37C_saline_md_clamp.gif         # Inline 37.0 C explicit-water MD clamp animation
│   ├── anim_03_preclinical_pockets.gif         # Inline 3D preclinical pocket co-folding animation
│   ├── Movie_S1_DualEngine_Folding_720p.mp4    # Compressed 720p HD process video S1
│   ├── Movie_S2_37C_Saline_MD_720p.mp4         # Compressed 720p HD process video S2
│   └── Movie_S3_Preclinical_Pockets_720p.mp4   # Compressed 720p HD process video S3
├── docs/
│   ├── index.html                              # Zero-install 3Dmol.js interactive WebGL 3D viewer
│   └── structures_showcase.js                  # Embedded showcase coordinates for offline viewing
├── structures/
│   ├── GSK3B_SOX9_pSer219_pThr236_AF3.cif      # Primary Showcase 1: GSK3B-SOX9 phospho-degron clamp
│   ├── RIPK3_MLKL_pThr357_pSer358_AF3.cif      # Primary Showcase 2: RIPK3-MLKL executioner clamp
│   └── MAPK14_ARRY797_CoFolded_Boltz2.cif      # Primary Showcase 3: MAPK14-ARRY-797 co-folded pocket
├── data/
│   ├── mpni_frozen_weights.json                # Pre-locked mammalian MPNI parameters (TRIPOD+AI)
│   ├── human_3cohorts_blind_module_scores.csv  # Aggregated 4-module scores for N=30 blind human samples
│   └── SHA256_AUDIT_MANIFEST.json              # Cryptographic SHA-256 digests & 37.0 C MD audit log
├── scripts/
│   ├── verify_mpni_blind_cohorts.py            # Zero-dependency <0.1s reproducer of Figure 6b-d
│   └── verify_provenance_checksums.py          # Reviewer SHA-256 integrity verifier for EM archives
└── LICENSE                                     # Staged Peer-Review & Non-Commercial Academic Notice
```

---

## Attribution & Software Acknowledgments

- Three-dimensional macromolecular ray-tracing and structural superpositions were rendered using Open-Source **PyMOL** (Schr&ouml;dinger, LLC; <https://www.pymol.org/>) and interactive WebGL molecular graphics via **3Dmol.js** (Rego &amp; Koes, *Bioinformatics* 2015).
- All-atom biomolecular structure predictions utilize **AlphaFold 3** (Abramson et al., *Nature* 2024; subject to AlphaFold Server Terms of Use) and **MIT Boltz-2** (Passaro et al., 2025), solvated and equilibrated in **OpenMM 8.4** (`AMBER14/TIP3P-FB`).
