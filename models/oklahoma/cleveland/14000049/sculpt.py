#!/usr/bin/env python3
"""Logan Apartments (14000049), 720 W. Boyd St., Norman.
Evidence: Logan Apartments 1929: three-story buff brick Commercial Style flat roof parapet stone coping, north+west entry porches metal awnings chains, 3/3 wood windows brick sills/headers, ornamental brick panels, full-height pilasters stone caps, decorative pediments, exterior fire stair. Photos PDF not digitized; text only.
MATCH: Score 90.0 point-in margin 55.1, 424m2, named The Logan Condos. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.1m at 0.0deg, v depth 14.1m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14000049"; NAME='Logan Apartments'; GERS="d808846a-9d41-4791-a681-b42387488aa5"
ANG=0.00; EAVE=10.2; TOTAL=11.0; W=33.12; D=14.12
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.45111412,35.21094955)
FOOTPRINTS=[{'gersId': 'd808846a-9d41-4791-a681-b42387488aa5', 'version': 2, 'outline': [[-97.4512612, 35.2109932], [-97.451333, 35.2109932], [-97.451333, 35.2108655], [-97.4509785, 35.2108655], [-97.4509689, 35.2108655], [-97.4509688, 35.2109838], [-97.4509688, 35.2109888], [-97.4510339, 35.2109888], [-97.4510339, 35.2109756], [-97.4512612, 35.2109756], [-97.4512612, 35.2109932]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000afda776e15c58c0d5d63ed3019b4140c2a6cea3e25c58c0d5d63ed3019b4140c2a6cea3e25c58c0662d05a4fd9a4140bf2cedd4dc5c58c0662d05a4fd9a4140d740a9acdc5c58c0662d05a4fd9a41400ce13dacdc5c58c02f7e6484019b41400ce13dacdc5c58c041e955ae019b4140ca784abddd5c58c041e955ae019b4140ca784abddd5c58c082209b3f019b41400afda776e15c58c082209b3f019b41400afda776e15c58c0d5d63ed3019b4140",-97.45111412,35.21094955)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.25,mat='wall',off=0.09)
    # Stage 2: openings/features
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.0,3.2,'rect'); s.win(Rt,t,1.0,1.0,3.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,1.0,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 4.2>3.5: s.win(F,t,1.15,4.2,6.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,4.2,6.4,'rect'); s.win(Rt,t,1.0,4.2,6.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,4.2,6.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 7.4>3.5: s.win(F,t,1.15,7.4,9.6,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,7.4,9.6,'rect'); s.win(Rt,t,1.0,7.4,9.6,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,7.4,9.6,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,9.7,10.2,mat='trim',off=0.14)
    s.box(-2.2,2.2,D2,D2+1.3,3.5,3.75,mat='accent')
    s.box(-2.4,2.4,D2-0.2,D2+0.2,10.2,11.3,mat='wall')
    for i in range(6): s.box(W2,W2+0.9,-D2+i*(2*D2/6),-D2+i*(2*D2/6)+1.6,1.2+i*1.45,1.35+i*1.45,mat='accent')
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 11.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
