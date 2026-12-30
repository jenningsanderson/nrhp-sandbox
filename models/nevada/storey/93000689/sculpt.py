#!/usr/bin/env python3
"""Chollar Mansion (93000689), 565 S. D St., Virginia City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. early-1860s square 2.5-story brick Italianate mine-office/residence, stone foundation, dentiled cornice low hip standing-seam roof chimneys each corner balustrade apex, north+south roof dormers, two-story balustraded porch N/E/S (not original), symmetrical openings, west D St elevation three bays central entrance side/transom lights portico, east entrance, narrow double-hung multi-lite windows stone sills/lintels. Small south residence NOT modelled. Photos 1,3 viewed.
MATCH: score48.6 name-sim1.00 dist16.4m margin30.1; 16.0x15.6m square fits text. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.0m at 69.4deg, v depth 15.6m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000689"; NAME="Chollar Mansion"; GERS="5720dbe2-d1d1-4866-833f-c77ec1fc466d"
ANG=69.4; EAVE=7.8; TOTAL=10.4; W=16.0; D=15.6
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.3, 0.3, 0.33, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-119.65214040000001,39.3026744)
FOOTPRINTS=[
 {'gersId': '5720dbe2-d1d1-4866-833f-c77ec1fc466d', 'version': 3, 'outline': [[-119.6520229, 39.3027171], [-119.6521919, 39.3027666], [-119.6522579, 39.3026317], [-119.6520889, 39.3025822], [-119.6520229, 39.3027171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008fef41bebae95dc05138166fbfa64340d54d1883bde95dc01aa9520ec1a64340b043eb97bee95dc0cf1db3a2bca643406ae514d3bbe95dc006ad7603bba643408fef41bebae95dc05138166fbfa64340",-119.65214040000001,39.3026744)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.4,over=0.5)
    s.box(-3.2,3.2,-3.0,3.0,10.25,10.55,mat='roof')  # flat apex
    # Stage 2: openings/features
    for t in (0.18,0.82):
        s.win(F,t,1.0,1.2,3.7); s.win(F,t,1.0,4.7,7.1)
        s.win(Bk,t,1.0,1.2,3.7); s.win(Bk,t,1.0,4.7,7.1)
    s.win(F,0.5,1.6,0.5,3.6,'door'); s.win(F,0.5,1.0,4.7,7.1)
    s.win(Bk,0.5,1.5,0.5,3.6,'door')
    for t in (0.2,0.5,0.8):
        s.win(Lf,t,1.0,1.2,3.7); s.win(Lf,t,1.0,4.7,7.1)
        s.win(Rt,t,1.0,1.2,3.7); s.win(Rt,t,1.0,4.7,7.1)
    # Stage 3: materials/refinement
    for u,v in ((-W2+0.9,D2-0.9),(W2-0.9,D2-0.9),(-W2+0.9,-D2+0.9),(W2-0.9,-D2+0.9)):
        s.chimney(u,v,8.6,11.2,0.95)
    s.dormer(-W2+0.4,0,'W',8.3,w=1.3,h=1.5,depth=1.6); s.dormer(W2-0.4,0,'E',8.3,w=1.3,h=1.5,depth=1.6)
    # two-story porch on back/sides (east in text = -v here) simplified: deck+columns+rail
    s.box(-W2,W2,-D2-2.2,-D2,3.85,4.05,mat='trim'); s.box(-W2,W2,-D2-2.2,-D2,0.35,0.55,mat='trim')
    for u in (-7,-3.5,0,3.5,7):
        s.column(u,-D2-2.0,0.55,3.85,0.13); s.column(u,-D2-2.0,4.05,7.3,0.13)
    s.rail(((-W2,-D2-2.1),(W2,-D2-2.1)),4.05,4.95,n=18); s.rail(((-W2,-D2-2.1),(W2,-D2-2.1)),0.55,1.45,n=18)
    s.box(-1.7,1.7,D2,D2+1.5,3.85,4.05,mat='trim')  # west portico
    s.column(-1.45,D2+1.3,0.5,3.85,0.12); s.column(1.45,D2+1.3,0.5,3.85,0.12)
    s.band(-W2,W2,-D2,D2,7.35,7.8,mat='trim',off=0.1)
    s.steps(F,0.5,w=2.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
