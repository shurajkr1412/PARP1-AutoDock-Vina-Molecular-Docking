from pathlib import Path
from rdkit import Chem
from rdkit.Chem import rdMolAlign

ROOT = Path(__file__).resolve().parents[1]

CRYSTAL_FILE = ROOT / "data/prepared/olaparib_09L_A_crystal.sdf"
DOCKED_FILE = ROOT / "results/redocking/olaparib_redocked.sdf"


def load_molecules(path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    molecules = list(
        Chem.SDMolSupplier(str(path), removeHs=True)
    )

    if not molecules or any(mol is None for mol in molecules):
        raise ValueError(f"Could not read molecules from {path}")

    return molecules


def main():
    crystal = load_molecules(CRYSTAL_FILE)[0]
    poses = load_molecules(DOCKED_FILE)

    print("Olaparib redocking validation")
    print("-----------------------------")

    for index, pose in enumerate(poses, start=1):
        # Calculate RMSD without aligning the molecules.
        # RDKit considers chemically equivalent atom mappings.
        rmsd = rdMolAlign.CalcRMS(pose, crystal)

        print(f"Pose {index}: {rmsd:.3f} Å")


if __name__ == "__main__":
    main()