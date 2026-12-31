#!/usr/bin/env python3
"""Gillespie Building (89001963), 102 E. Main St., Geary.
Evidence: Two-story brick commercial building; photo: narrow front with two tall round-arch upper windows, large round-arch storefront window, chamfered corner entry with pediment.
MATCH: chosen GERS bf8690fb-e3e4-4839-bf36-8116328c76e2 v2, score 33.5, dist 6.5m, area 769.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. identity_held: nearest 6.5m but 770m2 footprint is merged block vs narrow front; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=31.9m at -24.5deg, v=24.1m (PCA bbox scaled to footprint area), front=short face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="89001963"; NAME='Gillespie Building'; GERS="bf8690fb-e3e4-4839-bf36-8116328c76e2"
ANG=-24.5; EAVE=7.4; TOTAL=8.2; W=31.9; D=24.1
WALL=[0.46, 0.26, 0.21, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-98.31691506,35.63080164)
FOOTPRINTS=[{'gersId': 'bf8690fb-e3e4-4839-bf36-8116328c76e2', 'version': 2, 'outline': [[-98.3168624, 35.6307787], [-98.3168705, 35.6309125], [-98.3170795, 35.6309144], [-98.3171017, 35.6308955], [-98.3171005, 35.6306677], [-98.3166954, 35.6306649], [-98.3166954, 35.6307778], [-98.3168624, 35.6307787]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000041553b79479458c0b7c13f5bbdd041404ca4349b479458c09d11a5bdc1d04140daaed0074b9458c0a94995cdc1d0414062c0ed644b9458c0c7d8092fc1d04140e542e55f4b9458c05f121db8b9d04140cb72c8bc449458c0181ea0a0b9d04140cb72c8bc449458c07b05b353bdd0414041553b79479458c0b7c13f5bbdd04140",-98.31691506,35.63080164)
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
    for t in [0.333, 0.667]: s.win(F,t,1.05,1.0,3.25)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Lf,t,0.95,1.0,3.25); s.win(Rt,t,0.95,1.0,3.25)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,1.0,3.25)
    for t in [0.333, 0.667]: s.win(F,t,1.05,4.6,6.9)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Lf,t,0.95,4.6,6.9); s.win(Rt,t,0.95,4.6,6.9)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,4.6,6.9)
    # STAGE3 features/materials
    s.win(F,0.5,3.4,0.4,3.6); s.box(-3.2,3.2,D2-0.05,D2+0.22,7.0,7.85,mat='trim')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.win(F,t,1.45,4.15,7.0,'arch') for t in (0.42,0.58)]; s.win(F,0.5,3.6,0.35,3.85,'arch')
    s.win(Rt,0.07,1.5,0.25,3.5,'door'); s.box(W2,W2+0.45,D2-2.4,D2-0.1,3.55,4.1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from documented storeys + photo proportion; Overture height 4.854496002197266 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
