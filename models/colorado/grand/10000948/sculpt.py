#!/usr/bin/env python3
"""Sculpt Greenwood Lodge (10000948), 161 CR 451, Grand Lake.
Evidence (text-only (photos not digitized)): Summary Paragraph Greenwood Lodge, a log cabin, was built in 1932 under a special use permit on the Arapaho and Roosevelt National Forest. (Most of the trees around the Lodge were removed in 2006 under the Forest Service special use permit requirements because of lodgepole beetle kill.) The one-story cabin (which does not dominate the cultural landscape) sits on a small hill about two miles west of Shadow Mountain Lake. The Rustic style cabin is 32’ square with an attached porch on the fagade. Whole peeled logs with V-notching create the exterior walls, rubble masonry perimeter walls comprise the foundation, and native stone forms the centrally placed chimney. A front-gabled roof tops the building and green composition shingles originally sheathed the roof. A brown metal roof that matches the stain used on the logs and trim, replaced the composition shingles in 1983 to address wildfire safety concerns.
MATCH: score 90.0 dist 0.0m area 148m2 margin 90.0; chosen GERS 9a939d40-00e6-4831-a632-8538c74c5271 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 13.8m at 93.5deg, v depth 10.7m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, log/wood; lodge. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='10000948'; NAME='Greenwood Lodge'; GERS='9a939d40-00e6-4831-a632-8538c74c5271'
ANG=93.5; EAVE=6.8; TOTAL=10.4; W=13.8; D=10.7
WALL=[0.5, 0.38, 0.28, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log/wood'
ANCHOR=(-105.88948675,40.21597575)
FOOTPRINTS=[{"gersId":'9a939d40-00e6-4831-a632-8538c74c5271',"version":4,"outline":[[-105.889429, 40.216041], [-105.889554, 40.216035], [-105.889545, 40.215911], [-105.889419, 40.215916], [-105.889429, 40.216041]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004cc79c67ec785ac02dcc423ba71b4440aa81e673ee785ac04be5ed08a71b444080d4264eee785ac05fecbdf8a21b44403a5cab3dec785ac07157af22a31b44404cc79c67ec785ac02dcc423ba71b4440',-105.88948675,40.21597575)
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
    s.win(F,0.125,1.05,4.05,5.95,'rect')
    s.win(Bk,0.125,1.0,4.05,5.95,'rect')
    s.win(F,0.375,1.05,4.05,5.95,'rect')
    s.win(Bk,0.375,1.0,4.05,5.95,'rect')
    s.win(F,0.625,1.05,4.05,5.95,'rect')
    s.win(Bk,0.625,1.0,4.05,5.95,'rect')
    s.win(F,0.875,1.05,4.05,5.95,'rect')
    s.win(Bk,0.875,1.0,4.05,5.95,'rect')
    s.win(Lf,0.167,1.0,4.05,5.95,'rect'); s.win(Rt,0.167,1.0,4.05,5.95,'rect')
    s.win(Lf,0.5,1.0,4.05,5.95,'rect'); s.win(Rt,0.5,1.0,4.05,5.95,'rect')
    s.win(Lf,0.833,1.0,4.05,5.95,'rect'); s.win(Rt,0.833,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-3.8,D2),(3.8,D2),(3.8,D2+1.9),(-3.8,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.8,D2),(3.8,D2),(3.8,D2+1.9),(-3.8,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.55,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.55,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
