#!/usr/bin/env python3
"""Shumway School (79000420), Off AZ 77, Shumway.
Evidence: One-room brick schoolhouse 22.5x35ft, ~12ft ceiling, stone foundation, gabled cedar-shingle roof, four-gabled wood louvered belfry, 3 windows each side, 2 in front, full-width concrete steps to front door. Photo viewed.
MATCH: score39.9 dist0.1m area80.3, margin 39.9; 10.8x7.4m fits 35x22.5ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.8m at 0deg, v depth 7.4m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="79000420"; NAME="Shumway School"; GERS="43ab4e1e-1450-4a51-94a2-68e9499a76b4"
ANG=0; EAVE=4.4; TOTAL=7.0; W=10.8; D=7.4
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-110.073293,34.4065045)
FOOTPRINTS=[{'gersId': '43ab4e1e-1450-4a51-94a2-68e9499a76b4', 'version': 1, 'outline': [[-110.073234, 34.406471], [-110.073234, 34.406538], [-110.073352, 34.406538], [-110.073352, 34.406471], [-110.073234, 34.406471]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000023bda8ddaf845bc0dfe2e13d0734414023bda8ddaf845bc0664aeb6f09344140284696ccb1845bc0664aeb6f09344140284696ccb1845bc0dfe2e13d0734414023bda8ddaf845bc0dfe2e13d07344140",-110.073293,34.4065045)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.25,0.5,0.75): s.win(F,t,0.95,1.3,3.6); s.win(Bk,t,0.95,1.3,3.6)
    s.win(Rt,0.32,0.95,1.3,3.6); s.win(Rt,0.68,0.95,1.3,3.6)
    s.win(Rt,0.5,1.15,0.2,2.9,'door')
    # Stage 3: materials/refinement
    s.walls(W2-1.6,W2-0.2,-0.7,0.7,6.2,7.7,mat='trim')  # belfry
    s.pyramid(W2-0.9,0,0.95,0.95,7.7,8.8)
    s.win(Rt,0.5,0.7,6.6,7.5,'arch')
    s.steps(Rt,0.5,w=3.6,top=0.65,n=4)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.0m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
