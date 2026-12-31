#!/usr/bin/env python3
"""Noble Hotel (96000491), 112 N. Noble St., Watonga.
Evidence: 1912 two-story 25ft-wide x130ft-deep brick Prairie Commercial hotel, buff face brick west facade, stepped parapets west/south, corbelled dentil tiers at second-floor roofline, namestone in center parapet step, storefront+porch (balcony removed/restored from photos).
MATCH: chosen GERS 76562618-2f7b-408c-9f62-b73d2804fe7e v4, score 33.7, dist 6.3m, area 319.8m2, sources ['Microsoft ML Buildings']. identity_held: nearest 6.3m; 7.5x42.9m footprint matches documented 25x130ft; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=42.9m at -0.6deg, v=7.5m (PCA bbox scaled to footprint area), front=short face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="96000491"; NAME='Noble Hotel'; GERS="76562618-2f7b-408c-9f62-b73d2804fe7e"
ANG=-0.6; EAVE=7.2; TOTAL=8.4; W=42.9; D=7.5
WALL=[0.62, 0.47, 0.32, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-98.41276130,35.84498775)
FOOTPRINTS=[{'gersId': '76562618-2f7b-408c-9f62-b73d2804fe7e', 'version': 4, 'outline': [[-98.4129987, 35.8450234], [-98.4129996, 35.844956], [-98.4125239, 35.8449521], [-98.412523, 35.8450195], [-98.4129987, 35.8450234]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000987219926e9a58c068ad0dba29ec4140b6d0df956e9a58c08d47a98427ec414060d4a4ca669a58c0e017f26327ec41404276dec6669a58c0bb7d569929ec4140987219926e9a58c068ad0dba29ec4140",-98.41276130,35.84498775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(W2,D2)); Bk=((-W2,D2),(-W2,-D2)); Lf=((-W2,D2),(W2,D2)); Rt=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.25, 0.5, 0.75]: s.win(F,t,1.05,1.0,3.15)
    for t in [0.091, 0.182, 0.273, 0.364, 0.455, 0.545, 0.636, 0.727, 0.818, 0.909]: s.win(Lf,t,0.95,1.0,3.15); s.win(Rt,t,0.95,1.0,3.15)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,1.0,3.15)
    for t in [0.25, 0.5, 0.75]: s.win(F,t,1.05,4.5,6.7)
    for t in [0.091, 0.182, 0.273, 0.364, 0.455, 0.545, 0.636, 0.727, 0.818, 0.909]: s.win(Lf,t,0.95,4.5,6.7); s.win(Rt,t,0.95,4.5,6.7)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,4.5,6.7)
    # STAGE3 features/materials
    s.box(W2,W2+1.1,-2.6,2.6,3.3,3.55,mat='trim'); [s.column(W2+1.0,y,0,3.3,0.11) for y in (-2.4,2.4)]; s.box(W2-0.05,W2+0.28,-1.2,1.2,7.2,8.4,mat='wall'); s.win(Rt,0.5,1.6,0.3,3.1,'door')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    s.box(W2-0.05,W2+0.25,-D2,-1.25,7.2,7.75,mat='wall'); s.box(W2-0.05,W2+0.25,1.25,D2,7.2,7.75,mat='wall')
    s.box(W2+0.28,W2+0.42,-0.85,0.85,7.55,8.15,mat='trim'); s.brackets(Rt,7.15,n=7)
    s.box(W2,W2+1.1,-2.6,2.6,3.55,3.8,mat='trim'); [s.column(W2+1.0,y,3.55,6.4,0.09) for y in (-2.4,2.4)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.4m from documented storeys + photo proportion; Overture height 4.450043678283691 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
