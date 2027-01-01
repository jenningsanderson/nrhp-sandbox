#!/usr/bin/env python3
"""Curtis Hardware Store (89001746), 228 Grand Ave., Paonia, Colorado.
Evidence: Section7+Photos: 1902 two-story brick, rectangular flat roof sloping rear, cast-iron storefront off-centre recessed double doors, display+clerestory windows, oriel windows 2nd floor, engaged Doric columns, tin frieze, bracketed cornice round-arch centre parapet.
MATCH: score90 point-in strip 32.1x8.0m is the narrow-lot building; adjacent strips are neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.7deg, W=32.1m D=8.0m centred CU=0.52 CV=-0.8 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="89001746"; NAME='Curtis Hardware Store'; GERS="23a92064-7bc6-4555-98c9-8fa5276f55d0"
ANG=-0.7; EAVE=8.2; TOTAL=9.4; W=32.1; D=8.0; CU=0.52; CV=-0.8
WALL=[0.6, 0.32, 0.26, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-107.59815572,38.86817216)
FOOTPRINTS=[
 {'gersId': '23a92064-7bc6-4555-98c9-8fa5276f55d0', 'version': 1, 'outline': [[-107.5979655, 38.868127], [-107.5979645, 38.8681993], [-107.5981791, 38.8682012], [-107.5983342, 38.8682028], [-107.5983353, 38.8681305], [-107.5979655, 38.868127]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000b9a8161145e65ac026e318c91e6f4340d1eae40c45e65ac07ef49727216f4340a5e9fd9048e65ac08a2c8837216f43400345871b4be65ac0d725f444216f4340b66224204be65ac07f1475e61e6f4340b9a8161145e65ac026e318c91e6f4340",-107.59815572,38.86817216)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)
    s.box(CU-W2,CU-W2+0.7,CV-2.0,CV+2.0,8.2,9.4,mat='wall')
    # STAGE2 openings/features
    s.win(F,0.42,1.9,0.3,3.8,'door')
    for t in (0.16,0.68):
        s.win(F,t,1.9,0.6,4.2)
    s.win(F,0.9,1.1,0.3,3.4,'door')
    for t in (0.25,0.75):
        s.box(CU-W2-0.55,CU-W2,CV-D2+D*t-1.15,CV-D2+D*t+1.15,4.7,7.6,mat='wall')
        s.win(F,t,1.7,5.0,7.4)
    s.win(F,0.5,1.2,5.0,7.4)
    for t in (0.3,0.6,0.85):
        s.win(Bk,t,1.2,1.2,3.6); s.win(Bk,t,1.2,5.0,7.2)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.7,8.2,mat='trim',off=0.15)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.35,4.65,mat='trim',off=0.1)
    for v in (CV-D2+0.3,CV-1.4,CV+1.4,CV+D2-0.3):
        s.column(CU-W2-0.25,v,4.65,7.7,0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 9.4m parapet; 12ft+ retail ceiling + apartment floor, photo proportion.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
