#!/usr/bin/env python3
"""Soto, Pablo, House (87000744), 108 E. Stewart, Willcox.
Evidence: ca.1880 Queen Anne, adobe/stucco, 45x35 ft, medium hipped gable with cross dormers, boxed cornice, 6/1 DH windows moulded trim, central door with 1 light + blind transom, open platform porch open rail, decorative fish-scale shingle (inventory form + photo).
MATCH: REJECTED point-in 376m2 merged footprint; chose 165.8m2 candidate 4.6m away matching 45x35ft house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16m at 151.6deg, v depth 10m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000744"; NAME="Soto, Pablo, House"; GERS="20cba8c9-57c4-4c97-b06b-60a821cb3369"
ANG=151.59; EAVE=4.2; TOTAL=6.8; W=16; D=10; OX=0.0
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="stucco"
ANCHOR=(-109.83159664,32.25336543)
FOOTPRINTS=[
 {'gersId': '20cba8c9-57c4-4c97-b06b-60a821cb3369', 'version': 1, 'outline': [[-109.831498, 32.2534456], [-109.8315872, 32.2534867], [-109.8316671, 32.2533628], [-109.8316153, 32.2533389], [-109.8316367, 32.2533058], [-109.8315993, 32.2532886], [-109.8315729, 32.2533296], [-109.831498, 32.2534456]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000001f2c634337755bc055a8c9e7702040406cf184b938755bc0493c8f407220404030eaa4083a755bc0f10236316e2040409b16612f39755bc0fe26b9686d204040d129238939755bc08d710f536c204040183845ec38755bc08db9c6c26b2040405a6f8a7d38755bc0ec8db51a6d2040401f2c634337755bc055a8c9e770204040",-109.83159664,32.25336543)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_hip(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,3.2,over=0.38)
    s.win(F,0.18,1.0,1.05,2.75)
    s.win(F,0.82,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+1,W2-1,D2,D2+1.9,0,0.4,mat='trim')
    for u in (-W2+1.2,-2.5,2.5,W2-1.2): s.column(u,D2+1.75,0.4,3.2,0.08)
    s.roof_hip(-W2+0.8,W2-0.8,D2-0.4,D2+2.1,3.45,4.1,1.2)
    s.rail(((-W2+1,D2+1.85),(-0.8,D2+1.85)),0.4,1.15,n=11); s.rail(((0.8,D2+1.85),(W2-1,D2+1.85)),0.4,1.15,n=11)
    s.dormer(-4,D2-1.4,'N',4.4,w=1.5,h=1.3); s.dormer(4,D2-1.4,'N',4.4,w=1.5,h=1.3)
    s.chimney(0,-1,5.4,7.4,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
