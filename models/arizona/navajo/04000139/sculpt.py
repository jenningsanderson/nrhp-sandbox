#!/usr/bin/env python3
"""Palmer, A.Z., House (04000139), 26 E. Center, Taylor.
Evidence: One-story Folk Victorian, 40x45ft, stuccoed brick, sandstone foundation, gable-on-hip wood-shingle roof, gable dormers over centre entry + side porches (infilled c.1950), symmetrical 2/2 fenestration, fan/bull's-eye gable ornaments. Photo 1 viewed.
MATCH: score32.0 dist8.0m area154.7, nearest <=25m at Center/First corner, assumptive, margin 25.4; 12.8x12.5m fits 40x45ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.8m at 0deg, v depth 12.5m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="04000139"; NAME="Palmer, A.Z., House"; GERS="8f6dd571-f8ab-4def-8271-bfc5fa47eaca"
ANG=0; EAVE=3.8; TOTAL=7.0; W=12.8; D=12.5
WALL=[0.85, 0.8, 0.72, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stucco"
ANCHOR=(-110.0899294,34.46534283)
FOOTPRINTS=[{'gersId': '8f6dd571-f8ab-4def-8271-bfc5fa47eaca', 'version': 2, 'outline': [[-110.0899946, 34.4652845], [-110.0898606, 34.4652874], [-110.0898642, 34.4654011], [-110.0899982, 34.4653983], [-110.0899946, 34.4652845]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000043f4b578c2855bc0f96a47718e3b4140bb8cac46c0855bc0d51e9b898e3b41403205c655c0855bc0df026443923b4140ba6ccf87c2855bc0970ee72b923b414043f4b578c2855bc0f96a47718e3b4140",-110.0899294,34.46534283)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: centre gable dormer enlarged/raised out of the hip, fan
    # ornament moved onto the dormer gable front, entry porch added.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.4,over=0.45)
    s.win(Bk,0.5,1.2,0.2,2.8,'door')
    for t in (0.2,0.8): s.win(Bk,t,0.95,1.0,2.8); s.win(F,t,0.95,1.0,2.8)
    for t in (0.3,0.7): s.win(Lf,t,0.95,1.0,2.8); s.win(Rt,t,0.95,1.0,2.8)
    s.dormer(0,-D2+0.45,'S',3.85,w=2.4,h=1.8,depth=1.9)     # centre entry dormer
    s.dormer(-W2+0.45,0,'W',3.9,w=2.0,h=1.7,depth=1.7)
    s.dormer(W2-0.45,0,'E',3.9,w=2.0,h=1.7,depth=1.7)
    # fan/bull's-eye on the centre dormer's gable front, not the roof slope
    s.win(((-0.9,-D2+0.4),(0.9,-D2+0.4)),0.5,0.7,5.8,6.5,'disc')
    # recessed centre entry porch
    s.box(-1.7,1.7,-D2-1.5,-D2,0,0.3,mat='trim')
    s.box(-1.8,1.8,-D2-1.6,-D2+0.05,2.95,3.18,mat='roof')
    for u in (-1.55,1.55): s.column(u,-D2-1.35,0.3,2.95,0.14)
    s.band(-W2,W2,-D2,D2,3.5,3.8,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.0m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
