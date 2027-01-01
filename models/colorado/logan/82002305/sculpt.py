#!/usr/bin/env python3
"""I and M Building (82002305), 223 Main St., Sterling.
Evidence (text+photos): 2-story brick/limestone Georgian Revival commercial, common-bond west/header-mosaic north brick, north facade 3 bays large square central bay flanking arch windows, storefronts. Photo1 viewed: long 2-story block. Footprint merged block.
MATCH: candidate#0 score90.0 dist0.0m area1494m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: merged downtown-block footprint 1494m2; modelled documented 2-story block frontage. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 48m at 64.0deg, v depth 16m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82002305'; NAME='I and M Building'; GERS='365ece78-ea44-425a-8661-b60248692356'
ANG=64.0; EAVE=7.6; TOTAL=8.4; W=48; D=16
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.20833673333334, 40.62339323333333)
FOOTPRINTS=[{"gersId":'365ece78-ea44-425a-8661-b60248692356',"version":1,"outline":[[-103.2080964, 40.623533], [-103.2083916, 40.6236645], [-103.2087014, 40.6232637], [-103.2084062, 40.6231323], [-103.2083284, 40.6232329], [-103.2080964, 40.623533]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000951a907351cd59c0077de9edcf4f4440b6b0b84956cd59c08d96033dd44f444048e81d5d5bcd59c05924dc1ac74f44402752f58656cd59c067ca98ccc24f4440fe34a44055cd59c047a57d18c64f4440951a907351cd59c0077de9edcf4f4440',-103.20833673333334,40.62339323333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.07,'arch')
        s.win(Bk,t,1.05,0.9,3.07,'arch')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,3.07,'arch'); s.win(Rt,t,1.0,0.9,3.07,'arch')
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.4,6.57,'arch')
        s.win(Bk,t,1.05,4.4,6.57,'arch')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,4.4,6.57,'arch'); s.win(Rt,t,1.0,4.4,6.57,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.72,mat='trim',off=0.06)  # belt course
    s.box(-15.4,15.4,D2,D2+2.4,3.0,3.22,mat='roof')  # canopy/awning
    s.column(-13.4,D2+2.1,0,3.0,0.13); s.column(13.4,D2+2.1,0,3.0,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
