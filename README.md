# PARP1 Molecular Docking and Inhibitor Comparison Using AutoDock Vina

## Project Overview

This project investigates the binding of known PARP1 inhibitors using molecular docking, structural analysis, and computational visualization.

The workflow uses AutoDock Vina, Meeko, RDKit, PDBFixer, OpenMM, and PyMOL to prepare molecular structures, predict protein–ligand binding poses, validate docking accuracy, and investigate binding-pocket interactions.

Two known PARP1 inhibitors were examined:
- Olaparib
- Niraparib

## Research Objectives

1. Prepare the human PARP1 structure for molecular docking.
2. Validate docking by redocking crystallographic olaparib.
3. Compare the predicted docking poses of olaparib and niraparib.
4. Identify nearby protein residues and potential polar interactions.
5. Document results, limitations, and molecular visualizations.

## Protein Structure and Preparation

**Protein:** Human PARP1  
**PDB ID:** 7AAD  
**Reference ligand:** Olaparib (09L)  
**Receptor:** Chain A

The original crystal structure was obtained from the RCSB Protein Data Bank.

Protein and ligand structures were extracted separately. Missing side-chain atoms in PARP1 Chain A were reconstructed using PDBFixer.

The repaired protein was prepared with Meeko to generate a receptor PDBQT file suitable for AutoDock Vina.

The experimentally bound olaparib coordinates were used as the reference for redocking validation.

## Molecular Docking Methodology

Docking was performed using the AutoDock Vina Python interface.

**Docking configuration:**

| Parameter | Value |
|---|---|
| Center X | 11.225 Å |
| Center Y | 42.263 Å |
| Center Z | 8.120 Å |
| Box size X | 27 Å |
| Box size Y | 18 Å |
| Box size Z | 20 Å |
| Exhaustiveness | 16 |
| Number of poses | 10 |
| Random seed | 42 |

The same PARP1 receptor and search box were used for both inhibitors.

## Results

### Olaparib Redocking Validation

The best-scoring olaparib pose achieved:

- **Vina score:** -14.178 kcal/mol
- **Crystal-pose heavy-atom RMSD:** 0.426 Å
- **Generated poses:** 10

The predicted pose reproduced the experimental crystal pose within the commonly used 2 Å redocking benchmark.

![Olaparib redocking RMSD](figures/olaparib_redocking_rmsd.png)

![Crystal versus docked olaparib](figures/olaparib_crystal_vs_redocked_3d.png)

### Olaparib and Niraparib Comparison

| Measurement | Olaparib | Niraparib |
|---|---:|---:|
| Best Vina score (kcal/mol) | -14.178 | -10.093 |
| PARP1 residues within 4 Å | 19 | 11 |

The predicted poses shared 11 nearby PARP1 residues.

Eight additional residues were within 4 Å of the olaparib pose but not the niraparib pose.

These results describe differences in predicted docking scores and binding-pocket contacts. They do not establish differences in experimental inhibitory potency.

![Binding-pocket contact comparison](figures/olaparib_niraparib_contact_comparison.png)

### Olaparib Binding-Pocket Analysis

Residue proximity analysis identified 19 PARP1 residues within 4 Å of the best predicted olaparib pose.

A subsequent polar-contact analysis identified four chemically plausible hydrogen-bond candidates.

Based on modeled hydrogen coordinates and preliminary geometric criteria, three candidates satisfied a donor–hydrogen–acceptor angle threshold of 120°:

- TYR896
- GLY863 (backbone oxygen)
- GLY863 (backbone nitrogen)

These are computationally inferred interactions, not experimentally confirmed hydrogen bonds.

![Hydrogen-bond geometry](figures/olaparib_hbond_geometry.png)

![PARP1 binding pocket](figures/parp1_olaparib_binding_pocket_closeup.png)

## Tools and Technologies

- Python
- AutoDock Vina
- Meeko
- RDKit
- PDBFixer
- OpenMM
- Biopython
- ProDy
- PyMOL
- NumPy, SciPy, Pandas, and Matplotlib

## Project Structure

- `config/` — Docking configuration
- `data/raw/` — Original molecular structures
- `data/prepared/` — Prepared receptor and ligand structures
- `results/redocking/` — Olaparib docking and validation
- `results/niraparib/` — Niraparib docking outputs
- `results/comparison/` — Comparative contact analysis
- `figures/` — Research visualizations
- `scripts/` — Saved visualization scripts
- `requirements-lock.txt` — Python package versions

## Scientific Limitations

- Docking scores are approximate scoring-function predictions, not measured binding free energies.
- Olaparib was redocked into its own crystallographic receptor, whereas niraparib used a PubChem-generated 3D conformer.
- Missing receptor side-chain atoms were reconstructed computationally.
- Hydrogen-bond assignments depend on modeled hydrogen positions and geometric assumptions.
- Only one PARP1 receptor structure and limited docking settings were evaluated.
- No experimental biological activity or binding-affinity measurements were generated in this project.
- Additional benchmarking, protonation-state assessment, and experimental validation would be required before making broader conclusions.

## Data Sources

- RCSB Protein Data Bank: https://www.rcsb.org/structure/7AAD
- PubChem: https://pubchem.ncbi.nlm.nih.gov/
- AutoDock Vina: https://vina.scripps.edu/

## Conclusion

Olaparib redocking reproduced its experimental binding pose with a heavy-atom RMSD of 0.426 Å under the tested docking configuration.

Comparative docking of niraparib demonstrated overlapping predicted PARP1 binding-pocket contacts, with differences in docking scores and residue proximity.

This project demonstrates a structure-based molecular docking workflow combining ligand preparation, docking validation, protein–ligand interaction analysis, and scientific visualization.
