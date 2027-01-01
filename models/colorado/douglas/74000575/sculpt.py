#!/usr/bin/env python3
"""Sculpt Castle Rock Depot (74000575), 420 Elbert St., Castle Rock.
Evidence (text+photos): It was built of native rhyolite stone, a volcanic rock, quarried within a mile of its original and present location. The walls are of double-stone thickness, cut stone, coursed. Only a few   stone railroad depots were construct ed by the D & KG (or any of the railroads)..
MATCH: score 90.0 dist 0.0m area 146m2 margin 62.3; chosen GERS e4bfd966-55b0-4d08-b22b-9ecfc8e9251a v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 13.9m at 167.5deg, v depth 10.4m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, stone; depot wide eaves brackets. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='74000575'; NAME='Castle Rock Depot'; GERS='e4bfd966-55b0-4d08-b22b-9ecfc8e9251a'
ANG=167.5; EAVE=4.1; TOTAL=7.6; W=13.9; D=10.4
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-104.8623495,39.3740665)
FOOTPRINTS=[{"gersId":'e4bfd966-55b0-4d08-b22b-9ecfc8e9251a',"version":3,"outline":[[-104.8624151, 39.3741261], [-104.8624416, 39.3740341], [-104.8622839, 39.3740069], [-104.8622574, 39.3740989], [-104.8624151, 39.3741261]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000e7841acf31375ac03e0a325de3af43406fad403e32375ac05e8b7159e0af43408297cfa82f375ac03afd4575dfaf4340fa6ea9392f375ac01b7c0679e2af4340e7841acf31375ac03e0a325de3af4340',-104.8623495,39.3740665)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'rect')
    s.win(Bk,0.125,1.0,0.9,2.8,'rect')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'rect')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'rect')
    s.win(F,0.875,1.05,0.9,2.8,'rect')
    s.win(Bk,0.875,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.8,D2),(3.8,D2),(3.8,D2+1.9),(-3.8,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.8,D2),(3.8,D2),(3.8,D2+1.9),(-3.8,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.55,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.55,D2+1.65,0.45,2.95,0.12)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 7.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
