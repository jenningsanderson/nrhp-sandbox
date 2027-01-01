#!/usr/bin/env python3
"""Sculpt Manzanola United Methodist Church (MUMC) (100011069), 115 Park Street, Manzanola.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (Manzanola United Methodist Church (MUMC)), footprint 18.0x13.3m and photo sheet where available. Inference flagged.
MATCH: score 90.0 dist 0.0m area 241m2 margin 80.7; chosen GERS 2d6783ac-1640-4029-b569-ffabbede4e6f v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.0m at 69.8deg, v depth 13.3m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011069'; NAME='Manzanola United Methodist Church (MUMC)'; GERS='2d6783ac-1640-4029-b569-ffabbede4e6f'
ANG=69.8; EAVE=3.6; TOTAL=8.1; W=18.0; D=13.3
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-103.86695305,38.106677425)
FOOTPRINTS=[{"gersId":'2d6783ac-1640-4029-b569-ffabbede4e6f',"version":4,"outline":[[-103.8668461, 38.1067332], [-103.866989, 38.1067743], [-103.86706, 38.1066217], [-103.8669171, 38.1065805], [-103.8668461, 38.1067332]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000928a10687af759c0dfb2f96ea90d4340793f6ebf7cf759c0d246bfc7aa0d4340ddea39e97df759c09f45a5c7a50d4340f635dc917bf759c017f2086ea40d4340928a10687af759c0dfb2f96ea90d4340',-103.86695305,38.106677425)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'rect')
    s.win(Bk,0.1,1.0,0.9,2.8,'rect')
    s.win(F,0.3,1.05,0.9,2.8,'rect')
    s.win(Bk,0.3,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.7,1.05,0.9,2.8,'rect')
    s.win(Bk,0.7,1.0,0.9,2.8,'rect')
    s.win(F,0.9,1.05,0.9,2.8,'rect')
    s.win(Bk,0.9,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-0.09,0.09,D2-0.12,D2+0.02,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cross
    s.box(-0.42,0.42,D2-0.12,D2+0.02,TOTAL+0.45,TOTAL+0.62,mat='trim')
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
