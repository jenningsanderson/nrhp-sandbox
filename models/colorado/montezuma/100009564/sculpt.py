#!/usr/bin/env python3
"""Sculpt Exon & Rush Meat Market and Mercantile (100009564), 315 Central Ave., Dolores.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (Exon & Rush Meat Market and Mercantile), footprint 18.2x15.4m and photo sheet where available. Inference flagged.
MATCH: score 24.1 dist 15.9m area 282m2 margin 9.6; chosen GERS ce7fd3c2-a5d7-4b4f-9713-6661498aa372 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.2m at 8.8deg, v depth 15.4m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100009564'; NAME='Exon & Rush Meat Market and Mercantile'; GERS='ce7fd3c2-a5d7-4b4f-9713-6661498aa372'
ANG=8.8; EAVE=3.6; TOTAL=8.8; W=18.2; D=15.4
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-108.50387975000001,37.47240725)
FOOTPRINTS=[{"gersId":'ce7fd3c2-a5d7-4b4f-9713-6661498aa372',"version":3,"outline":[[-108.503791, 37.472488], [-108.503995, 37.472464], [-108.503968, 37.472326], [-108.503765, 37.472351], [-108.503791, 37.472488]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003a419b1c3e205bc050e09d7c7abc42403e963e7441205bc0c8444ab379bc4240c18eff0241205bc07786a92d75bc4240a5f78daf3d205bc0d09d60ff75bc42403a419b1c3e205bc050e09d7c7abc4240',-108.50387975000001,37.47240725)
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
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
