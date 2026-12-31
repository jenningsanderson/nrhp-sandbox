#!/usr/bin/env python3
"""William H. and Marian D. Mason House (100001680), 1050 N. 6th Ave., Laurel.
Evidence: 1926 Pennsylvania farmhouse remodelled 1950s Colonial Revival, two-story rectangular plan c.5634 sq ft, steep gable/dormer asbestos-shingle roof, cream painted brick three elevations/weatherboard west rear, east facade c.92.7 ft in three gabled blocks, centre block 44.8 ft projecting with four fluted pilasters/modillioned cornice, cross-gabled entrance with oval window, shallow gabled portico on slender columns, double-leaf oak door/fanlight, 12/12 and 16/16 sash with shutters, north/south wings with gabled dormers, rear covered porch/walk to garage (garage excluded).
MATCH: Score 90 point-in-footprint, 299.8m2, 28.7x12.7m N-S long axis matching 92.7-ft east facade; adjacent 131.4m2 footprint rejected as garage/pool house.
Frame: u width 28.7m at -90deg, v depth 12.7m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held awaiting independent judge."""
import math, sys
from pathlib import Path
REF="100001680"; NAME="William H. and Marian D. Mason House"; GERS="0aaa779b-8265-4792-81b4-6cebdd1d75c8"
ANG=-90; EAVE=7.0; TOTAL=10.6; W=28.7; D=12.7
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.44, 0.43, 0.42, 1]; ACCENT=[0.9, 0.88, 0.83, 1]; TEXTURE="brick"
ANCHOR=(-89.13354899, 31.70219987)
FOOTPRINTS=[
 {
  "gersId": "0aaa779b-8265-4792-81b4-6cebdd1d75c8",
  "version": 4,
  "outline": [
   [
    -89.1335589,
    31.7020807
   ],
   [
    -89.1334731,
    31.7020801
   ],
   [
    -89.1334705,
    31.7023379
   ],
   [
    -89.133559,
    31.7023386
   ],
   [
    -89.1335598,
    31.7022542
   ],
   [
    -89.1336054,
    31.7022545
   ],
   [
    -89.1336067,
    31.7021267
   ],
   [
    -89.1335585,
    31.7021263
   ],
   [
    -89.1335589,
    31.7020807
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bee5a03a8c4856c01da78d8fbbb33f4054d9c1d28a4856c023ac7c85bbb33f40c51edac78a4856c0c73da76accb33f4089450c3b8c4856c0ebb76576ccb33f40dc43673e8c4856c0887a66eec6b33f406ae4a9fd8c4856c005f86ef3c6b33f40b2c11d038d4856c0fe254e93beb33f409566f3388c4856c05729988cbeb33f40bee5a03a8c4856c01da78d8fbbb33f40",-89.13354899,31.70219987)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1
    s.walls(-6.8,6.8,-D2+1,D2,0,EAVE)           # projecting centre block
    s.roof_gable(-6.8,6.8,-D2+1,D2,EAVE,TOTAL,axis='u',over=.4)
    for u0,u1 in ((-W2,-6.8),(6.8,W2)):          # north/south wings
        s.walls(u0,u1,-D2+1.6,D2-1,0,6.4)
        s.roof_gable(u0,u1,-D2+1.6,D2-1,6.4,9.8,axis='u',over=.38)
    # STAGE2
    Bk=((6.8,-D2+1),(-6.8,-D2+1))
    Fm=((-6.8,D2),(6.8,D2))
    for t in (.16,.84):
        s.win(Fm,t,1.15,1.2,3.7); s.win(Fm,t,1.15,4.6,6.7)
    s.win(Fm,.5,1.7,0,3.3,'door'); s.win(Fm,.5,.85,7.8,8.65,'disc')
    for u0,u1 in ((-W2,-6.8),(6.8,W2)):
        for t in (.3,.7):
            s.win(((u0,D2-1),(u1,D2-1)),t,1.05,1.2,3.6)
            s.win(((u0,D2-1),(u1,D2-1)),t,1.05,4.5,6.2)
    for t in (.18,.38,.62,.82):
        s.win(Bk,t,1.0,1.2,3.6); s.win(Bk,t,1.0,4.5,6.5)
    # STAGE3
    for u in (-6.2,-2.2,2.2,6.2): s.box(u-.24,u+.24,D2,D2+.18,0,6.7,mat='trim')
    s.band(-6.8,6.8,-D2+1,D2,6.65,7.0,mat='trim',off=.09)
    s.pyramid(0,D2+1.1,2.3,1.5,3.9,5.1,mat='roof')      # gabled portico mass
    for u in (-1.9,1.9): s.column(u,D2+1.9,0,3.9,.1)
    for u in (-11,-9,9,11): s.dormer(u,D2-1.7,'S',7.0,w=1.15,h=1.35,depth=1.4)
    s.chimney(-4,-1,8.8,11.0,.65); s.chimney(4,-1,8.8,11.0,.65)
    s.steps(Fm,.5,w=2.6,top=.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
