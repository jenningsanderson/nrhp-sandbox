#!/usr/bin/env python3
"""Crowley House (87000748), 175 S. Railroad Ave., Willcox.
Evidence: ca.1883 Queen Anne wood-frame, 35x40 ft, L-shaped medium gable roof, gabled dormer, central chimney metal cap, boxed cornice, wood windows plain lintel, central recessed door 1 light blind transom, open porch turned posts wood brackets, clapboard corner boards, brick foundation (inventory form + photo).
MATCH: nearest 169.9m2 at 11.4m vs 194.2m2 at 12.4m south: ambiguous pair, chose nearest; assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.8m at -120.8deg, v depth 12.3m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000748"; NAME="Crowley House"; GERS="0236bac2-6081-443f-8ec3-107520d409d7"
ANG=-120.79; EAVE=3.9; TOTAL=6.4; W=13.8; D=12.3; OX=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-109.83067435,32.25075535)
FOOTPRINTS=[
 {'gersId': '0236bac2-6081-443f-8ec3-107520d409d7', 'version': 2, 'outline': [[-109.8306935, 32.2508371], [-109.8307683, 32.2507302], [-109.8306552, 32.2506736], [-109.8305804, 32.2507805], [-109.8306935, 32.2508371]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fcdf11152a755bc0ce8f1a6e1b2040406dc3cd4e2b755bc04d8f5ced1720404026906d7429755bc03cfc901216204040b6acb13a28755bc0bdfc4e9319204040fcdf11152a755bc0ce8f1a6e1b204040",-109.83067435,32.25075535)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    # L-shaped plan: main block left, rear wing right, open notch at front-right
    MX=W2-4.2; NY=D2-4.6
    s.walls(-W2,MX,-D2,D2,0,EAVE)
    s.walls(MX,W2,-D2,NY,0,EAVE-0.25)
    s.roof_gable(-W2,MX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.roof_gable(MX,W2,-D2,NY,EAVE-0.25,TOTAL-0.7,axis='v',over=0.32)
    Fm=((-W2,D2),(MX,D2)); notch=((MX,NY),(W2,NY)); wing=((W2,NY),(W2,-D2))
    s.win(Fm,0.22,1.0,1.05,2.75); s.win(Fm,0.78,1.0,1.05,2.75)
    s.win(Fm,0.5,1.15,0.22,2.45,'door')
    s.win(notch,0.5,0.95,1.05,2.75)  # window on the L notch wall
    for t in (0.25,0.5,0.75): s.win(Lf,t,0.95,1.05,2.75)
    for t in (0.3,0.7): s.win(wing,t,0.95,1.05,2.75)
    s.win(Bk,0.2,0.95,1.05,2.75); s.win(Bk,0.82,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+0.8,MX-0.4,D2,D2+1.9,0,0.5,mat='trim')
    for u in (-W2+1.1,-2.6,0.6,MX-0.7): s.column(u,D2+1.7,0.5,3.3,0.08)
    s.roof_hip(-W2+0.6,MX-0.2,D2-0.3,D2+2.1,3.55,4.2,1.2)
    s.brackets(((-W2+1.1,D2+1.7),(MX-0.7,D2+1.7)),3.3,n=6)
    s.dormer(-2.1,D2-1.5,'N',4.2,w=1.5,h=1.3)
    s.chimney(0,0,5.0,7.0,0.75)
    s.band(-W2,MX,-D2,D2,0,0.5,mat='accent',off=0.05)  # brick foundation, L plan
    s.band(MX,W2,-D2,NY,0,0.5,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
