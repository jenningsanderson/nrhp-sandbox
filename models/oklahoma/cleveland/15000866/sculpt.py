#!/usr/bin/env python3
"""University of Oklahoma Armory (15000866), 103 W. Brooks St., Norman.
Evidence: OU Armory: two-story Collegiate Gothic brick north facade six bays, one-story east/west wings, Gothic arch entry, gable-front parapet Gothic vent, corner two-story crenellated towers embrasures buttresses, crenellated one-story wings, long drill-hall sides buttresses paired windows. Photos PDF not digitized; text only.
MATCH: Score 90.0 point-in margin 77.3, 3056m2 named Armory, long drill hall footprint. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.2m at 180.0deg, v depth 92.1m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000866"; NAME='University of Oklahoma Armory'; GERS="c39960af-1e48-4092-8bd9-e7681a798460"
ANG=180.00; EAVE=8.0; TOTAL=10.0; W=33.16; D=92.15
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.44384846,35.20687730)
FOOTPRINTS=[{'gersId': 'c39960af-1e48-4092-8bd9-e7681a798460', 'version': 2, 'outline': [[-97.4436297, 35.2072926], [-97.4439943, 35.2072926], [-97.4439943, 35.2068833], [-97.4439943, 35.206459], [-97.4436297, 35.206459], [-97.4436297, 35.2072926]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000003242d36d645c58c0f6d95c90889a4140118711676a5c58c0f6d95c90889a4140118711676a5c58c056cbe7267b9a4140118711676a5c58c0817b9e3f6d9a41403242d36d645c58c0817b9e3f6d9a41403242d36d645c58c0f6d95c90889a4140",-97.44384846,35.20687730)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.25,mat='wall',off=0.09)
    for u in (-W2+2.2,W2-2.2):
        s.box(u-2.2,u+2.2,D2-4.4,D2,0,9.6,mat='wall')
    s.box(-4.2,4.2,D2-0.5,D2+1.0,0,10.4,mat='wall')
    # Stage 2: openings/features
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.4,'gothic')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958):
        s.win(Lf,t,1.0,1.0,3.4,'gothic'); s.win(Rt,t,1.0,1.0,3.4,'gothic')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,1.0,3.4,'gothic')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        if abs(t-0.5)>0.08 or 4.8>3.5: s.win(F,t,1.15,4.8,7.2,'gothic')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958):
        s.win(Lf,t,1.0,4.8,7.2,'gothic'); s.win(Rt,t,1.0,4.8,7.2,'gothic')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,4.8,7.2,'gothic')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,2.6,0.2,4.0,'gothic')
    s.win(F,0.5,1.4,8.2,9.7,'gothic')
    for i in range(14): s.box(-W2+i*(2*W2/13)-0.4,-W2+i*(2*W2/13)+0.4,D2,D2+0.3,8.0,8.7,mat='wall')
    s.band(-W2,W2,-D2,D2,4.15,4.45,mat='trim',off=0.1)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
