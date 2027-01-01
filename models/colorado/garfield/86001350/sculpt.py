#!/usr/bin/env python3
"""Sculpt Starr Manor (86001350), 901 Palmer Ave., Glenwood Springs.
Evidence (text+photos): It is a large single, detached, two and a half story frame dwelling, covered with vertical and horizontal wood siding on the first floor and fishscale shingles on the second and attic stories. The style is essentially Queen Anne as represented by textured wall surfaces, a wrap-around porch, multi-gabled roof, stained glass transoms, semi-circular projecting bay, and details such as spindles, sunbursts, and pendants. Dominant on the front elevation is the projecting curved entry which .extends above to a second story bay, and .the open porch which wraps around.the front and north side of the house. The porch features ..original Tuscan columns and a recently ^restored balustrade with balusters identical to the turned spindled railing added in 1910. Latticework covering the basement level under the porch, evident in early photos, was also replicated. Second story windows in the projecting bay are also curved, double-hung sash with molded window surrounds.
MATCH: score 90.0 dist 0.0m area 173m2 margin 68.6; chosen GERS 1f1b4487-b5f1-4026-8abb-41fdd5a6de6d v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.9m at 90.0deg, v depth 13.4m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; wrap porch, bay window, cross gable. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86001350'; NAME='Starr Manor'; GERS='1f1b4487-b5f1-4026-8abb-41fdd5a6de6d'
ANG=90.0; EAVE=6.8; TOTAL=11.2; W=12.9; D=13.4
WALL=[0.75, 0.68, 0.55, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.32087100000001,39.545118333333335)
FOOTPRINTS=[{"gersId":'1f1b4487-b5f1-4026-8abb-41fdd5a6de6d',"version":1,"outline":[[-107.320802, 39.545185], [-107.320966, 39.545185], [-107.320966, 39.545063], [-107.320845, 39.545063], [-107.320845, 39.545107], [-107.320802, 39.545107], [-107.320802, 39.545185]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000739f1c0588d45ac087a2409fc8c543403048fab48ad45ac087a2409fc8c543403048fab48ad45ac03ca1d79fc4c54340738577b988d45ac03ca1d79fc4c54340738577b988d45ac00ce9f010c6c54340739f1c0588d45ac00ce9f010c6c54340739f1c0588d45ac087a2409fc8c54340',-107.32087100000001,39.545118333333335)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'arch')
    s.win(Bk,0.125,1.0,0.9,2.8,'arch')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'arch')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'arch')
    s.win(F,0.875,1.05,0.9,2.8,'arch')
    s.win(Bk,0.875,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    s.win(F,0.125,1.05,4.05,5.95,'arch')
    s.win(Bk,0.125,1.0,4.05,5.95,'arch')
    s.win(F,0.375,1.05,4.05,5.95,'arch')
    s.win(Bk,0.375,1.0,4.05,5.95,'arch')
    s.win(F,0.625,1.05,4.05,5.95,'arch')
    s.win(Bk,0.625,1.0,4.05,5.95,'arch')
    s.win(F,0.875,1.05,4.05,5.95,'arch')
    s.win(Bk,0.875,1.0,4.05,5.95,'arch')
    s.win(Lf,0.125,1.0,4.05,5.95,'arch'); s.win(Rt,0.125,1.0,4.05,5.95,'arch')
    s.win(Lf,0.375,1.0,4.05,5.95,'arch'); s.win(Rt,0.375,1.0,4.05,5.95,'arch')
    s.win(Lf,0.625,1.0,4.05,5.95,'arch'); s.win(Rt,0.625,1.0,4.05,5.95,'arch')
    s.win(Lf,0.875,1.0,4.05,5.95,'arch'); s.win(Rt,0.875,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-3.55,D2),(3.55,D2),(3.55,D2+1.9),(-3.55,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.55,D2),(3.55,D2),(3.55,D2+1.9),(-3.55,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.3,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.3,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-3.2,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(3.2,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
