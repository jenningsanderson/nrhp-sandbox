#!/usr/bin/env python3
"""Smith--Beck House (94000077), 425 Huachuca St., Benson.
Evidence: pre-1900 Colonial Revival: 1330 sq ft, boxed-eave pyramidal roof main portion, three ventilated gable dormers 6-light fixed boxed eaves, hipped extension east kitchen, central panel door leaded glass, 6/1 DH windows, wrap-around veranda turned posts wood-shingle roof, clapboard, brick fireplace (Section 7 + photo).
MATCH: nearest 155.3m2 at 18.4m vs 185.1m2 at 19.7m; chose nearest/size, assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.9m at 175.1deg, v depth 9.8m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000077"; NAME="Smith--Beck House"; GERS="55ef5d59-f1b1-4f70-9355-2c5b9c9f76cc"
ANG=175.05; EAVE=3.7; TOTAL=6.6; W=15.9; D=9.8; OX=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-110.29707930,31.96491788)
FOOTPRINTS=[
 {'gersId': '55ef5d59-f1b1-4f70-9355-2c5b9c9f76cc', 'version': 4, 'outline': [[-110.2969909, 31.9649557], [-110.2971586, 31.9649681], [-110.2971677, 31.9648801], [-110.297, 31.9648676], [-110.2969909, 31.9649557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006aad1ee601935bc0bb96355607f73f40692e81a504935bc0ea2e3f2608f73f405d3baccb04935bc0ab0fda6102f73f405eba490c02935bc053f8229001f73f406aad1ee601935bc0bb96355607f73f40",-110.29707930,31.96491788)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.pyramid(OX,0,W2+0.35,D2+0.35,EAVE,TOTAL)
    s.win(F,0.2,1.0,1.05,2.75)
    s.win(F,0.8,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+0.8,W2-0.8,D2,D2+1.9,0,0.55,mat='trim')
    s.box(W2-0.2,W2+1.7,-D2+1,D2+1.9,0,0.55,mat='trim')
    for u in (-W2+1.2,-2.4,2.4,W2-1.2): s.column(u,D2+1.7,0.55,3.25,0.08)
    s.roof_hip(-W2+0.6,W2-0.6,D2-0.3,D2+2.1,3.5,4.25,1.25)
    s.dormer(-4,D2-1.8,'N',4.35,w=1.4,h=1.25); s.dormer(0,D2-2.4,'N',4.6,w=1.4,h=1.25); s.dormer(4,D2-1.8,'N',4.35,w=1.4,h=1.25)
    s.chimney(-3,-1,4.9,7.1,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
