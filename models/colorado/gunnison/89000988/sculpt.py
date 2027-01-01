#!/usr/bin/env python3
"""Sculpt Marble Town Hall (89000988), 407 Main St., Marble.
Evidence (text+photos): The most distinctive architectural feature of a large Colorado-Yule Marble Company cottage is its gambrel roof line. The large cottages have either a front or side gambrel roof, and the Marble Town Hall is representative of the frontgambrel subtype. Typical of the large cottages, the Marble Town Hall is a one and one-half story, wood-frame building with wood siding. The gambrel roof features overhanging eaves and exposed rafter beams. The building has an inset, full-width, open, front porch with post supports and a wooden balustrade. The front gambrel end is sided with square cut shingles, and has a small, four and four, casement-style window.
MATCH: score 28.5 dist 11.5m area 74m2 margin 8.0; chosen GERS fceb5729-e382-4028-86d0-e3fcd1449880 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.0m at 93.6deg, v depth 7.4m, front facade at +v (street side inference where not documented).
Form: 1-story gambrel roof, wood; gambrel/gable town hall, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='89000988'; NAME='Marble Town Hall'; GERS='fceb5729-e382-4028-86d0-e3fcd1449880'
ANG=93.6; EAVE=3.6; TOTAL=6.0; W=10.0; D=7.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.192319725,39.0720393)
FOOTPRINTS=[{"gersId":'fceb5729-e382-4028-86d0-e3fcd1449880',"version":1,"outline":[[-107.1922806, 39.0720865], [-107.1923662, 39.0720823], [-107.1923588, 39.0719921], [-107.1922733, 39.0719963], [-107.1922806, 39.0720865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000f0294a534ecc5ac0d6fd63213a894340c57652ba4fcc5ac06b8f28fe3989434042c6489b4fcc5ac0028981093789434037d9ab344ecc5ac06df7bc2c37894340f0294a534ecc5ac0d6fd63213a894340',-107.192319725,39.0720393)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,EAVE+1.5,2.1,over=0.4)
    s.roof_hip(-W2*0.72,W2*0.72,-D2*0.72,D2*0.72,EAVE+1.5,TOTAL,2.2,over=0.2)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-2.75,D2),(2.75,D2),(2.75,D2+1.9),(-2.75,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-2.75,D2),(2.75,D2),(2.75,D2+1.9),(-2.75,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.5,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.5,D2+1.65,0.45,2.95,0.12)
    s.chimney(2.8,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
