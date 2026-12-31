#!/usr/bin/env python3
"""Darley House (Darley Rd. and Philadelphia Pike (U.S. 13), Claymont).
Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed (front from east, front-door detail). Quoted: '2 1/2 stories high, three bays wide, with three dormers across the front'; 'principal door, in the center bay, is flanked by sidelights and crowned by a rectangular transom; an ornate portico, with large brackets and acorn pendants, covers the entry'; 'scrollwork bargeboard, triple chimney pots'. Photo: pale clapboard, dark shutters, steep gambrel-like roof with three pedimented dormers, brick entry steps.
MATCH: top candidate chosen, score 60.6, dist 4.4 m, area 254.2 m2, Overture name 'Darley House'; footprint_problem=merged. Main 3-bay 2.5-storey block (u-9..2, v-10.5..-1.5) with steep roof, 3 front dormers, centre portico; lower rear/side wing filling east footprint (u2..9.4) flagged as footprint-merged addition, form inferred.
Frame u at 32.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000508"; NAME="Darley House"; GERS="247597d9-0f5f-43de-bf10-8fc4052a233d"
ANG=32.5; EAVE=5.6; TOTAL=8.8
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.14, 0.18, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-75.45429713846154, 39.8049109923077)
FOOTPRINTS=[
 {'gersId': '247597d9-0f5f-43de-bf10-8fc4052a233d', 'version': 2, 'outline': [[-75.4543484, 39.8048941], [-75.4544034, 39.8048673], [-75.4543296, 39.8047787], [-75.4541351, 39.8048735], [-75.4542196, 39.8049786], [-75.4542612, 39.8049601], [-75.4542733, 39.8049735], [-75.4542956, 39.8049646], [-75.4542867, 39.8049477], [-75.4543242, 39.8049302], [-75.4543001, 39.8048983], [-75.4543372, 39.8048822], [-75.4543484, 39.8048941]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000005bbf4f0b14dd52c0261f16c506e743403d8cfff114dd52c0568f45e405e74340b46675bc13dd52c03a820afd02e74340ce9daa8c10dd52c062f5471806e74340f1cc15ef11dd52c06c7dec8909e74340df75919d12dd52c0de0abcee08e743408bbc51d012dd52c0c652245f09e74340de2dda2d13dd52c007b87b1409e743407fe0850813dd52c0c63eb78608e743400232cfa513dd52c00848eaf307e743407304ba4013dd52c0918d51e806e74340ccd655dc13dd52c0f710436106e743405bbf4f0b14dd52c0261f16c506e74340",-75.45429713846154,39.8049109923077)
T,_th=uv_transform(ANG)
def gambrel(s):
 # Photo gable end: steep lower slope breaking to shallower upper slope
 # (gambrel/bellcast silhouette), scroll bargeboard along both gable ends.
 prof=[(-10.95,5.6),(-8.6,7.3),(-6.0,8.5),(-3.4,7.3),(-1.05,5.6)]
 for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
  s.B.roof_quad('roof',(s.T(-9.45,v0),h0),(s.T(2.45,v0),h0),(s.T(2.45,v1),h1),(s.T(-9.45,v1),h1))
 for u in (-9,2):
  for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
   s.B.g.triangle('wall',P(s.T(u,-6),5.6),P(s.T(u,v0),h0),P(s.T(u,v1),h1))
  out=-0.22 if u<0 else 0.22
  for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
   s.B.roof_quad('trim',(s.T(u,v0),h0-0.28),(s.T(u+out,v0),h0-0.28),(s.T(u+out,v1),h1-0.28),(s.T(u,v1),h1-0.28))
def massing(s):
 s.walls(-9,2,-10.5,-1.5,0,5.6); gambrel(s)
 # Merged-footprint east range kept low/subordinate to the historic block.
 s.walls(2,7.2,-8.5,1.0,0,3.4); s.roof_gable(2,7.2,-8.5,1.0,3.4,4.9,axis='u',over=0.3)
 s.walls(2.9,5.0,1.0,3.2,0,2.6); s.roof_shed_v(2.9,5.0,1.0,3.2,3.1,2.6)
def openings(s):
 F=((-9,-10.5),(2,-10.5))
 for t in (0.18,0.82): s.win(F,t,1.1,0.9,2.9); s.win(F,t,1.1,3.6,5.2)
 s.win(F,0.5,1.2,0.35,2.9,'door'); s.win(F,0.5,1.0,3.6,5.2)
 for t in (0.41,0.59): s.win(F,t,0.35,0.5,2.85)  # documented sidelights
 for u in (-7,-3.5,0): s.dormer(u,-9.9,'S',5.9,w=1.15,h=1.35,depth=1.5)
 for t in (0.25,0.5,0.75): s.win(((2,-8.5),(7.2,-8.5)),t,1.0,1.0,2.7)
 for t in (0.3,0.7): s.win(((7.2,-8.5),(7.2,1.0)),t,1.0,1.0,2.7)
 s.win(((-9,-1.5),(2,-1.5)),0.5,1.0,1.0,2.8,'door')
def refine(s):
 s.band(-9,2,-10.5,-1.5,5.35,5.6,mat='trim',off=0.1)
 for u in (-7.9,-5.9,-0.1,1.9):
  for h0,h1 in ((0.9,2.9),(3.6,5.2)): s.box(u-0.28,u+0.28,-10.72,-10.55,h0,h1,mat='accent')
 s.box(-5.2,-1.8,-11.7,-10.4,3.15,3.35,mat='roof')
 for u in (-4.9,-2.1): s.column(u,-11.45,0.35,3.15,0.11); s.box(u-0.16,u+0.16,-11.2,-10.5,2.55,3.15,mat='trim')
 s.steps(((-9,-10.5),(2,-10.5)),0.5,w=2.4,top=0.4,n=3)
 for u,v in ((-8.2,-6),(1.2,-6)):
  s.chimney(u,v,7.2,9.0,w=0.85)
  for du in (-0.25,0,0.25): s.cyl(u+du,v,0.13,9.0,9.45,mat='accent',seg=8)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 8.5 m, chimney pots to 9.45, from 2.5-storey photo proportions; Overture height 4.91 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
