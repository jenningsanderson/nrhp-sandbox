#!/usr/bin/env python3
"""Osbeck, Ernst, House (80004540), 106 S. Fremont St., Lake Benton.
Evidence: 1896-97 two-story Queen Anne, irregular plan, multi-gable roof, octagonal corner tower patterned shingles+finial, two-thirds front porch turned posts incised spandrels, horizontal/vertical wood bands, two first-floor bay windows pent roofs, front gable heavy bargeboards scroll fretwork patterned shingles. Photos front/tower/porch viewed (garage/privy not modelled).
MATCH: score 30.9, dist 9.1m nearest, area 113m2, margin 9.3; assumptive nearest <=25m on Fremont St, identity_held. Footprint shallow rectangle vs irregular plan - tower/porch/bays modelled within/against it, orientation inferred.
Frame: u width 15.4m at -2.0deg, v depth 7.3m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004540"; NAME="Osbeck, Ernst, House"; GERS="a755f9f4-870f-4c3a-b18f-61694f71066f"
ANG=-2.0; EAVE=6.1; TOTAL=9.4; W=15.4; D=7.3
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-96.28634605, 44.260019)
FOOTPRINTS=[
 {'gersId': 'a755f9f4-870f-4c3a-b18f-61694f71066f', 'version': 4, 'outline': [[-96.2864409, 44.2600544], [-96.2864441, 44.2599884], [-96.2862512, 44.2599836], [-96.286248, 44.2600496], [-96.2864409, 44.2600544]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000286f360c551258c028976b76492146407568a219551258c070abc54c47214640359c8df0511258c088bf812447214640e8a221e3511258c040ab274e49214640286f360c551258c028976b7649214640",-96.28634605,44.260019)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - main block, cross front gable west, tower NE corner
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.5)
    s.roof_gable(-W2,-1.5,-D2,D2,EAVE,9.0,axis='v',over=0.45)
    s.cyl(W2-1.5,D2-0.6,1.55,0,7.4,mat='wall',seg=8)
    s.cone(W2-1.5,D2-0.6,1.85,7.4,10.3,seg=8)
    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    # Stage 2: openings
    s.win(F,0.18,1.6,0.9,2.9); s.win(F,0.42,1.1,0.2,2.7,'door'); s.win(F,0.62,1.4,0.9,2.9)
    s.win(F,0.18,1.0,3.9,5.7); s.win(F,0.42,1.0,3.9,5.7); s.win(F,0.66,1.0,3.9,5.7)
    s.win(F,0.30,0.9,6.6,8.0)  # front gable window
    for seg in (Lf,Rt,Bk):
        s.win(seg,0.35,0.9,1.0,2.8); s.win(seg,0.65,0.9,3.9,5.7)
    s.win(F,0.90,0.9,3.9,5.9); s.win(F,0.90,0.9,1.0,3.0)  # tower windows
    # Stage 3: two-thirds porch, bay pent roofs, finial, bands, chimney
    s.box(-1.0,W2-0.2,D2,D2+1.9,2.95,3.18,mat='roof')
    s.box(-1.0,W2-0.2,D2,D2+1.9,0,0.32,mat='trim')
    for u in (-0.7,1.6,3.9,6.2): s.column(u,D2+1.65,0.32,2.95,0.09)
    s.rail(((-0.9,D2+1.8),(3.2,D2+1.8)),0.35,1.15,n=10)
    s.box(-5.6,-3.9,D2,D2+0.75,3.05,3.35,mat='roof')  # bay pent roof
    s.column(W2-1.5,D2-0.6,10.3,11.1,0.05,mat='trim')
    s.band(-W2,W2,-D2,D2,3.15,3.4,mat='trim',off=0.06)
    s.chimney(-3.5,-1.2,7.6,9.8,0.7)
    s.steps(((-W2,D2+1.9),(W2,D2+1.9)),0.42,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 9.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
