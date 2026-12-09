
# PARP1 Molecular Docking and Inhibitor Comparison Using AutoDock Vina

## Project Overview

This project investigates the binding of two known PARP1 inhibitors, olaparib and niraparib, using structure-based molecular docking and protein–ligand interaction analysis.

The workflow combines AutoDock Vina, Meeko, RDKit, PDBFixer, OpenMM, and PyMOL to prepare molecular structures, predict ligand binding poses, validate docking accuracy, and visualize interactions within the PARP1 binding pocket.

Olaparib redocking was validated against its experimentally determined crystallographic pose. Niraparib was then docked into the same prepared receptor to explore similarities and differences in predicted binding-pocket interactions.

This project is intended as a computational structural bioinformatics and drug-discovery portfolio study. It does not establish experimental binding affinities or clinical efficacy.

## Research Objectives

1. Prepare the human PARP1 structure for molecular docking.
2. Validate the docking protocol by redocking crystallographic olaparib.
3. Dock niraparib into the same PARP1 receptor structure.
4. Compare predicted docking scores and nearby protein residues.
5. Investigate potential hydrogen-bond interactions.
6. Generate molecular visualizations and document the findings.
7. Preserve the inputs, outputs, and available scripts for reproducibility.

## Protein Structure and Preparation

**Target protein:** Human poly(ADP-ribose) polymerase 1 (PARP1)

**PDB ID:** 7AAD

**Reference ligand:** Olaparib (ligand identifier 09L)

**Selected receptor:** Chain A

The original crystal structure was obtained from the RCSB Protein Data Bank.

Protein and ligand coordinates were separated for preparation. Missing side-chain atoms in PARP1 Chain A were reconstructed using PDBFixer.

The repaired receptor was subsequently prepared with Meeko and converted into PDBQT format for AutoDock Vina.

The crystallographic coordinates of olaparib were retained as the experimental reference for redocking validation.

### Prepared molecular files

- `data/raw/7AAD.pdb` — Original crystal structure.
- `data/prepared/parp1_chainA_repaired.pdb` — Repaired receptor coordinates.
- `data/prepared/parp1_chainA.pdbqt` — Prepared docking receptor.
- `data/prepared/olaparib_09L_A_crystal.sdf` — Experimental olaparib reference coordinates.
- `data/prepared/olaparib_09L_A.pdbqt` — Prepared olaparib ligand.
- `data/raw/niraparib_pubchem_3d.sdf` — PubChem-generated niraparib 3D structure.
- `data/prepared/niraparib.pdbqt` — Prepared niraparib ligand.

The prepared molecular files are included in the repository so docking can be repeated without rebuilding the receptor from the original crystal structure.

## Molecular Docking Methodology

Docking was carried out using the AutoDock Vina Python interface.

The same prepared PARP1 receptor, docking box, scoring function, and search settings were used for both inhibitors.

### Docking configuration

| Parameter | Value |
|---|---|
| Receptor | PARP1 Chain A |
| Center X | 11.225 Å |
| Center Y | 42.263 Å |
| Center Z | 8.120 Å |
| Box size X | 27 Å |
| Box size Y | 18 Å |
| Box size Z | 20 Å |
| Exhaustiveness | 16 |
| Number of poses | 10 |
| Random seed | 42 |
| Scoring function | AutoDock Vina |

The docking configuration is also recorded in:

`config/olaparib_redocking.txt`

The docking search box was positioned around the olaparib binding pocket identified in the crystal structure.

### Ligand preparation considerations

Olaparib was prepared from coordinates associated with its experimentally observed binding pose in PDB 7AAD.

Niraparib was prepared from a PubChem-generated 3D conformer rather than an experimentally determined PARP1-bound structure.

Hydrogen atoms were added during ligand preparation, and Meeko was used to generate the docking-compatible ligand representations.

These starting structures and preparation choices are not equivalent. Ligand protonation, tautomeric states, conformer selection, and receptor flexibility can affect the resulting docking poses and scores.

Consequently, comparisons between the two inhibitors should be interpreted as exploratory computational observations rather than direct measurements of relative pharmacological potency.

## Results

### 1. Olaparib Redocking Validation

Olaparib was redocked into the prepared PARP1 receptor and compared with its experimentally observed crystallographic coordinates.

The best-scoring redocked pose produced:

- **AutoDock Vina score:** -14.178 kcal/mol
- **Crystal-pose heavy-atom RMSD:** 0.426 Å
- **Generated docking poses:** 10

The RMSD was calculated using RDKit without structural superposition, with chemically equivalent atom mappings considered by the calculation.

The best pose reproduced the experimental binding orientation within the commonly used redocking validation threshold of 2 Å.

This result supports the ability of the selected docking setup to reproduce the crystallographic olaparib pose under the tested conditions.

![Olaparib redocking RMSD](figures/olaparib_redocking_rmsd.png)

![Crystal versus redocked olaparib](figures/olaparib_crystal_vs_redocked_3d.png)

### 2. Olaparib and Niraparib Docking Comparison

Both inhibitors were docked into the same PARP1 receptor using the same docking box and search parameters.

| Measurement | Olaparib | Niraparib |
|---|---:|---:|
| Best Vina score (kcal/mol) | -14.178 | -10.093 |
| PARP1 residues within 4 Å | 19 | 11 |

Residue-contact analysis identified:

- 11 PARP1 residues contacted by both predicted ligand poses.
- 8 additional residues within 4 Å of olaparib but not niraparib.
- No niraparib-only residues under the selected 4 Å contact criterion.

The 11 shared residues were:

- ALA880
- ALA898
- ASP766
- ASP770
- GLY863
- HIS862
- PHE897
- SER904
- TRP861
- TYR896
- TYR907

The comparison indicates that both ligands occupy overlapping regions of the PARP1 binding pocket.

However, docking scores are approximate scoring-function outputs and should not be interpreted as experimentally measured binding free energies, dissociation constants, or inhibitor potency.

In addition, the olaparib calculation is a crystallographic redocking experiment, whereas niraparib was docked from a computationally generated starting conformer. This limits direct interpretation of the score difference.

![Olaparib and niraparib contact comparison](figures/olaparib_niraparib_contact_comparison.png)

### 3. Olaparib Binding-Pocket Analysis

Residue-proximity analysis identified 19 PARP1 residues within 4 Å of the best-scoring redocked olaparib pose.

Potential polar contacts were investigated using ligand and protein atom distances.

Four chemically plausible hydrogen-bond candidates were identified for further geometric assessment.

Hydrogen positions were modeled using OpenMM. The resulting donor–hydrogen–acceptor angles were evaluated using a preliminary 120° angular criterion.

### 4. Potential Hydrogen-Bond Geometry

| Residue | Protein atom | Distance (Å) | Modeled angle | Interpretation |
|---|---|---:|---:|---|
| TYR896 | Backbone N | 2.849 | 150.5° | Geometrically plausible |
| GLY863 | Backbone O | 3.002 | 157.0° | Geometrically plausible |
| GLY863 | Backbone N | 3.038 | 148.5° | Geometrically plausible |
| SER904 | OG | 2.899 | 61.2° | Not supported by the angular criterion |

Three candidate interactions satisfied the selected angular threshold.

These assignments are based on computationally modeled hydrogen positions and simplified geometric criteria. They are not experimentally confirmed hydrogen bonds.

The complete geometry values are preserved in:

`results/redocking/olaparib_hbond_geometry.csv`

![Olaparib hydrogen-bond geometry](figures/olaparib_hbond_geometry.png)

![PARP1 olaparib binding pocket](figures/parp1_olaparib_binding_pocket_closeup.png)

## Installation and Reproducibility

### Requirements

The workflow was developed in a Linux-based GitHub Codespaces environment using:

- Python 3.10
- Git
- AutoDock Vina Python package
- RDKit
- Meeko
- PDBFixer
- OpenMM
- PyMOL
- Supporting scientific Python libraries

The repository includes `requirements-lock.txt` containing the Python dependency versions recorded in the development environment.

PyMOL was installed separately as a system package.

### 1. Clone the repository

```bash
git clone https://github.com/shurajkr1412/PARP1-AutoDock-Vina-Molecular-Docking.git

cd PARP1-AutoDock-Vina-Molecular-Docking
```

### 2. Create a Python environment

Python 3.10 must be available on your system.

```bash
python3.10 -m venv .venv

source .venv/bin/activate

python -m pip install --upgrade pip
```

### 3. Install Python dependencies

```bash
python -m pip install -r requirements-lock.txt
```

The dependency file includes a Git-based PDBFixer installation, so Git must be available.

Package installation may require additional operating-system dependencies depending on the environment.

### 4. Install PyMOL on Ubuntu

```bash
sudo apt-get update

sudo apt-get install -y pymol
```

The development environment used the system Python installation to launch PyMOL.

For example:

```bash
/usr/bin/python3 -m pymol -cq scripts/visualize_binding_pocket.pml
```

PyMOL is separate from the project's Python virtual environment.

## Running the Available Analysis Scripts

Run the following commands from the repository root.

### A. Recalculate olaparib redocking RMSD

```bash
python scripts/calculate_redocking_rmsd.py
```

This script reads:

- `data/prepared/olaparib_09L_A_crystal.sdf`
- `results/redocking/olaparib_redocked.sdf`

It calculates the heavy-atom RMSD of each saved redocked pose relative to the crystal structure.

The script was tested against the existing output files and reproduced the recorded values.

**Expected RMSD for Pose 1: 0.426 Å**

This validation command reads existing structures and does not modify the docking results.

### B. Rerun molecular docking (optional)

```bash
python scripts/run_docking.py
```

This script performs docking for both olaparib and niraparib using:

- The prepared PARP1 PDBQT receptor.
- The prepared ligand PDBQT files.
- The specified docking box.
- Exhaustiveness of 16.
- Ten output poses.
- Random seed 42.

**Important:** This command writes docking outputs into the `results/` folders and can overwrite the stored PDBQT docking poses.

Rerunning docking is optional and is not required to inspect or validate the existing published results.

If you want to preserve the published outputs exactly, use a separate working copy before rerunning the docking calculations.

### C. Generate molecular visualizations (optional)

The repository includes PyMOL scripts:

```bash
/usr/bin/python3 -m pymol -cq scripts/visualize_binding_pocket.pml
```

```bash
/usr/bin/python3 -m pymol -cq scripts/visualize_polar_contacts.pml
```

These scripts load the prepared structural files and produce molecular visualizations.

They can overwrite corresponding image files when rerun.

### Scope of Reproducibility

The repository provides:

- Original and prepared molecular structures.
- The docking configuration.
- A reusable docking script.
- A tested RMSD validation script.
- PyMOL visualization scripts.
- Saved docking poses.
- Residue-contact tables.
- Hydrogen-bond geometry results.
- Research figures.

The RMSD validation script reproduces the reported values from saved SDF files.

The docking script allows docking to be repeated from the prepared PDBQT inputs.

However, the original structure-preparation operations, PDBQT-to-SDF conversion, residue-contact calculations, and modeled hydrogen-bond geometry analysis are not yet all provided as independently executable scripts.

Accordingly, this repository supports partial computational reproducibility but is not presented as a fully automated end-to-end pipeline.

## Project Structure

```text
PARP1-AutoDock-Vina-Molecular-Docking/
|
|-- config/
|   |-- olaparib_redocking.txt
|
|-- data/
|   |-- raw/
|   |-- prepared/
|
|-- results/
|   |-- redocking/
|   |-- niraparib/
|   |-- comparison/
|
|-- figures/
|
|-- scripts/
|   |-- run_docking.py
|   |-- calculate_redocking_rmsd.py
|   |-- visualize_binding_pocket.pml
|   |-- visualize_polar_contacts.pml
|
|-- requirements-lock.txt
|-- .gitignore
|-- README.md
```

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Scientific computing and scripting |
| AutoDock Vina | Molecular docking and pose scoring |
| Meeko | Receptor and ligand docking preparation |
| RDKit | Molecular handling and RMSD analysis |
| PDBFixer | Reconstruction of missing protein atoms |
| OpenMM | Hydrogen placement and structural modeling |
| Biopython | Protein structure processing |
| ProDy | Protein structure analysis |
| PyMOL | Molecular visualization |
| NumPy | Numerical analysis |
| SciPy | Scientific computation |
| Pandas | Tabular data analysis |
| Matplotlib | Research figures |

## Scientific Limitations

This project is a computational docking study and should be interpreted within the following limitations.

1. **Docking scores are predictions.** AutoDock Vina scores are approximate scoring-function estimates rather than experimental binding free energies or biological activity measurements.

2. **Starting ligand structures differ.** Olaparib was redocked using crystallographic coordinates, whereas niraparib was prepared from a PubChem-generated 3D conformer.

3. **Protonation and tautomeric states matter.** The assumed ligand and receptor states were not systematically evaluated across physiological or alternative protonation conditions.

4. **Receptor flexibility was limited.** Docking used one prepared PARP1 receptor structure without an extensive receptor-ensemble analysis.

5. **Missing protein atoms were reconstructed.** Repaired side-chain coordinates were generated computationally and may influence local protein–ligand contacts.

6. **Hydrogen bonds are modeled candidates.** The reported polar interactions depend on the selected hydrogen positions and geometric thresholds.

7. **The docking search was limited.** Only one receptor structure and one main set of docking parameters were evaluated.

8. **No experimental validation was performed.** The project did not measure enzyme inhibition, dissociation constants, cellular activity, pharmacokinetics, or clinical response.

9. **The workflow is not completely automated.** Some original preparation and interaction-analysis steps remain documented through their output files rather than standalone executable scripts.

Further investigation could include independent ligand preparation benchmarking, additional crystal structures, protonation-state analysis, receptor-ensemble docking, molecular dynamics simulations, and comparison with experimental activity measurements.

## Data Sources and References

### Structural and chemical data

- RCSB Protein Data Bank — PARP1 structure 7AAD: https://www.rcsb.org/structure/7AAD
- PubChem — Chemical structure resources: https://pubchem.ncbi.nlm.nih.gov/

### Software

- AutoDock Vina: https://vina.scripps.edu/
- RDKit: https://www.rdkit.org/
- Meeko: https://github.com/forlilab/Meeko
- PDBFixer: https://github.com/openmm/pdbfixer
- OpenMM: https://openmm.org/
- PyMOL: https://pymol.org/

## Conclusion

This project applied structure-based molecular docking to investigate the interaction of olaparib and niraparib with human PARP1.

Olaparib redocking reproduced its experimental crystallographic pose with a heavy-atom RMSD of **0.426 Å**, meeting the commonly used 2 Å redocking validation criterion.

The best predicted AutoDock Vina scores were:

- **Olaparib:** -14.178 kcal/mol
- **Niraparib:** -10.093 kcal/mol

Both predicted poses contacted 11 common PARP1 binding-pocket residues within a 4 Å cutoff, while olaparib contacted eight additional residues under the same criterion.

The study also identified three geometrically plausible olaparib polar interactions based on modeled hydrogen positions.

Together, these results demonstrate practical experience in molecular docking, structural bioinformatics, docking validation, protein–ligand interaction analysis, scientific visualization, and reproducible computational research practices.

The findings are exploratory computational results and are not intended to establish experimental differences in inhibitor potency.
