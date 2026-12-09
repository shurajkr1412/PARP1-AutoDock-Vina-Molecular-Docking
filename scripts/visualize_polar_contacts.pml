reinitialize

load data/prepared/parp1_chainA_repaired.pdb, parp1
load data/prepared/olaparib_pose1.sdf, olaparib

bg_color white
set ray_opaque_background, on
hide everything

show cartoon, parp1
color gray80, parp1
set cartoon_transparency, 0.65

select pocket, byres (parp1 within 4.0 of olaparib)
show sticks, pocket
color marine, pocket

show sticks, olaparib
color orange, olaparib

distance polar_contacts, parp1, olaparib, 3.5, mode=2
color yellow, polar_contacts
set dash_radius, 0.10
hide labels, polar_contacts

orient pocket
zoom pocket, 8

set ray_shadows, off
set antialias, 2

png figures/parp1_olaparib_polar_contacts.png, width=1600, height=1100, dpi=300, ray=1

quit
