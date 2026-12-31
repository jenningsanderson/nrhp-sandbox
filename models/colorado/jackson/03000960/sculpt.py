#!/usr/bin/env python3
"""Hog Park Guard Station (03000960), Routt National Forest, Cowdry.
Evidence (text+photos): Front-gabled 1-story log cabin 14x28ft, 8ft ceiling, square-notched logs, shake gable, stone/concrete foundation, interior brick ridge chimney, 1 window each E/W/S wall, north door 1-bay roofed porch. Photo1 viewed: log gable end.
MATCH: candidate#0 score15.6 dist24.4m area50m2 name=None evidence=['dist 24.4m']; problem: assumptive sole candidate 24.4m; footprint oversize vs 14x28ft text. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 8.5m at 109.6deg, v depth 4.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03000960'; NAME='Hog Park Guard Station'; GERS='31b0cb1f-816d-4ae9-bc9d-2c620223f79e'
ANG=109.6; EAVE=3.0; TOTAL=4.8; W=8.5; D=4.3
WALL=[0.45, 0.32, 0.2, 1]; ROOF=[0.4, 0.3, 0.22, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log'
ANCHOR=(-106.8143512, 40.998976)
FOOTPRINTS=[{"gersId":'31b0cb1f-816d-4ae9-bc9d-2c620223f79e',"version":4,"outline":[[-106.81439, 40.999002], [-106.814352, 40.998921], [-106.814293, 40.998937], [-106.814331, 40.999018], [-106.81439, 40.999002]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000200c3cf71eb45ac0bd512b4cdf7f4440a9dbd9571eb45ac0d124b1a4dc7f4440271763601db45ac0d6e1e82add7f44409d47c5ff1db45ac0c30e63d2df7f4440200c3cf71eb45ac0bd512b4cdf7f4440',-106.8143512,40.998976)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.25, 0.75]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,2.39,'rect')
        s.win(Bk,t,1.05,0.9,2.39,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,2.39,'rect'); s.win(Rt,t,1.0,0.9,2.39,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(2.4,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(-W2,W2,D2,D2+2.1,2.95,3.18,mat='roof')  # porch roof
    s.box(-W2,W2,D2,D2+2.1,0.28,0.5,mat='trim')  # porch deck
    s.column(-3.5,D2+1.85,0.5,2.95,0.12)
    s.column(-2.1,D2+1.85,0.5,2.95,0.12)
    s.column(-0.7,D2+1.85,0.5,2.95,0.12)
    s.column(0.7,D2+1.85,0.5,2.95,0.12)
    s.column(2.1,D2+1.85,0.5,2.95,0.12)
    s.column(3.5,D2+1.85,0.5,2.95,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 4.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
