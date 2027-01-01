#!/usr/bin/env python3
"""President's House, University of Oklahoma (76001558), 401 W. Boyd St., Norman.
Evidence: OU President's House: two-story plain box 34x55 ft with one-story east wing 16x24 and two-story west addition 26x26, gracious classic south entrance balcony massive Ionic columns pediment, hipped/gabled shingle roof. Photos viewed.
MATCH: Score 90.0 point-in margin 56.1, 311m2 main+wings. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.9m at -89.3deg, v depth 13.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001558"; NAME="President's House, University of Oklahoma"; GERS="41065759-1922-4576-9b4a-bbf94d435640"
ANG=-89.35; EAVE=7.4; TOTAL=10.0; W=23.88; D=13.03
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="clapboard"
ANCHOR=(-97.42974040,35.21136723)
FOOTPRINTS=[{'gersId': '41065759-1922-4576-9b4a-bbf94d435640', 'version': 4, 'outline': [[-97.4296703, 35.2114759], [-97.4298135, 35.2114745], [-97.4298105, 35.2112586], [-97.4296673, 35.2112599], [-97.4296703, 35.2114759]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000a4dbb77f5b58c033326da4119b414046787b10825b58c00fb8ae98119b41408e3ee603825b58c0d7ff94850a9b4140486a46ab7f5b58c066ba7c900a9b414000a4dbb77f5b58c033326da4119b4140",-97.42974040,35.21136723)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.3,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.0,3.3,'rect'); s.win(Rt,t,1.0,1.0,3.3,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,1.0,3.3,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 4.3>3.5: s.win(F,t,1.15,4.3,6.7,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,4.3,6.7,'rect'); s.win(Rt,t,1.0,4.3,6.7,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,4.3,6.7,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-3.4,-1.15,1.15,3.4): s.column(u,D2+2.0,0.5,6.6,0.30)
    s.box(-4.4,4.4,D2+0.8,D2+2.5,6.6,7.0,mat='trim')
    s.pyramid(0,D2+1.65,4.4,0.95,7.0,8.6,mat='trim')
    s.box(-3.6,3.6,D2,D2+1.9,3.55,3.75,mat='trim')
    s.rail(((-3.6,D2+1.85),(3.6,D2+1.85)),3.75,4.6,n=12)
    s.steps(F,0.5,w=3.2,top=0.55,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
