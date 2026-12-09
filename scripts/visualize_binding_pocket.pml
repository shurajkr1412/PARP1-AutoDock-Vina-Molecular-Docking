reinitialize

# Load protein and best docked ligand
load data/prepared/parp1_chainA_repaired.pdb, parp1
load data/prepared/olaparib_pose1.sdf, olaparib

# Background and protein
bg_color white
set ray_opaque_background, 1
hide everything
show cartoon, parp1
color gray80, parp1
set cartoon_transparency, 0.45, parp1

# Identify nearby protein residues
select pocket, byres (parp1 within 4.0 of olaparib)

# Show binding-pocket residues
show sticks, pocket
color marine, pocket
set stick_radius, 0.16, pocket

# Highlight olaparib
show sticks, olaparib
color orange, olaparib
set stick_radius, 0.24, olaparib

# Label selected residues
select key_residues, pocket and resi 896+904+863+878

set label_color, black
set label_size, 18

# Camera and image quality
orient pocket
zoom pocket, 10
set ray_shadows, off
set antialias, 2

# Export image
png figures/parp1_olaparib_binding_pocket_closeup.png, width=1600, height=1100, dpi=300, ray=1

quit
