#!/usr/bin/env python3
"""Householder, Ross E., House (86001149), 431 Spring St., Kingman.
Evidence: 1916-23 Ross E. Householder Bungalow, concrete (only concrete bungalow of period), stucco pebbledash walls, clapboard under gables, medium gable asphalt roof, open lattice vent under gable, 1/1 windows with sidelights, offset single entry, full-length concrete porch, 3 steps, tapered wood columns (inventory pp.1-2, photo N). Text not digitized.
MATCH: chosen candidate idx1 score23.1 d16.9m area179.7 west of NRHP point fitting 431 Spring address order; top candidate b2a55b (264m2, east) rejected as wrong/larger neighbour. Assumptive, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.3m at -6.8deg, v depth 14.7m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001149"; NAME='Householder, Ross E., House'; GERS="5e2aafb2-c06d-482d-a764-bea52fdd011a"
ANG=-6.81; EAVE=3.3; TOTAL=5.3; W=9.1; D=8.5; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05129198,35.19184256)
FOOTPRINTS=[
 {'gersId': '5e2aafb2-c06d-482d-a764-bea52fdd011a', 'version': 1, 'outline': [[-114.0513379, 35.1919004], [-114.051357, 35.1917688], [-114.0512231, 35.1917558], [-114.051204, 35.1918874], [-114.0513379, 35.1919004]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e662c21e49835cc06f0b3b3190984140ecdade6e49835cc053324ae18b9841402fd3403d47835cc0bfe83c748b984140295b24ed46835cc0dac12dc48f984140e662c21e49835cc06f0b3b3190984140",-114.05129198,35.19184256)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.8], door t=0.62, 3 side bays/floor)
    s.win(F,0.2,0.95,1.00,2.70,'rect')
    s.win(F,0.8,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.62,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-4.55,4.55,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-5.90,V1+1.75,0.28,3.15,0.13)
    s.column(-3.54,V1+1.75,0.28,3.15,0.13)
    s.column(-1.18,V1+1.75,0.28,3.15,0.13)
    s.column(1.18,V1+1.75,0.28,3.15,0.13)
    s.column(3.54,V1+1.75,0.28,3.15,0.13)
    s.column(5.90,V1+1.75,0.28,3.15,0.13)
    s.box(-4.80,4.80,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.62,w=2.2,top=0.35,n=2)
    s.win(F,0.5,0.8,4.1,4.8)  # lattice gable vent (modelled as opening)
    s.brackets(F,3.2,n=9)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): model cut to 30x28ft plan, full porch rescaled with tapered columns, entry sidelights, enlarged lattice vent
    for _u in (-4.3,-2.15,0.0,2.15,4.3): s.box(_u-0.24,_u+0.24,V1+1.52,V1+1.98,0.28,3.15,mat='trim')  # tapered porch columns
    s.win(F,0.5,0.55,0.9,2.6,'rect'); s.win(F,0.74,0.55,0.9,2.6,'rect')  # sidelights flanking offset entry
    s.win(F,0.5,1.15,3.95,4.95,'rect')  # lattice gable vent enlarged
    s.band(U0,U1,V0,V1,0.0,0.7,mat='accent',off=0.08)  # concrete porch/foundation read
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.3m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
