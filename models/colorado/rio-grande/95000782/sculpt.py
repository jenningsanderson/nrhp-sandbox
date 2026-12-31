#!/usr/bin/env python3
"""Monte Vista Library (95000782), 110 Jefferson St., Monte Vista.
Evidence (text+photos): One-story quarry-faced pink rhyolite stone library 16x22ft flat asphalt roof sloping rear, small stone chimney NE corner, central entrance wood LIBRARY sign (lettering not modelled), flower boxes under windows, regularly coursed stone. Photo 1 viewed: tiny stone library.
MATCH: REJECT nearest Carnegie footprint 488m2; 2nd 33.7m2 dist11.2m dims match text exactly; chosen GERS ec79cfdf-0aaa-4830-9803-13aa9188f3be v1 score28.8 dist11.2m area33.7m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 6.7m at 114.9deg, v depth 5.5m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95000782'; NAME='Monte Vista Library'; GERS='ec79cfdf-0aaa-4830-9803-13aa9188f3be'
ANG=114.9; EAVE=3.6; TOTAL=4.2; W=6.7; D=5.5
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='rhyolite stone'
ANCHOR=(-106.14515231666667, 37.580231766666664)
FOOTPRINTS=[{"gersId":'ec79cfdf-0aaa-4830-9803-13aa9188f3be',"version":1,"outline":[[-106.1451421, 37.5802753], [-106.1451975, 37.5802555], [-106.145171, 37.58021], [-106.1451502, 37.5802193], [-106.1451441, 37.5802084], [-106.145109, 37.5802221], [-106.1451421, 37.5802753]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000753117024a895ac09a16067646ca4240807d74ea4a895ac07de9edcf45ca4240f8544e7b4a895ac0f5673f5244ca4240818010244a895ac0070143a044ca424045ad7a0a4a895ac0a76ed34444ca4240bd56427749895ac04ef5bfb744ca4240753117024a895ac09a16067646ca4240',-106.14515231666667,37.580231766666664)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.15,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.15,"rect")
    s.win(Bk,0.12,1.05,0.9,3.15,"rect")
    s.win(Bk,0.88,1.05,0.9,3.15,"rect")
    s.win(Lf,0.18,1.0,0.9,3.15,"rect"); s.win(Rt,0.18,1.0,0.9,3.15,"rect")
    s.win(Lf,0.82,1.0,0.9,3.15,"rect"); s.win(Rt,0.82,1.0,0.9,3.15,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.chimney(2.0,0,3.1,4.8,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
