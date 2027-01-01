#!/usr/bin/env python3
"""Home Stake Oil and Gas Company Building (86001094), 315 E. Broadway, Seminole.
Evidence: Two-story brick commercial/office building; photo: raised parapet, three upper front windows with stone lintels, arched entry, ground storefront, long side elevation with regular windows.
MATCH: chosen GERS 5b1911b4-876d-4b4c-ac5e-998803a29b55 v4, score 90.0, dist 0.0m, area 284.1m2, sources ['Microsoft ML Buildings']. awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=19.9m at 85.9deg, v=14.3m (PCA bbox scaled to footprint area), front=short face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="86001094"; NAME='Home Stake Oil and Gas Company Building'; GERS="5b1911b4-876d-4b4c-ac5e-998803a29b55"
ANG=85.9; EAVE=7.4; TOTAL=8.4; W=19.9; D=14.3
WALL=[0.4, 0.24, 0.19, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.84, 0.78, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-96.66759747,35.22381878)
FOOTPRINTS=[{'gersId': '5b1911b4-876d-4b4c-ac5e-998803a29b55', 'version': 4, 'outline': [[-96.6675539, 35.2239049], [-96.6676987, 35.2239027], [-96.6676943, 35.2237143], [-96.6675414, 35.2237167], [-96.6675442, 35.2238371], [-96.6675523, 35.223837], [-96.6675539, 35.2239049]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004e34fe33b92a58c003756feaa89c41403b055493bb2a58c038fefad7a89c4140708edf80bb2a58c0e21291aba29c4140786e90ffb82a58c0d608b3bfa29c41409be84e0bb92a58c0d410b0b1a69c4140a737482db92a58c04051d9b0a69c41404e34fe33b92a58c003756feaa89c4140",-96.66759747,35.22381878)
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
    for t in [0.25, 0.5, 0.75]: s.win(F,t,1.05,1.0,3.25)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Lf,t,0.95,1.0,3.25); s.win(Rt,t,0.95,1.0,3.25)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,1.0,3.25)
    for t in [0.25, 0.5, 0.75]: s.win(F,t,1.05,4.6,6.9)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Lf,t,0.95,4.6,6.9); s.win(Rt,t,0.95,4.6,6.9)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,4.6,6.9)
    # STAGE3 features/materials
    s.win(F,0.22,1.5,0.3,3.3,'door'); s.box(W2-0.05,W2+0.22,-D2,D2,7.4,8.4,mat='wall'); s.box(W2,W2+1.0,-2.8,1.5,3.2,3.45,mat='accent')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    s.win(Rt,0.5,1.7,0.25,3.5,'arch'); [s.win(Rt,t,1.15,4.55,6.85) for t in (0.3,0.5,0.7)]
    [s.box(W2,W2+0.3,v-0.85,v+0.85,6.85,7.15,mat='trim') for v in (-D2*0.4,0,D2*0.4)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.4m from documented storeys + photo proportion; Overture height 3.6942596435546875 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
