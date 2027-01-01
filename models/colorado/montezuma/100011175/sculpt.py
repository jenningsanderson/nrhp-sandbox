#!/usr/bin/env python3
"""Sculpt Park Point Fire Lookout (100011175), Park Point Lookout Access Road at Mile Marker 10 off Main Park Road, Mesa Verde National Park.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (Park Point Fire Lookout), footprint 6.2x6.1m and photo sheet where available. Inference flagged.
MATCH: score 115.0 dist 0.0m area 38m2 margin 115.0; chosen GERS dad42ea6-f943-46bb-be48-97feeed96378 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 6.2m at 38.5deg, v depth 6.1m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, stone; fire lookout cab. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011175'; NAME='Park Point Fire Lookout'; GERS='dad42ea6-f943-46bb-be48-97feeed96378'
ANG=38.5; EAVE=3.6; TOTAL=5.4; W=6.2; D=6.1
WALL=[0.6, 0.52, 0.42, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-108.46147585714286,37.28062248571428)
FOOTPRINTS=[{"gersId":'dad42ea6-f943-46bb-be48-97feeed96378',"version":1,"outline":[[-108.461502, 37.2806485], [-108.4615177, 37.2806224], [-108.4615019, 37.2805964], [-108.4614665, 37.28059], [-108.4614381, 37.2806081], [-108.4614382, 37.280637], [-108.4614666, 37.280655], [-108.461502, 37.2806485]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000080000007842af3f891d5bc0f295404aeca342409c018981891d5bc034434f6feba34240aee2433f891d5bc00bb03495eaa34240c66cc9aa881d5bc0d5ca845feaa342403728ab33881d5bc0113f5af7eaa3424002881634881d5bc01686c8e9eba3424090cc34ab881d5bc0bd3ac780eca342407842af3f891d5bc0f295404aeca34240',-108.46147585714286,37.28062248571428)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.8,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
