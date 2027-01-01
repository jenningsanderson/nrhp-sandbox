#!/usr/bin/env python3
"""Sculpt Canyon (Canon) Creek School, District No. 32 (03001360), 0566 Cty Rd. 137, Glenwood Springs.
Evidence (text+photos): The Schoolhouse is a one-story front-gabled building with a rectangular plan, which sits atop a stone foundation parged with concrete in places. A hipped roof bell tower, with original bell, sits along the roofline towards the front. Slatted wood vents make up the four sides of the bell tower, enclosing the bell. A brick chimney is located on the west slope of the roof, adjacent to the bell tower. A second brick chimney stands along the eastern exterior wall, just north of the door. Brick-stamped metal panels over wood siding make up the exterior walls.
MATCH: score 27.8 dist 12.2m area 126m2 margin 27.8; chosen GERS b0464d29-5268-46d0-b8d8-7fd167b1e60d v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 17.6m at 86.1deg, v depth 7.1m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; bell cupola, entry porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03001360'; NAME='Canyon (Canon) Creek School, District No. 32'; GERS='b0464d29-5268-46d0-b8d8-7fd167b1e60d'
ANG=86.1; EAVE=3.6; TOTAL=7.8; W=17.6; D=7.1
WALL=[0.35, 0.22, 0.16, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.4490325,39.58166175)
FOOTPRINTS=[{"gersId":'b0464d29-5268-46d0-b8d8-7fd167b1e60d',"version":2,"outline":[[-107.449067, 39.581743], [-107.449081, 39.581585], [-107.448998, 39.58158], [-107.448984, 39.581739], [-107.449067, 39.581743]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000009fad8383bddc5ac0a6d6fb8d76ca434052103cbebddc5ac00d6c956071ca43400b7e1b62bcdc5ac0fc00a43671ca4340581b6327bcdc5ac064e76d6c76ca43409fad8383bddc5ac0a6d6fb8d76ca4340',-107.4490325,39.58166175)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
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
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-4.85,D2),(4.85,D2),(4.85,D2+1.9),(-4.85,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-4.85,D2),(4.85,D2),(4.85,D2+1.9),(-4.85,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-4.6,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(4.6,D2+1.65,0.45,2.95,0.12)
    s.chimney(4.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
