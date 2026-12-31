#!/usr/bin/env python3
"""Acona Church, Cemetery, and School (02000210), MS 17, Lexington.
Evidence: Two-story frame weatherboard church, vernacular late Greek Revival, medium-pitched front-hipped roof, boxed eaves, west integral two-story porch on chamfered posts with balusters, two ground doors and upper door, south/north elevations six bays with five 6/6 windows per level, rear two windows per level, stone piers. Separate one-story L-shaped school and cemetery east are contributing but not modelled.
MATCH: Nearest footprint 68.6m NE, score 0 (distance), 224.7m2, 18.4x12.3m long axis E-W: west short facade and long side elevations fit the church; assumptive rural point offset flagged. 584.6m2 complex 154m N rejected as not the church plan.
Frame: u width 12.3m at 90deg, v depth 18.4m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="02000210"; NAME="Acona Church, Cemetery, and School"; GERS="9a972115-614c-4cc9-85cb-1f0123ecb180"
ANG=90; EAVE=6.8; TOTAL=9.4; W=12.3; D=18.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-90.01971345, 33.26855432)
FOOTPRINTS=[
 {
  "gersId": "9a972115-614c-4cc9-85cb-1f0123ecb180",
  "version": 4,
  "outline": [
   [
    -90.0196107,
    33.2686042
   ],
   [
    -90.0198085,
    33.268614
   ],
   [
    -90.0198162,
    33.2685044
   ],
   [
    -90.0196184,
    33.2684947
   ],
   [
    -90.0196107,
    33.2686042
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b5c93c4d418156c0bc48579f61a24040b3ebde8a448156c0b69f8cf161a2404095bb2aab448156c0826a285a5ea240409799886d418156c01dd3c9085ea24040b5c93c4d418156c0bc48579f61a24040",-90.01971345,33.26855432)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-W2,W2,-D2,D2,0,.7,mat='accent')
    s.walls(-W2,W2,-D2,D2-2.6,.7,EAVE)  # integral porch inside footprint depth
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.4,over=.4)  # main hip covers recessed porch
    Lf=((-W2,-D2),(-W2,D2-2.6)); Rt=((W2,D2-2.6),(W2,-D2)); Bk=((W2,-D2),(-W2,-D2))
    Fm=((-W2,D2-2.6),(W2,D2-2.6))
    for t in (.3,.7):
        s.win(Fm,t,1.2,.7,3.1,'door'); s.win(Fm,t,.95,4.1,6.2)
    s.win(Fm,.5,1.1,3.6,5.9,'door')
    for seg in (Lf,Rt):
        for t in (.18,.34,.5,.66,.82):
            s.win(seg,t,.95,1.3,3.2); s.win(seg,t,.95,4.2,6.3)
    for t in (.3,.7):
        s.win(Bk,t,.95,1.3,3.2); s.win(Bk,t,.95,4.2,6.3)
    s.box(-W2,W2,D2-2.6,D2,.55,.75,mat='trim')          # porch floor inside footprint
    s.box(-W2,W2,D2-2.6,D2,3.45,3.68,mat='trim')        # upper porch floor
    for u in (-W2+.35,-W2/2,0,W2/2,W2-.35):             # chamfered posts, read as square posts
        s.box(u-.13,u+.13,D2-.48,D2-.22,.75,3.45,mat='trim')
        s.box(u-.12,u+.12,D2-.47,D2-.23,3.68,6.55,mat='trim')
    s.rail(((-W2+.2,D2-.3),(-1.25,D2-.3)),.75,1.65,n=7)  # lower balustrade, stair gap centre
    s.rail(((1.25,D2-.3),(W2-.2,D2-.3)),.75,1.65,n=7)
    s.rail(((-W2+.2,D2-.3),(W2-.2,D2-.3)),3.68,4.58,n=15)  # upper balustrade
    for u in (-W2+.25,W2-.25):
        s.rail(((u,D2-2.5),(u,D2-.3)),.75,1.65,n=5)
        s.rail(((u,D2-2.5),(u,D2-.3)),3.68,4.58,n=5)
    s.band(-W2,W2,-D2,D2-2.6,6.45,6.8,mat='trim',off=.08)
    s.steps(((-W2,D2),(W2,D2)),.5,w=2.2,top=.75,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
