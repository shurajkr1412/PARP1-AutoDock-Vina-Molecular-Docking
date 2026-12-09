from pathlib import Path
from vina import Vina

RECEPTOR = "data/prepared/parp1_chainA.pdbqt"

LIGANDS = {
    "olaparib": (
        "data/prepared/olaparib_09L_A.pdbqt",
        "results/redocking/olaparib_redocked.pdbqt"
    ),
    "niraparib": (
        "data/prepared/niraparib.pdbqt",
        "results/niraparib/niraparib_docked.pdbqt"
    )
}

CENTER = [11.225, 42.263, 8.120]
BOX_SIZE = [27, 18, 20]


def run_docking(name, ligand_file, output_file):
    print(f"\nDocking {name}...")

    Path(output_file).parent.mkdir(
        parents=True, exist_ok=True
    )

    v = Vina(sf_name="vina", cpu=2, seed=42)

    v.set_receptor(RECEPTOR)
    v.set_ligand_from_file(ligand_file)

    v.compute_vina_maps(
        center=CENTER,
        box_size=BOX_SIZE
    )

    v.dock(exhaustiveness=16, n_poses=10)

    v.write_poses(
        output_file,
        n_poses=10,
        overwrite=True
    )

    score = float(v.energies()[0][0])

    print(f"{name} Vina score: {score:.3f} kcal/mol")
    print(f"Saved: {output_file}")


if __name__ == "__main__":
    for name, files in LIGANDS.items():
        run_docking(name, *files)
