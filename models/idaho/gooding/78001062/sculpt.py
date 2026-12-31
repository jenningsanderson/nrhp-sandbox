#!/usr/bin/env python3
"""Roberts, Morris, Store (78001062), Off U.S. 30, Hagerman, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. One-story basaltic lava-rock store facing south, two stores (west 1892, east bank 1905), Mesker Bros galvanized-iron front, corrugated-tin shed porch, inset double-door entries with side windows and iron pilasters, plate glass with transoms and wood panels below, pressed-tin false front with differing cornices, urn finials, central rectangular false front covering gable peak, gabled roof, 3ft walls. Photo viewed from southeast.
MATCH: Chosen 28cc82bf v4 score24.5 dist15.5m area250.3m2 17.7x16.5m, assumptive flagged: size converges with two-store front in photo. REJECTED nearest 0cb25663 (113.6m2, 8.3m wide = single bay, too narrow for documented two stores) and 11c90b11 (105.8m2) / 2faba35f (46.8m2) fragments.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 17.7m at 0deg, v depth 14.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001062"; NAME='Roberts, Morris, Store'; GERS="28cc82bf-2a45-4461-adbb-8389c7d7547f"
ANG=0; EAVE=4.6; TOTAL=6.4; W=17.7; D=14.0
WALL=[0.16, 0.15, 0.14, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.16, 0.2, 0.24, 1]  ; TEXTURE="stone"  # dark glass accent
ANCHOR=(-114.89777811666666,42.811401499999995)
FOOTPRINTS=[
 {'gersId': '28cc82bf-2a45-4461-adbb-8389c7d7547f', 'version': 4, 'outline': [[-114.8977385, 42.8113306], [-114.8977405, 42.8113995], [-114.8976896, 42.8114003], [-114.8976918, 42.811477], [-114.8979063, 42.8114736], [-114.897902, 42.811328], [-114.8977385, 42.8113306]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000c772e8c74b95cc03d9f5caed9674540dcf2919474b95cc0d13e56f0db674540667d14bf73b95cc0783b0cf7db674540cbb84ec873b95cc0643a747ade674540d557fc4b77b95cc0a0c8ee5dde674540d540f33977b95cc0202a8d98d96745400c772e8c74b95cc03d9f5caed9674540",-114.89777811666666,42.811401499999995)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL-0.6,axis='v',over=0.25)
    s.box(-W2,W2,-D2-0.04,-D2+0.02,0,EAVE,mat='trim')  # Mesker galvanized-iron front (not basalt)
    for u in (-W2+0.25,0,W2-0.25): s.box(u-0.18,u+0.18,-D2-0.14,-D2,0,EAVE,mat='roof')  # iron pilasters
    s.box(-W2,W2,-D2-0.25,-D2+0.1,EAVE,TOTAL,mat='trim')  # pressed-tin false front
    s.box(-W2,0,-D2-0.32,-D2-0.2,TOTAL-0.35,TOTAL-0.12,mat='roof')  # west cornice (differs)
    s.box(0,W2,-D2-0.32,-D2-0.2,TOTAL-0.6,TOTAL-0.38,mat='roof')  # east cornice
    s.box(-2.2,2.2,-D2-0.3,-D2+0.05,TOTAL-0.7,TOTAL+0.5,mat='trim')
    F=((-W2,-D2),(W2,-D2))
    for cx in (-4.4,4.4):
     s.win(F,(cx+W2)/W,1.7,0.25,3.1,'door')
     for dx in (-2.7,2.7): s.win(F,(cx+dx+W2)/W,2.2,0.8,3.3)
    # side windows not documented in text/photo: invented pairs removed (stage-5)
    s.roof_shed_v(-W2,W2,-D2-2.0,-D2,3.35,3.95,over=0.15)
    for u in (-8.4,-4.4,0,4.4,8.4): s.column(u,-D2-1.85,0,3.4,0.09)
    s.band(-W2,W2,-D2,D2,4.25,4.6,mat='trim',off=0.14)
    for u in (-W2+0.3,W2-0.3):  # urn finials: stem + urn body
     s.cyl(u,-D2,0.13,TOTAL-0.1,TOTAL+0.22,mat='trim',seg=8); s.cone(u,-D2,0.3,TOTAL+0.18,TOTAL+0.62,mat='trim',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
