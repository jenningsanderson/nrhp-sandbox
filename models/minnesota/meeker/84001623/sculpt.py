#!/usr/bin/env python3
"""Ames, Henry, House (84001623), MN 24, Litchfield.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1888-89 two-story cream Litchfield-brick house, high gabled roof, two bays: west three-sided two-story bay window with pedimented gable, fish-scale shingling, lattice tympanum, paired vent windows; east double-door entry flanked by windows, double window above with twin red-brick semicircular hoods, decorative roof gablet; segmental-arched openings hooded red brick; full-width open porch, shed roof on turned posts, spindle frieze, gablet over steps; two brick chimneys; rear frame additions. Photo viewed.
MATCH: Point-in-footprint score90 dist0 area275m2 (includes rear additions); house modelled at front/south portion, additions as rear lower blocks. Identity confident, subdivision inferred.
Frame: u width 15.38m at 180.18deg, v depth 23.42m, front facade at +v, centre offset (-0.53,1.31).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84001623"; NAME='Ames, Henry, House'; GERS="6a957794-0aed-4722-b490-1d1cede3ecc7"
ANG=180.18; EAVE=6.4; TOTAL=10.0; W=15.38; D=23.42; CU=-0.53; CV=1.31
WALL=[0.85, 0.78, 0.62, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-94.4987571,45.14847955)
FOOTPRINTS=[{'gersId': '6a957794-0aed-4722-b490-1d1cede3ecc7', 'version': 4, 'outline': [[-94.4987115, 45.1484886], [-94.4986525, 45.1484888], [-94.4986529, 45.1485739], [-94.4988165, 45.1485735], [-94.4988162, 45.1484941], [-94.4988484, 45.148494], [-94.4988478, 45.1483616], [-94.498711, 45.1483619], [-94.4987115, 45.1484886]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e7a8a3e3ea9f57c0176aa8ac0193464065e42cece99f57c041e955ae019346408e63daede99f57c004c5347804934640228d0a9cec9f57c0b0c6d97404934640c26dc89aec9f57c01193cbda019346405dead621ed9f57c07cd3f4d9019346409eab521fed9f57c0bafd4d83fd924640f3c98ae1ea9f57c0783cd285fd924640e7a8a3e3ea9f57c0176aa8ac01934640",-94.4987571,45.14847955)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.5,5.5,0,9,0,EAVE); s.roof_gable(-5.5,5.5,0,9,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-5.5,5.5,-11,0,0,4.2); s.roof_gable(-5.5,5.5,-11,0,4.2,6.2,axis='u',over=0.3)
    # Stage 2: openings/features
    s.box(1.6,4.9,8.2,9.6,0,6.2,mat='wall')
    for t in (0.25,0.5,0.75): s.win(((1.6,9.6),(4.9,9.6)),t,0.95,1.1,3.2,'arch'); s.win(((1.6,9.6),(4.9,9.6)),t,0.95,3.9,5.9,'arch')
    s.win(((-5.5,9),(5.5,9)),0.32,1.6,0.3,2.9,'door'); s.win(((-5.5,9),(5.5,9)),0.14,1.0,1.1,3.1,'arch'); s.win(((-5.5,9),(5.5,9)),0.28,1.7,3.9,5.9,'arch')
    for t in (0.3,0.7): s.win(Lf,t,1.0,1.2,3.2,'arch'); s.win(Rt,t,1.0,1.2,3.2,'arch')
    # Stage 3: materials/refinement
    s.box(-5.7,5.7,9,11.4,2.9,3.25,mat='roof')
    for u in (-5.4,-2.7,0,2.7,5.4): s.column(u,11.2,0.4,2.9,0.09)
    s.rail(((-5.5,11.3),(5.5,11.3)),0.45,1.15,n=16); s.steps(((-5.5,11.4),(5.5,11.4)),0.32,w=2.0,top=0.45,n=3)
    s.pyramid(3.25,9.7,1.9,0.7,6.2,8.2,mat='wall'); s.dormer(-2.4,6.5,'N',6.6,w=1.2,h=1.4)
    s.chimney(-3.5,3.5,8.2,10.4,0.75); s.chimney(3.5,3.5,8.2,10.4,0.75)
    s.band(-5.5,5.5,0,9,6.05,6.4,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.0m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
