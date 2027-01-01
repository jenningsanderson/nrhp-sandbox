#!/usr/bin/env python3
"""Johnson, J. Coody, Building (85001744), 124 N. Wewoka St., Wewoka.
Evidence: Two-story dark brick commercial building; photo: corner storefront with awning and white tile piers, regular upper windows on front and long side, flat parapet.
MATCH: chosen GERS 57bacac5-bf3d-41f1-b309-36878af027f6 v4, score 18.3, dist 21.7m, area 195.0m2, sources ['Microsoft ML Buildings']. identity_held: rejected nearest 50m2/1.3m-high fragment at 8.8m; chose 195m2 at 21.7m matching 2-story commercial size; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=26.0m at -1.9deg, v=7.5m (PCA bbox scaled to footprint area), front=short face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="85001744"; NAME='Johnson, J. Coody, Building'; GERS="57bacac5-bf3d-41f1-b309-36878af027f6"
ANG=-1.9; EAVE=7.4; TOTAL=8.2; W=26.0; D=7.5
WALL=[0.34, 0.2, 0.17, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-96.49096440,35.15963900)
FOOTPRINTS=[{'gersId': '57bacac5-bf3d-41f1-b309-36878af027f6', 'version': 4, 'outline': [[-96.4911056, 35.1596769], [-96.4911084, 35.159609], [-96.4908232, 35.1596011], [-96.4908204, 35.159669], [-96.4911056, 35.1596769]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007ab82e466e1f58c09db6eb4a709441409e32ed516e1f58c0da9255116e9441408e07b6a5691f58c0ec7310cf6d9441406b8df799691f58c0af97a608709441407ab82e466e1f58c09db6eb4a70944140",-96.49096440,35.15963900)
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
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(Lf,t,0.95,1.0,3.25); s.win(Rt,t,0.95,1.0,3.25)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,1.0,3.25)
    for t in [0.25, 0.5, 0.75]: s.win(F,t,1.05,4.6,6.9)
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(Lf,t,0.95,4.6,6.9); s.win(Rt,t,0.95,4.6,6.9)
    for t in [0.333, 0.667]: s.win(Bk,t,0.95,4.6,6.9)
    # STAGE3 features/materials
    s.box(-W2*0.62,W2*0.62,D2,D2+1.6,3.1,3.35,mat='accent'); s.win(F,0.5,3.6,0.3,3.0); s.band(-W2,W2,-D2,D2,6.9,7.4,mat='trim',off=0.07)
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.box(x-0.32,x+0.32,D2,D2+0.34,0,3.1,mat='trim') for x in (-7.5,-2.5,2.5,7.5)]
    [s.column(x,D2+1.45,0,3.1,0.07,mat='accent') for x in (-W2*0.58,0,W2*0.58)]; s.win(Rt,0.12,1.6,0.25,3.0,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from documented storeys + photo proportion; Overture height 3.954214572906494 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
