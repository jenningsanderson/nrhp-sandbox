#!/usr/bin/env python3
"""Sculpt Cozens Ranch House (88000709), CO 40 1 1/2 mi. S of Fraser, Fraser.
Evidence (text+photos): The Cozens Ranch House is a 1 and % story vernacular board and batten structure constructed in 1874. The ranch house sits 50-75 feet east of the historic wagon road, now U. The Fraser River flows within 200 feet of the rear of the house. (See photo 9 of 10.) Present structures near the ranch house are a house and several buildings across the Fraser River, including the remains of the purported original 1872 Cozens homestead log cabin. The house and stage stop are constructed of six inch thick planked logs and are faced on the exterior, probably at the time of construction, with vertical boards and battens. The post office and the privy addition are of vertical board construction and the east shed has a stone wall sunk two feet into the ground for a cold storage room.
MATCH: score 26.8 dist 13.2m area 251m2 margin 19.9; chosen GERS bfc79cd0-6488-4e11-9e05-105a9821e73b v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 19.3m at 119.4deg, v depth 13.0m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; ranch house, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='88000709'; NAME='Cozens Ranch House'; GERS='bfc79cd0-6488-4e11-9e05-105a9821e73b'
ANG=119.4; EAVE=6.8; TOTAL=11.2; W=19.3; D=13.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.79040185,39.93229425)
FOOTPRINTS=[{"gersId":'bfc79cd0-6488-4e11-9e05-105a9821e73b',"version":1,"outline":[[-105.7903905, 39.9323984], [-105.7905236, 39.9323413], [-105.7904132, 39.9321901], [-105.7902801, 39.9322472], [-105.7903905, 39.9323984]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000006c2409c295725ac0de6badd458f74340d62d4cf097725ac0e51ab0f556f74340e9143f2196725ac0d693540152f743407f0bfcf293725ac0cfe451e053f743406c2409c295725ac0de6badd458f74340',-105.79040185,39.93229425)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'rect')
    s.win(Bk,0.083,1.0,0.9,2.8,'rect')
    s.win(F,0.25,1.05,0.9,2.8,'rect')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'rect')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.05,0.9,2.8,'rect')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.917,1.05,0.9,2.8,'rect')
    s.win(Bk,0.917,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    s.win(F,0.083,1.05,4.05,5.95,'rect')
    s.win(Bk,0.083,1.0,4.05,5.95,'rect')
    s.win(F,0.25,1.05,4.05,5.95,'rect')
    s.win(Bk,0.25,1.0,4.05,5.95,'rect')
    s.win(F,0.417,1.05,4.05,5.95,'rect')
    s.win(Bk,0.417,1.0,4.05,5.95,'rect')
    s.win(F,0.583,1.05,4.05,5.95,'rect')
    s.win(Bk,0.583,1.0,4.05,5.95,'rect')
    s.win(F,0.75,1.05,4.05,5.95,'rect')
    s.win(Bk,0.75,1.0,4.05,5.95,'rect')
    s.win(F,0.917,1.05,4.05,5.95,'rect')
    s.win(Bk,0.917,1.0,4.05,5.95,'rect')
    s.win(Lf,0.125,1.0,4.05,5.95,'rect'); s.win(Rt,0.125,1.0,4.05,5.95,'rect')
    s.win(Lf,0.375,1.0,4.05,5.95,'rect'); s.win(Rt,0.375,1.0,4.05,5.95,'rect')
    s.win(Lf,0.625,1.0,4.05,5.95,'rect'); s.win(Rt,0.625,1.0,4.05,5.95,'rect')
    s.win(Lf,0.875,1.0,4.05,5.95,'rect'); s.win(Rt,0.875,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-5.3,D2),(5.3,D2),(5.3,D2+1.9),(-5.3,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.3,D2),(5.3,D2),(5.3,D2+1.9),(-5.3,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-5.05,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(5.05,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
