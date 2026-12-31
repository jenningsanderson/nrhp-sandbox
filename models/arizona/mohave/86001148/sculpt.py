#!/usr/bin/env python3
"""House at 519 Golconda (86001148), 519 Golconda, Kingman.
Evidence: 1897 Indigenous Cottage, 1 story 35x30ft, wood board-and-batten, steep gable built-up roof, boxed eaves, original 1/1 discrete windows, central entry under independent shed porch on wood posts; one of two remaining Indigenous board-and-batten cottages (inventory pp.1-2, photo SW). Text not digitized.
MATCH: score26.7 d13.3m area118.0 margin4.6; nearest<=25m assumptive, identity_held; 451m2 neighbour rejected as too large. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.4m at 166.4deg, v depth 11.3m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001148"; NAME='House at 519 Golconda'; GERS="dc0f2199-5689-41c2-92c2-dc300e17b0e1"
ANG=166.36; EAVE=3.1; TOTAL=5.8; W=10.4; D=11.3; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="board"
ANCHOR=(-114.05112342,35.18582636)
FOOTPRINTS=[
 {'gersId': 'dc0f2199-5689-41c2-92c2-dc300e17b0e1', 'version': 4, 'outline': [[-114.0511798, 35.1857954], [-114.0510682, 35.1857734], [-114.0510389, 35.1858728], [-114.0511504, 35.1858948], [-114.0511798, 35.1857954]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d0cda38746835cc0a65fc724c897414066378eb344835cc0bebb3a6cc7974140b994a93844835cc0a49b0eaeca97414059cb530c46835cc08c3f9b66cb974140d0cda38746835cc0a65fc724c8974140",-114.05112342,35.18582636)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_v roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.25, 0.75], door t=0.5, 3 side bays/floor)
    s.win(F,0.25,0.95,1.00,2.70,'rect')
    s.win(F,0.75,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.22,3.22,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-2.97,V1+1.75,0.28,3.15,0.13)
    s.column(0.00,V1+1.75,0.28,3.15,0.13)
    s.column(2.97,V1+1.75,0.28,3.15,0.13)
    s.roof_shed_v(-3.22,3.22,V1-0.2,V1+2.2,3.7,3.15,over=0.2)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.win(F,0.5,0.7,4.0,4.9)  # gable window
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): board-and-batten verticals on front/side modelled walls, square shed-porch posts and beam, enlarged gable window
    for _i in range(13):  # board-and-batten verticals, front modelled wall
        _u=U0+0.45+_i*(W-0.9)/12; s.box(_u-0.055,_u+0.055,V1-0.03,V1+0.07,0.45,EAVE,mat='trim')
    for _i in range(11):
        _v=V0+0.5+_i*(D-1.0)/10
        s.box(U0-0.07,U0+0.03,_v-0.055,_v+0.055,0.45,EAVE,mat='trim'); s.box(U1-0.03,U1+0.07,_v-0.055,_v+0.055,0.45,EAVE,mat='trim')
    for _u in (-2.97,0.0,2.97): s.box(_u-0.16,_u+0.16,V1+1.59,V1+1.91,0.28,3.15,mat='trim')  # square shed-porch posts
    s.box(-3.35,3.35,V1+1.62,V1+1.95,2.85,3.18,mat='trim')  # porch beam
    s.win(F,0.5,0.85,3.95,5.0,'rect')  # gable window enlarged
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.8m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
