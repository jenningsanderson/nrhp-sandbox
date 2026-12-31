#!/usr/bin/env python3
"""Lamar Elementary School (100009007), 400 15th St. West, Laurel.
Evidence: 1912 two-story Prairie School, buff brick, stone foundation/ornament, low hipped roof with overhanging eaves/brackets, five-bay north facade, central entrance with LAMAR SCHOOL stone surround (lettering not modelled), twenty 9/9 windows grouped five each side at both levels, paired 2/2 above entrance, end-bay doors; 1935 one-story brick wings east/west; 1948 auditorium addition east with Art Deco zigzag/vertical fenestration, glass-block windows; rear south facade symmetrical twenty 9/9 windows. MDAH substitute nomination copy (apps.mdah.ms.gov/nom/prop/15830.pdf), labelled.
MATCH: Score 58.2, dist 11.8m, polygon overlap, 1896.3m2, 78.9x43.9m 11-point outline; central block, wings and auditorium modelled within it.
Frame: u width 78.9m at 0deg, v depth 43.9m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held awaiting independent judge."""
import math, sys
from pathlib import Path
REF="100009007"; NAME="Lamar Elementary School"; GERS="bd69658f-4bb1-44b0-89f7-b13a0d5aee8c"
ANG=0; EAVE=8.2; TOTAL=11.0; W=78.9; D=43.9
WALL=[0.76, 0.68, 0.54, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-89.12944731, 31.70740054)
FOOTPRINTS=[
 {
  "gersId": "bd69658f-4bb1-44b0-89f7-b13a0d5aee8c",
  "version": 4,
  "outline": [
   [
    -89.1292241,
    31.7076179
   ],
   [
    -89.1293866,
    31.7076186
   ],
   [
    -89.1293873,
    31.7075009
   ],
   [
    -89.1300041,
    31.7075035
   ],
   [
    -89.1300051,
    31.7073347
   ],
   [
    -89.1294499,
    31.7073323
   ],
   [
    -89.1294506,
    31.707225
   ],
   [
    -89.1291701,
    31.7072238
   ],
   [
    -89.1291695,
    31.7073242
   ],
   [
    -89.1292258,
    31.7073245
   ],
   [
    -89.1292241,
    31.7076179
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b9d62835454856c06f905a7226b53f409ae2bbde474856c0930a197e26b53f402381abe1474856c0fc636bc71eb53f402376b7fc514856c0384e0af31eb53f400c34e900524856c073d30be313b53f401cbe3be8484856c08be7c7ba13b53f40a55c2beb484856c0e2e995b20cb53f40bfc7aa52444856c0eef3739e0cb53f4001892650444856c05babe23213b53f402a334a3c454856c0d828eb3713b53f40b9d62835454856c06f905a7226b53f40",-89.12944731,31.70740054)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1
    s.walls(-17,17,-D2+14,D2,0,EAVE)            # central two-story block
    s.roof_hip(-17,17,-D2+14,D2,EAVE,TOTAL,7.0,over=.7)
    s.walls(-W2,-17,-D2+18,D2-4,0,4.6)          # west 1935 wing
    s.roof_hip(-W2,-17,-D2+18,D2-4,4.6,6.6,4.4,over=.5)
    s.walls(17,27,-D2+18,D2-4,0,4.6)            # east 1935 wing
    s.roof_hip(17,27,-D2+18,D2-4,4.6,6.6,4.4,over=.5)
    s.walls(27,W2,-D2+6,D2-2,0,9.4)             # 1948 auditorium
    s.box(27,W2,-D2+6,D2-2,9.4,10.0,mat='wall')
    # STAGE2
    Fm=((-17,D2),(17,D2))
    for i in range(5):
        for t in (.08+i*.075,.55+i*.075):
            s.win(Fm,t,1.15,1.2,3.8); s.win(Fm,t,1.15,5.0,7.6)
    s.win(Fm,.5,1.9,0,3.6,'door'); s.win(Fm,.5,1.3,5.2,7.4)
    for u0,u1 in ((-W2,-17),(17,27)):
        for i in range(5): s.win(((u0,D2-4),(u1,D2-4)),.12+i*.19,1.15,1.1,3.7)
    for i in range(4): s.win(((27,D2-2),(W2,D2-2)),.16+i*.23,1.0,2.0,8.4)
    for i in range(10):
        s.win(((-17,-D2+14),(17,-D2+14)),.07+i*.095,1.15,1.2,3.8)
        s.win(((-17,-D2+14),(17,-D2+14)),.07+i*.095,1.15,5.0,7.6)
    # STAGE3
    s.box(-2.8,2.8,D2,D2+.35,0,4.6,mat='trim')  # stone entrance surround
    s.win(((-2.8,D2+.35),(2.8,D2+.35)),.5,1.9,0,3.6,'door')
    s.brackets(Fm,8.05,n=17)
    s.band(-17,17,-D2+14,D2,7.8,8.2,mat='trim',off=.1)
    for i in range(5): s.box(29+i*2.2,30+i*2.2,D2-2,D2-1.8,8.6,9.4,mat='trim')
    s.steps(Fm,.5,w=3.4,top=.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.0m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
