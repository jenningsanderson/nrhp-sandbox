#!/usr/bin/env python3
"""Johnson--Tillotson House (87000743), 124 N. Curtis, Willcox.
Evidence: c.1900 Western Colonial Revival, 1.5 story, 50x35 ft, adobe/stucco, high hipped gable roof, boxed cornice, 1/1 DH windows plain lintel, off-center panel door, recessed platform porch without rail, chimneys offset (inventory form + photo; Text is Section 8 addendum only).
MATCH: REJECTED point-in 'Elsie S. Hogan Community Library' 745m2 merged footprint (far larger than 50x35ft house); chose 149m2 candidate 23.8m away by size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.6m at -28.5deg, v depth 9.0m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000743"; NAME="Johnson--Tillotson House"; GERS="53c37505-0ecc-4100-81f7-216fb80fe486"
ANG=-28.52; EAVE=4.4; TOTAL=7.0; W=16.6; D=9.0; OX=0.0
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-109.83360423,32.25363020)
FOOTPRINTS=[
 {'gersId': '53c37505-0ecc-4100-81f7-216fb80fe486', 'version': 1, 'outline': [[-109.8337046, 32.2536304], [-109.8335499, 32.2535588], [-109.8335038, 32.25363], [-109.8336586, 32.2537016], [-109.8337046, 32.2536304]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000096e1896a5b755bc0bda200f6762040406105aee158755bc077ce609d74204040df85522058755bc06aa4a5f276204040dec199a95a755bc0b078454b7920404096e1896a5b755bc0bda200f676204040",-109.83360423,32.25363020)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_hip(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,2.88,over=0.38)
    s.win(F,0.22,1.0,1.05,2.75)
    s.win(F,0.72,1.0,1.05,2.75)
    s.win(F,0.88,1.0,1.05,2.75)
    s.win(F,0.45,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-2.5,1.5,D2,D2+1.6,0,0.35,mat='trim')  # recessed platform porch
    for u in (-2.3,1.3): s.column(u,D2+1.45,0.35,3.1,0.09)
    s.roof_shed_v(-2.7,1.7,D2,D2+1.8,3.35,3.05)
    s.chimney(-4,0,5.2,7.6,0.7); s.chimney(4.5,-1,5.2,7.6,0.7)
    s.dormer(0,D2-1.2,'N',4.6,w=1.6,h=1.4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
