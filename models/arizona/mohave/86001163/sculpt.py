#!/usr/bin/env python3
"""Mahoney, W. P., House (86001163), 155 E. Walnut, Kingman.
Evidence: 1919-23 W.P. Mahoney House, Bungalow, 1 story 45x35ft, wood clapboard, concrete foundation, steep-pitch gable asphalt roof, 1/1 discrete windows, 1-lite/2-panel original door, original wood porch posts/tapered wood column, vent in gable, chimney on east roof slope (inventory pp.1-2, photo N). Text not digitized.
MATCH: score90 point-in-footprint area181.2 rect16.5x12.3 close to 45x35ft plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.7m at -8.4deg, v depth 10.7m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001163"; NAME='Mahoney, W. P., House'; GERS="5dd8a9ac-d457-492c-a47e-bb4c7d06d5ca"
ANG=-8.44; EAVE=3.3; TOTAL=7.25; W=13.7; D=10.7; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="clapboard"
ANCHOR=(-114.05569386,35.19447839)
FOOTPRINTS=[
 {'gersId': '5dd8a9ac-d457-492c-a47e-bb4c7d06d5ca', 'version': 4, 'outline': [[-114.0557417, 35.1944995], [-114.0557597, 35.1943997], [-114.0556259, 35.1943836], [-114.0555993, 35.1945306], [-114.0556901, 35.1945415], [-114.0556986, 35.1944943], [-114.0557417, 35.1944995]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000080a1a24591835cc04fcb0f5ce5984140d3fb219191835cc015ede016e2984140e053ef5f8f835cc07b70d28fe19841408dcb5df08e835cc01f89f260e6984140818d356d90835cc07e1b62bce6984140b65bdc9090835cc014e17030e598414080a1a24591835cc04fcb0f5ce5984140",-114.05569386,35.19447839)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_v roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.22, 0.78], door t=0.5, 3 side bays/floor)
    s.win(F,0.22,0.95,1.00,2.70,'rect')
    s.win(F,0.78,0.95,1.00,2.70,'rect')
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
    s.box(-6.85,6.85,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-6.60,V1+1.75,0.28,3.15,0.13)
    s.column(-4.40,V1+1.75,0.28,3.15,0.13)
    s.column(-2.20,V1+1.75,0.28,3.15,0.13)
    s.column(0.00,V1+1.75,0.28,3.15,0.13)
    s.column(2.20,V1+1.75,0.28,3.15,0.13)
    s.column(4.40,V1+1.75,0.28,3.15,0.13)
    s.column(6.60,V1+1.75,0.28,3.15,0.13)
    s.box(-7.10,7.10,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.chimney(CU+3.5,CV+1,5.2,6.8,0.6)
    s.win(F,0.5,0.7,4.6,5.4)  # gable vent
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): bolder east-slope chimney with cap, enlarged gable vent, tapered porch columns on pedestals across wide front
    s.box(CU+3.1,CU+4.15,CV+0.35,CV+1.4,4.6,7.15,mat='accent')  # east-slope chimney, bolder
    s.box(CU+2.95,CU+4.3,CV+0.2,CV+1.55,6.95,7.25,mat='trim')
    s.win(F,0.5,1.25,4.35,5.65,'rect')  # gable vent enlarged
    for _u in (-6.6,-4.4,-2.2,0.0,2.2,4.4,6.6):
        s.box(_u-0.34,_u+0.34,V1+1.42,V1+2.08,0.28,1.05,mat='accent'); s.box(_u-0.17,_u+0.17,V1+1.58,V1+1.92,1.05,3.15,mat='trim')  # tapered columns on pedestals
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.2m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
