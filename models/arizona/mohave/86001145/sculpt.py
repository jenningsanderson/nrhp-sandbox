#!/usr/bin/env python3
"""House at 527 Pine (86001145), 527 Pine St., Kingman.
Evidence: 1917 S.T. Elliott Craftsman Bungalow, stone/wood, 35x58ft, random-stone foundation, clapboard 3rd story, low-pitch gable shingle roof, boxed open bracketed eaves, multi-lite casement/double-hung windows, porch each side of front facade, broad eaves/multi-lite windows, rock retaining wall (inventory pp.1-2, photo). Text not digitized.
MATCH: score37.3 d2.7m area233.3 margin18.9; rect 18.9x13.4 fits 58x35ft plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.4m at -121.4deg, v depth 17.7m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001145"; NAME='House at 527 Pine'; GERS="c1fdc8b8-f197-4c20-a735-e1021b9bc20f"
ANG=-121.36; EAVE=6.8; TOTAL=8.6; W=13.4; D=17.7; CU=0.0; CV=0.0
WALL=[0.48, 0.40, 0.32, 1]; ROOF=[0.42, 0.33, 0.26, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stone"
ANCHOR=(-114.04949506,35.19213260)
FOOTPRINTS=[
 {'gersId': 'c1fdc8b8-f197-4c20-a735-e1021b9bc20f', 'version': 2, 'outline': [[-114.0494867, 35.192178], [-114.0494914, 35.1921717], [-114.0495753, 35.1922138], [-114.0496483, 35.1921166], [-114.0494887, 35.1920366], [-114.0494503, 35.1920877], [-114.0494337, 35.1920793], [-114.0493944, 35.1921317], [-114.0494867, 35.192178]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000918543ca2a835cc05e81e84999984140ba1bfadd2a835cc0be5b0f15999841401f0ce13d2c835cc0816b38769a984140543310702d835cc06502d946979841406101a7d22a835cc04951c2a794984140c15197312a835cc060bb6a54969841407f34f7eb29835cc08adef30d96984140c126214729835cc02f0384c597984140918543ca2a835cc05e81e84999984140",-114.04949506,35.19213260)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.5, 0.8], door t=0.5, 4 side bays/floor)
    s.win(F,0.2,0.95,0.95,2.60,'rect')
    s.win(F,0.5,0.95,0.95,2.60,'rect')
    s.win(F,0.8,0.95,0.95,2.60,'rect')
    s.win(Lf,0.20,0.9,0.95,2.60,'rect')
    s.win(Lf,0.40,0.9,0.95,2.60,'rect')
    s.win(Lf,0.60,0.9,0.95,2.60,'rect')
    s.win(Lf,0.80,0.9,0.95,2.60,'rect')
    s.win(Rt,0.20,0.9,0.95,2.60,'rect')
    s.win(Rt,0.40,0.9,0.95,2.60,'rect')
    s.win(Rt,0.60,0.9,0.95,2.60,'rect')
    s.win(Rt,0.80,0.9,0.95,2.60,'rect')
    s.win(Bk,0.3,0.9,0.95,2.60,'rect'); s.win(Bk,0.7,0.9,0.95,2.60,'rect')
    s.win(F,0.2,0.95,4.35,6.00,'rect')
    s.win(F,0.5,0.95,4.35,6.00,'rect')
    s.win(F,0.8,0.95,4.35,6.00,'rect')
    s.win(Lf,0.20,0.9,4.35,6.00,'rect')
    s.win(Lf,0.40,0.9,4.35,6.00,'rect')
    s.win(Lf,0.60,0.9,4.35,6.00,'rect')
    s.win(Lf,0.80,0.9,4.35,6.00,'rect')
    s.win(Rt,0.20,0.9,4.35,6.00,'rect')
    s.win(Rt,0.40,0.9,4.35,6.00,'rect')
    s.win(Rt,0.60,0.9,4.35,6.00,'rect')
    s.win(Rt,0.80,0.9,4.35,6.00,'rect')
    s.win(Bk,0.3,0.9,4.35,6.00,'rect'); s.win(Bk,0.7,0.9,4.35,6.00,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.50,3.50,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-3.25,V1+1.75,0.28,3.4,0.13)
    s.column(-1.08,V1+1.75,0.28,3.4,0.13)
    s.column(1.08,V1+1.75,0.28,3.4,0.13)
    s.column(3.25,V1+1.75,0.28,3.4,0.13)
    s.box(-3.75,3.75,V1-0.2,V1+2.25,3.4,3.6799999999999997,mat='roof')  # porch roof
    s.box(U0-1.8,U0,V1-4,V1,0,0.28,mat='trim'); s.box(U0-2.0,U0+0.2,V1-4.2,V1+0.2,3.4,3.6799999999999997,mat='roof')
    s.box(U1,U1+1.8,V1-4,V1,0,0.28,mat='trim'); s.box(U1-0.2,U1+2.0,V1-4.2,V1+0.2,3.4,3.6799999999999997,mat='roof')
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.band(U0,U1,V0,V1,3.2,3.45,mat='trim',off=0.08)
    s.brackets(F,6.7,n=10)
    s.chimney(CU+3,CV-2,7.4,9.0,0.7)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): stone lower story, clapboard 3rd-story/gable windows, posted porches each side of front, rock retaining wall; duplicate-GERS identity with 86001110 flagged unresolved (outside assigned dirs)
    # identity duplicate with 86001110 cannot be resolved in this dir; form made legible
    s.band(U0,U1,V0,V1,0.0,2.9,mat='accent',off=0.04)  # random-stone lower story
    s.band(U0,U1,V0,V1,2.9,3.25,mat='trim',off=0.12)
    for _t in (0.22,0.5,0.78): s.win(F,_t,1.05,5.0,6.55,'rect')  # clapboard 3rd-story front windows under low gable
    s.win(F,0.5,1.3,6.9,7.9,'rect')  # gable multi-lite
    for _u in (U0-1.65,U1+1.65):
        for _v in (V1-3.6,V1-0.4): s.box(_u-0.18,_u+0.18,_v-0.18,_v+0.18,0.28,3.4,mat='trim')  # porch posts each side of front
    s.box(U0-3.5,U1+3.5,V1+2.6,V1+3.1,0,0.85,mat='accent')  # rock retaining wall
    s.brackets(F,6.75,n=12); s.brackets(Lf,6.75,n=10); s.brackets(Rt,6.75,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.6m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
