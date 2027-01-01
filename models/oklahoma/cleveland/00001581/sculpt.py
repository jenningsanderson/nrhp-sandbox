#!/usr/bin/env python3
"""Norman Public Library (00001581), 329 S. Peters Ave., Norman.
Evidence: Norman Public Library: Italian Renaissance blond brick one-story raised basement, low flat-topped hipped asphalt roof broad boxed eaves, projecting central entry pavilion brick parapet concrete arch, flanking three arched 16-pane casements fanlights each floor, concrete beltcourse. Photos viewed.
MATCH: Score 90.0 point-in, 306m2 original; 456m2 candidate is later addition, rejected. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.6m at -64.2deg, v depth 14.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001581"; NAME='Norman Public Library'; GERS="32074a30-c54b-4614-9fb0-1b05c569a6bb"
ANG=-64.19; EAVE=5.2; TOTAL=7.0; W=20.58; D=14.93
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.44006295,35.21910310)
FOOTPRINTS=[{'gersId': '32074a30-c54b-4614-9fb0-1b05c569a6bb', 'version': 1, 'outline': [[-97.4400379, 35.2192156], [-97.4401861, 35.2191575], [-97.440088, 35.2189906], [-97.4399398, 35.2190487], [-97.4400379, 35.2192156]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000860b994295c58c0f262bc410f9c4140d8e951022c5c58c029965b5a0d9c41402cd7db662a5c58c0d2904ce2079c41405d4d43f9275c58c09c5dadc9099c41400860b994295c58c0f262bc410f9c4140",-97.44006295,35.21910310)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.78,over=0.4)
    s.box(-2.6,2.6,D2-0.4,D2+1.2,0,6.4,mat='wall')
    # Stage 2: openings/features
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 0.7>3.5: s.win(F,t,1.15,0.7,2.2,'arch')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,0.7,2.2,'arch'); s.win(Rt,t,1.0,0.7,2.2,'arch')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,0.7,2.2,'arch')
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 3.0>3.5: s.win(F,t,1.15,3.0,4.9,'arch')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,3.0,4.9,'arch'); s.win(Rt,t,1.0,3.0,4.9,'arch')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,3.0,4.9,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,2.2,0.4,4.6,'arch')
    s.band(-W2,W2,-D2,D2,2.45,2.75,mat='trim',off=0.1)
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
