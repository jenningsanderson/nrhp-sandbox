#!/usr/bin/env python3
"""Sculpt US Post Office--Rifle Main (86000186), Railroad Ave. and Fourth St., Rifle.
Evidence (text+photos): TOWN STATE DESCRIPTION CONDITION CHECK ONE CHECK ONE X-EXCELLENT _DETERIORATED X_UNALTERED X_ORIGINALSITE —GOOD _RUINS —ALTERED —MOVED _FAIR _UNEXPOSED HATF DESCRIBETHE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE The Rifle Main Post Office is a square brick building with classically inspired Colonial Revival detailing. It has a hipped slate roof, and retains much of its original interior detailing in the public lobby. Rifle contains a number of late-19th and early-20th century red brick sandstone structures. A topographic survey dated 3/22/39 showed the following structures on the site: two one-story frame houses; one two-story frame house; and miscellaneous frame sheds, garages, and coal houses. These include: interior molding brick dentils along the entrance vestibule and the cornice; and entrance with leaded glass adjacent to the door, wooden fluted columns, a band above the front door with thirteen stars, a large cast eagle fronting the transom, and brass and copper lanterns flanking the front steps.
MATCH: score 34.3 dist 5.7m area 144m2 margin 9.1; chosen GERS 6463da10-57e9-479c-abfc-414ff36ed9e3 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.9m at 0.0deg, v depth 14.5m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, brick; arched windows, chimneys. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000186'; NAME='US Post Office--Rifle Main'; GERS='6463da10-57e9-479c-abfc-414ff36ed9e3'
ANG=0.0; EAVE=3.6; TOTAL=6.6; W=9.9; D=14.5
WALL=[0.5, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-107.7843805,39.5327445)
FOOTPRINTS=[{"gersId":'6463da10-57e9-479c-abfc-414ff36ed9e3',"version":2,"outline":[[-107.784438, 39.532679], [-107.784323, 39.532679], [-107.784323, 39.53281], [-107.784438, 39.53281], [-107.784438, 39.532679]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000056ef703b34f25ac00c2252d32ec443400aa0185932f25ac00c2252d32ec443400aa0185932f25ac0aa7d3a1e33c4434056ef703b34f25ac0aa7d3a1e33c4434056ef703b34f25ac00c2252d32ec44340',-107.7843805,39.5327445)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.6,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
