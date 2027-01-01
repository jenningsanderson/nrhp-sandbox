#!/usr/bin/env python3
"""Sculpt Lebanon School (96000543), 24925 Co. Rd. T, Dolores.
Evidence (text+photos): The site consists of the south facing 1907 schoolhouse with its 1916 addition, a small teacherage to the northeast, a modern storage shed directly north of the school, a historic woodshed to the northwest, and a modern two-car garage to the southwest. The schoolhouse is a rectangular plan, horizontal wood-sided building on a sandstone foundation with intersecting gable and hip roof, a pair of classical porticos, and a hipped roof cupola. The squared portico columns of the main entry, the large paired windows with transoms, and the pedimented gable with roundel provides this rural schoolhouse with the appearance of a classical temple. The northwest corner of the school is supported by a concrete foundation. The pedimented gable end contains a roundel and an open cupola, with a large school bell, occupies the gable ridge. The cupola has flared shingle sides and squared corner columns which support a hip roof with a tall slender finial.
MATCH: score 90.0 dist 0.0m area 364m2 margin 69.6; chosen GERS 3c0ffc2d-d67d-4d64-96ac-b4f2526bb8fd v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.7m at 0.5deg, v depth 15.3m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, stucco/brick; school, cupola. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='96000543'; NAME='Lebanon School'; GERS='3c0ffc2d-d67d-4d64-96ac-b4f2526bb8fd'
ANG=0.5; EAVE=3.6; TOTAL=8.2; W=23.7; D=15.3
WALL=[0.75, 0.68, 0.55, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco/brick'
ANCHOR=(-108.5921329,37.4578707)
FOOTPRINTS=[{"gersId":'3c0ffc2d-d67d-4d64-96ac-b4f2526bb8fd',"version":1,"outline":[[-108.5919979, 37.4578027], [-108.5919999, 37.4579407], [-108.5922679, 37.4579387], [-108.5922659, 37.4578007], [-108.5919979, 37.4578027]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003ef3284be3255bc0a042644799ba42400f6f8c53e3255bc0f10005cd9dba42401e3e9fb7e7255bc050093ebc9dba42404ec23bafe7255bc0ff4a9d3699ba42403ef3284be3255bc0a042644799ba4240',-108.5921329,37.4578707)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.0,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.071,1.05,0.9,2.8,'rect')
    s.win(Bk,0.071,1.0,0.9,2.8,'rect')
    s.win(F,0.214,1.05,0.9,2.8,'rect')
    s.win(Bk,0.214,1.0,0.9,2.8,'rect')
    s.win(F,0.357,1.05,0.9,2.8,'rect')
    s.win(Bk,0.357,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.643,1.05,0.9,2.8,'rect')
    s.win(Bk,0.643,1.0,0.9,2.8,'rect')
    s.win(F,0.786,1.05,0.9,2.8,'rect')
    s.win(Bk,0.786,1.0,0.9,2.8,'rect')
    s.win(F,0.929,1.05,0.9,2.8,'rect')
    s.win(Bk,0.929,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-6.5,D2),(6.5,D2),(6.5,D2+1.9),(-6.5,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-6.5,D2),(6.5,D2),(6.5,D2+1.9),(-6.5,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-6.25,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(6.25,D2+1.65,0.45,2.95,0.12)
    s.chimney(6.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
