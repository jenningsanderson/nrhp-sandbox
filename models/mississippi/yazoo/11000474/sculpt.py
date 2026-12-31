#!/usr/bin/env python3
"""Rosedale Plantation (11000474), 5302 Bend Rd., Vaughan.
Evidence: C.1891 Victorian cottage, steep gable roofs, pine weatherboard, six exposed chimneys, wrap-around shed porch on nine carved flat columns, 3000 sq ft, 12-ft ceilings, 6/6 sash with shutters, primary elevation south, main block with west addition slightly forward and east addition recessed, ell north of east addition, carved cornice, central door with transom.
MATCH: Nearest isolated footprint 112.4m, score 0, 303.8m2, 23.3x13.1m E-W; 130.7m2 building 159.1m away rejected as carriage-house/garage. Assumptive rural point offset flagged.
Frame: u width 23.3m at 180deg, v depth 13.1m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="11000474"; NAME="Rosedale Plantation"; GERS="5c1c6384-530d-4992-a838-ff0b78694f0c"
ANG=180; EAVE=5.2; TOTAL=9.4; W=23.3; D=13.1
WALL=[0.87, 0.84, 0.77, 1]; ROOF=[0.4, 0.39, 0.38, 1]; ACCENT=[0.35, 0.42, 0.38, 1]; TEXTURE="wood"
ANCHOR=(-90.06619, 32.7955385)
FOOTPRINTS=[
 {
  "gersId": "5c1c6384-530d-4992-a838-ff0b78694f0c",
  "version": 4,
  "outline": [
   [
    -90.066065,
    32.79548
   ],
   [
    -90.066065,
    32.795597
   ],
   [
    -90.066315,
    32.795597
   ],
   [
    -90.066315,
    32.79548
   ],
   [
    -90.066065,
    32.79548
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000419ab1683a8456c0a04fe449d2654040419ab1683a8456c0dae55b1fd6654040fe0e45813e8456c0dae55b1fd6654040fe0e45813e8456c0a04fe449d2654040419ab1683a8456c0a04fe449d2654040",-90.06619,32.7955385)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6,6,-D2+2,D2-2.2,0,EAVE)           # main block
    s.roof_gable(-6,6,-D2+2,D2-2.2,EAVE,TOTAL,axis='u',over=.4)
    s.walls(6,W2,-D2+2.6,D2-1.6,0,4.9)          # west addition, forward (u+ = west)
    s.roof_gable(6,W2,-D2+2.6,D2-1.6,4.6,7.7,axis='v',over=.35)  # west addition, lower than main
    s.walls(-W2,-6,-D2+1.4,D2-3,0,4.9)          # east addition, recessed
    s.roof_gable(-W2,-6,-D2+1.4,D2-3,4.6,7.7,axis='v',over=.35)  # east addition, lower than main
    s.walls(-W2,-6,-D2,-D2+1.4,0,4.4)           # north ell
    s.roof_gable(-W2,-6,-D2,-D2+1.4,4.2,6.7,axis='u',over=.3)  # north ell, lowest roofline
    Lf=((-W2,-D2),(-W2,D2-3)); Rt=((W2,D2-1.6),(W2,-D2+2.6)); Bk=((6,-D2+2),(-6,-D2+2))
    Fm=((-6,D2-2.2),(6,D2-2.2))
    for t in (.16,.84):
        s.win(Fm,t,1.05,1.4,4.0)
    s.win(Fm,.5,1.4,0,3.3,'door')
    for seg in (((6,D2-1.6),(W2,D2-1.6)),((-W2,D2-3),(-6,D2-3))):
        for t in (.3,.7): s.win(seg,t,1.0,1.4,3.9)
    for seg in (Lf,Rt):
        for t in (.3,.65): s.win(seg,t,.95,1.4,3.9)
    for t in (.2,.4,.6,.8): s.win(Bk,t,.95,1.4,3.9)
    s.roof_shed_v(-W2,W2,D2-2.2,D2+.55,4.35,3.72,over=.1)  # wrap shed porch roof, pitched
    s.roof_shed_u(W2-2.2,W2+.35,-D2+2,D2+.4,4.35,3.72,over=.1)
    for i in range(9):                                   # nine carved flat columns, read as flat posts
        u=-W2+.8+i*(W-1.6)/8
        s.box(u-.19,u+.19,D2+.02,D2+.28,0,3.72,mat='trim')
        s.box(u-.26,u+.26,D2-.02,D2+.32,3.35,3.72,mat='trim')  # carved capital read
    for v in (-2.5,.5,3.5): s.box(W2+.02,W2+.28,v-.19,v+.19,0,3.72,mat='trim')
    s.rail(((-W2+.6,D2+.22),(-1.4,D2+.22)),0,.92,n=11)
    s.rail(((1.4,D2+.22),(W2-.6,D2+.22)),0,.92,n=11)
    s.rail(((W2+.22,-D2+2.4),(W2+.22,D2+.2)),0,.92,n=9)
    s.brackets(Fm,4.85,n=13)                             # carved cornice read
    for t in (.16,.84):
        for d in (-.82,.82): s.box(-6+12*t+d-.18,-6+12*t+d+.18,D2-2.2,D2-2.12,1.4,4.0,mat='accent')  # shutters
    for u,v in ((-8,0),(-3,0),(3,0),(8,0),(-W2+1.5,-2),(W2-1.5,-2)):
        s.chimney(u,v,7.6,10.0,.65)
    s.band(-6,6,-D2+2,D2-2.2,4.85,5.2,mat='trim',off=.08)
    s.steps(((-W2,D2+.4),(W2,D2+.4)),.5,w=2.4,top=.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 9.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
