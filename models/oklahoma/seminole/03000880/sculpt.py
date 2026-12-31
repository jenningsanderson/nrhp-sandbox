#!/usr/bin/env python3
"""Strother Memorial Chapel (03000880), 1201 Van Dr., Seminole.
Evidence: Gothic Revival rough-cut sandstone chapel, parapets obscuring low hipped asphalt roof, two crenellated towers flanking south front, large shouldered chimney ~7ft wide between towers with brick soldier-course cap and two clay pots, brick sills/lintels.
MATCH: chosen GERS ebd2f598-1aa5-4101-a8bf-8d592286e36a v4, score 30.4, dist 9.6m, area 120.0m2, sources ['Microsoft ML Buildings']. identity_held: nearest 9.6m score 30.4; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=13.0m at -88.7deg, v=9.3m (PCA bbox scaled to footprint area), front=short face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="03000880"; NAME='Strother Memorial Chapel'; GERS="ebd2f598-1aa5-4101-a8bf-8d592286e36a"
ANG=-88.7; EAVE=4.8; TOTAL=6.4; W=13.0; D=9.3
WALL=[0.52, 0.44, 0.35, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-96.68545515,35.23412448)
FOOTPRINTS=[{'gersId': 'ebd2f598-1aa5-4101-a8bf-8d592286e36a', 'version': 4, 'outline': [[-96.6854026, 35.2340668], [-96.6854058, 35.234184], [-96.6855077, 35.2341821], [-96.6855045, 35.234065], [-96.6854026, 35.2340668]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fae5dda2dd2b58c0298aa1e6f59d414047df49b0dd2b58c08c9fc6bdf99d4140ff29b05bdf2b58c08067d6adf99d4140b130444edf2b58c0b21188d7f59d4140fae5dda2dd2b58c0298aa1e6f59d4140",-96.68545515,35.23412448)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(W2,D2)); Bk=((-W2,D2),(-W2,-D2)); Lf=((-W2,D2),(W2,D2)); Rt=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.35)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.25, 0.5, 0.75]: s.win(F,t,1.05,1.0,4.3)
    for t in [0.25, 0.5, 0.75]: s.win(Lf,t,0.95,1.0,4.3); s.win(Rt,t,0.95,1.0,4.3)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,1.0,4.3)
    # STAGE3 features/materials
    s.box(W2-1.45,W2+0.25,-D2-0.1,-D2+1.6,0,6.0,mat='wall'); s.box(W2-1.45,W2+0.25,D2-1.6,D2+0.1,0,6.0,mat='wall'); s.box(W2-0.35,W2+0.25,-1.05,1.05,0,5.6,mat='wall'); s.chimney(W2,0,5.6,6.7,0.9); s.win(F,0.5,1.3,0.3,3.2,'door')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.box(W2-1.45+i*0.62,W2-1.05+i*0.62,yy,yy+0.34,6.0,6.5,mat='wall') for i in range(3) for yy in (-D2-0.1,-D2+1.26,D2-1.6,D2-0.24)]
    s.band(-W2,W2,-D2,D2,EAVE,EAVE+0.65,mat='wall',off=0.08)
    [s.cyl(W2,dy,0.17,6.55,7.15,mat='accent',seg=8) for dy in (-0.32,0.32)]; s.win(Rt,0.5,1.15,1.0,4.3,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 6.4m from documented storeys + photo proportion; Overture height 4.854474067687988 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
