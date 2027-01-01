#!/usr/bin/env python3
"""Sculpt Parry, William D., House (89000987), 115 Main St., Marble.
Evidence (text+photos): Parry house is a front-gabled, one-and-a-half story, vernacular, wood frame building. The front gable end has decorative wood shingles and a small, square window. The vergeboard on the front gable end is decorated with vertical wooden slats. The full-width, front, shed porch has chamfered post supports, a stickwork balustrade, a wooden porch floor, a porch frieze with wooden slats, and a small triangular-shaped pediment above the center bay. The building has a corrugated metal roof, with the remains of a brick chimney. Some of the secondary structures have stone foundations; others have no foundation.
MATCH: score 22.3 dist 17.7m area 60m2 margin 19.3; chosen GERS a42a13f3-ec46-4ee7-803c-42566b42637e v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 8.9m at 88.9deg, v depth 6.8m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; porch across front. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='89000987'; NAME='Parry, William D., House'; GERS='a42a13f3-ec46-4ee7-803c-42566b42637e'
ANG=88.9; EAVE=3.6; TOTAL=5.9; W=8.9; D=6.8
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.188996,39.0720246)
FOOTPRINTS=[{"gersId":'a42a13f3-ec46-4ee7-803c-42566b42637e',"version":1,"outline":[[-107.189036, 39.0719849], [-107.1889579, 39.0719838], [-107.188956, 39.0720643], [-107.1890341, 39.0720654], [-107.189036, 39.0719849]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001171732a19cc5ac025a71bcd368943408934e0e217cc5ac0c06be1c3368943408318e8da17cc5ac0c5da2967398943400b557b2219cc5ac02a166470398943401171732a19cc5ac025a71bcd36894340',-107.188996,39.0720246)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'arch')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-2.45,D2),(2.45,D2),(2.45,D2+1.9),(-2.45,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-2.45,D2),(2.45,D2),(2.45,D2+1.9),(-2.45,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.2,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.2,D2+1.65,0.45,2.95,0.12)
    s.chimney(2.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.9m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
