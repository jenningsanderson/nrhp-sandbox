#!/usr/bin/env python3
"""Sculpt Spring Valley School (78000856), E of Larkspur at Spring Valley and Lorraine Rds., Larkspur.
Evidence (text+photos): The schoolhouse itself is a single, detached one-story building made of native lumber purchased from a nearby sawmill. The structure is basically rectangular in shape with a small projection on the south facade. The east or main facade has four bays including a door located in the projection. The west facade has three bays, the south facade one bay, and the north facade no bays. Both the main structure and the projection have gabled roofs. The structure has a stone foundation (now overlaid with cement) and a clapboard exterior built over a balloon frame.
MATCH: score 38.2 dist 1.8m area 82m2 margin 2.9; chosen GERS 0154c2e8-cf38-405a-87a6-d192d8504431 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 11.8m at 90.0deg, v depth 7.0m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; schoolhouse bell cupola. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='78000856'; NAME='Spring Valley School'; GERS='0154c2e8-cf38-405a-87a6-d192d8504431'
ANG=90.0; EAVE=3.6; TOTAL=7.8; W=11.8; D=7.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-104.7700564,39.15207425)
FOOTPRINTS=[{"gersId":'0154c2e8-cf38-405a-87a6-d192d8504431',"version":1,"outline":[[-104.7701029, 39.1521462], [-104.7701029, 39.1520586], [-104.7700755, 39.1520586], [-104.7700755, 39.1520336], [-104.770029, 39.1520336], [-104.770029, 39.1520586], [-104.7700182, 39.1520586], [-104.7700182, 39.1521462], [-104.7701029, 39.1521462]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000008183ac5d49315ac0f79ad486799343408183ac5d49315ac0ab09fda776934340dbfcbfea48315ac0ab09fda776934340dbfcbfea48315ac053f245d6759343402efeb62748315ac053f245d6759343402efeb62748315ac0ab09fda776934340c9946afa47315ac0ab09fda776934340c9946afa47315ac0f79ad486799343408183ac5d49315ac0f79ad48679934340',-104.7700564,39.15207425)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.3,1.3,D2-2.6,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.3,1.55,1.55,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.25,D2),(3.25,D2),(3.25,D2+1.9),(-3.25,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.25,D2),(3.25,D2),(3.25,D2+1.9),(-3.25,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.0,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.0,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.3,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
