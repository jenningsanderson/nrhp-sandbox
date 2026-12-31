#!/usr/bin/env python3
"""Konawa Armory (94000483), 625 N. State St., Konawa.
Evidence: WPA-era armory, light brick/stone, flat roof with raised central block, buttressed bays, central entry with medallion, regular tall windows (photo; armory MPS text).
MATCH: chosen GERS f43a98f3-9fcc-416d-a1c4-29193d1f6f74 v4, score 29.2, dist 10.8m, area 973.8m2, sources ['Microsoft ML Buildings']. identity_held: nearest 10.8m score 29.2; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=37.5m at -89.5deg, v=25.9m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="94000483"; NAME='Konawa Armory'; GERS="f43a98f3-9fcc-416d-a1c4-29193d1f6f74"
ANG=-89.5; EAVE=7.8; TOTAL=9.4; W=37.5; D=25.9
WALL=[0.62, 0.52, 0.39, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-96.75175255,34.96407908)
FOOTPRINTS=[{'gersId': 'f43a98f3-9fcc-416d-a1c4-29193d1f6f74', 'version': 4, 'outline': [[-96.7516122, 34.9642499], [-96.7518965, 34.9642479], [-96.7518929, 34.9639082], [-96.7516086, 34.9639103], [-96.7516122, 34.9642499]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000093910e6a1a3058c0ecd56c8a6c7b4140855e7f121f3058c04bdea5796c7b41400ee665031f3058c051ac0958617b41401c19f55a1a3058c08763a769617b414093910e6a1a3058c0ecd56c8a6c7b4140",-96.75175255,34.96407908)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,1.0,3.45)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,1.0,3.45); s.win(Rt,t,0.95,1.0,3.45)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,1.0,3.45)
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]: s.win(F,t,1.05,4.8,7.3)
    for t in [0.167, 0.333, 0.5, 0.667, 0.833]: s.win(Lf,t,0.95,4.8,7.3); s.win(Rt,t,0.95,4.8,7.3)
    for t in [0.111, 0.222, 0.333, 0.444, 0.556, 0.667, 0.778, 0.889]: s.win(Bk,t,0.95,4.8,7.3)
    # STAGE3 features/materials
    s.box(-4.5,4.5,-D2*0.6,D2,7.8,9.4,mat='wall'); s.win(F,0.5,2.2,0.3,3.8,'door'); [s.box(x-0.4,x+0.4,D2,D2+0.55,0,7.8,mat='wall') for x in range(-15,16,5)]; s.win(F,0.5,1.2,5.2,7.0,'disc')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.box(x-0.55,x+0.55,D2,D2+0.75,0,7.8,mat='wall') for x in range(-15,16,5)]
    s.box(-3.4,3.4,-D2*0.45,D2,9.4,10.0,mat='wall'); s.win(F,0.5,1.55,5.0,7.15,'disc'); s.win(F,0.5,2.3,0.25,3.9,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 9.4m from documented storeys + photo proportion; Overture height 6.763352394104004 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
