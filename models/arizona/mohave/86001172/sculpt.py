#!/usr/bin/env python3
"""Tyrell House (86001172), 133 Beale St., Kingman.
Evidence: 1897 Tyrell House, Indigenous Cottage, 1 story, wood board-and-batten with vertical board trim, steep-pitch gable asphalt roof, boxed eaves, louvered vent in gable end, 1/1 double-hung discrete windows, central entry in porch, side porch with shed roof and turned wood columns (late, independent); complex included windmill pumphouse/stable/corral, main house modelled only (inventory pp.1-2, photo NW). Text not digitized.
MATCH: score38.9 d1.1m area166.2 rect16.2x10.2 margin16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.2m at -2.0deg, v depth 16.2m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001172"; NAME='Tyrell House'; GERS="0cb8d6ea-7294-47a0-8f0c-a241707ea67c"
ANG=-1.99; EAVE=3.2; TOTAL=6.0; W=10.2; D=16.2; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="board"
ANCHOR=(-114.05630902,35.19017720)
FOOTPRINTS=[
 {'gersId': '0cb8d6ea-7294-47a0-8f0c-a241707ea67c', 'version': 4, 'outline': [[-114.0563565, 35.1901198], [-114.056244, 35.1901166], [-114.0562378, 35.1902633], [-114.0563503, 35.1902665], [-114.0563565, 35.1901198]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b11a4b589b835cc039a979d85598414029266f8099835cc09fb6a1bd5598414023f36d6699835cc084903d8c5a984140abe7493e9b835cc01f8315a75a984140b11a4b589b835cc039a979d855984140",-114.05630902,35.19017720)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_v roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.25, 0.75], door t=0.5, 4 side bays/floor)
    s.win(F,0.25,0.95,1.00,2.70,'rect')
    s.win(F,0.75,0.95,1.00,2.70,'rect')
    s.win(Lf,0.20,0.9,1.00,2.70,'rect')
    s.win(Lf,0.40,0.9,1.00,2.70,'rect')
    s.win(Lf,0.60,0.9,1.00,2.70,'rect')
    s.win(Lf,0.80,0.9,1.00,2.70,'rect')
    s.win(Rt,0.20,0.9,1.00,2.70,'rect')
    s.win(Rt,0.40,0.9,1.00,2.70,'rect')
    s.win(Rt,0.60,0.9,1.00,2.70,'rect')
    s.win(Rt,0.80,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.16,3.16,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-2.91,V1+1.75,0.28,3.15,0.13)
    s.column(0.00,V1+1.75,0.28,3.15,0.13)
    s.column(2.91,V1+1.75,0.28,3.15,0.13)
    s.roof_shed_v(-3.16,3.16,V1-0.2,V1+2.2,3.7,3.15,over=0.2)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.win(F,0.5,0.7,4.4,5.2)  # louvered gable vent
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): side shed porch with turned columns, board-and-batten verticals, enlarged gable vent
    s.box(U1,U1+2.1,V0+3.0,V1-1.0,0,0.28,mat='trim')  # side shed-roof porch
    s.roof_shed_u(U1-0.15,U1+2.3,V0+2.8,V1-0.8,3.65,3.05,over=0.18)
    for _v in (V0+3.5,0.0,V1-1.6):
        s.column(U1+1.8,_v,0.28,1.25,0.2); s.column(U1+1.8,_v,1.25,2.2,0.13); s.column(U1+1.8,_v,2.2,3.12,0.19)  # turned columns
    for _i in range(11):  # board-and-batten front verticals
        _u=U0+0.45+_i*(W-0.9)/10; s.box(_u-0.055,_u+0.055,V1-0.03,V1+0.07,0.45,EAVE,mat='trim')
    s.win(F,0.5,0.9,4.3,5.35,'rect')  # louvered gable vent enlarged
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 6.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
