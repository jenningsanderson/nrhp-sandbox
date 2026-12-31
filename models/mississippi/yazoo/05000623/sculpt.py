#!/usr/bin/env python3
"""Mosely-Woods House (05000623), 1461 Bell Rd., Yazoo City.
Evidence: C.1860 one-story frame planter's cottage, Greek Revival, asphalt gabled roof, three brick end chimneys, full-width front porch recessed under main roof on six round Doric columns, five-bay facade with four 6/6 windows and central four-panel door with sidelights/transom, side elevations three bays, rear additions, weatherboard, brick foundation.
MATCH: Nearest footprint 48.2m, score 0 (distance), 157.0m2, 17.8x9.9m; 47.4m2 building 76.7m away rejected as outbuilding. Assumptive rural point offset flagged.
Frame: u width 17.8m at -69deg, v depth 9.9m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="05000623"; NAME="Mosely-Woods House"; GERS="d9ad125b-6896-43c8-ada2-0737904f7627"
ANG=-69; EAVE=4.6; TOTAL=6.7; W=17.8; D=9.9
WALL=[0.87, 0.85, 0.79, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-90.43479838, 32.82248188)
FOOTPRINTS=[
 {
  "gersId": "d9ad125b-6896-43c8-ada2-0737904f7627",
  "version": 4,
  "outline": [
   [
    -90.4347631,
    32.8225033
   ],
   [
    -90.4347854,
    32.8225627
   ],
   [
    -90.4348864,
    32.822536
   ],
   [
    -90.4348296,
    32.8223842
   ],
   [
    -90.4347456,
    32.8224064
   ],
   [
    -90.4347802,
    32.8224987
   ],
   [
    -90.4347631,
    32.8225033
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007c009c28d39b56c0112dc3c947694040cf712486d39b56c069b40bbc49694040695ec42dd59b56c02ee411dc486940404cd5873fd49b56c0a2dfade2436940401d8535dfd29b56c0b302e89c44694040b2fc5470d39b56c052c02ca3476940407c009c28d39b56c0112dc3c947694040",-90.43479838,32.82248188)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-W2,W2,-D2,D2,0,.8,mat='accent')
    s.walls(-W2,W2,-D2,D2-2.4,.8,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=.45)  # low gable carried over recessed porch as one slope
    Fm=((-W2,D2-2.4),(W2,D2-2.4))
    for t in (.14,.34,.66,.86): s.win(Fm,t,1.05,1.5,3.9)
    s.win(Fm,.5,1.5,.8,3.7,'door')
    for seg in (((-W2,-D2),(-W2,D2-2.4)),((W2,D2-2.4),(W2,-D2))):
        for t in (.25,.5,.75): s.win(seg,t,.95,1.5,3.9)
    for t in (.25,.5,.75): s.win(Bk,t,.95,1.5,3.9)
    for i in range(6):                                  # six round Doric columns to the main roof slope
        u=-W2+.8+i*(W-1.6)/5
        s.column(u,D2-.35,.8,4.82,.19); s.box(u-.3,u+.3,D2-.65,D2-.05,4.55,4.82,mat='trim')
    for d in (-1.05,1.05): s.win(Fm,.5+d/W,.42,1.5,3.7)  # door sidelights
    s.win(Fm,.5,1.7,3.72,4.12)                          # transom
    for u in (-W2+.6,0,W2-.6): s.chimney(u,0,5.5,7.2,.75)
    s.steps(((-W2,D2),(W2,D2)),.5,w=2.2,top=.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
