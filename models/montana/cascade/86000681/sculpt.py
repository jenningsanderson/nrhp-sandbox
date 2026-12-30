#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office and Courthouse--Great Falls (86000681),
215 First Ave N. Read S7 + Photos pp.1,3,5 (captions 2,4,6; views NW, S
front, NE). Evidence: original 3-story Second Renaissance Revival block,
symmetrical front (south, First Ave) w/ projecting central salient: 3
segmental-arched entry bays, round-arched multi-light windows aligned above
extending through 2nd+3rd floors, flanking wings 4 bays each, horizontally
rusticated brick 1st story, smooth buff brick above, sandstone trim/belt
courses/coping, terra-cotta entablature, enriched projecting cornice, flat
built-up roof, granite entry stairs, globe lamps; 2-story 1937 west addition
consistent in style/materials (photo p.5: 8-bay south front, rusticated
ground, own entry); 1967 modern additions NW+NE corners, inconsistent but
not obtrusive (p.5 far left low finned block; p.1 small block at E rear).
FOOTPRINT FLAG: Overture/OSM polygon is one merged L (76.7x61.8m bbox):
south strip = original + 1937 west addition; large north arm is merged
rear/annex massing whose height/function S7 does not describe - modeled as
low plain annex following the polygon, flagged, not asserted as historic
fabric. NE 1967 block sits outside polygon, omitted. Heights: Overture ML
9.44m matches 1937 addition only; main parapet 13.6m by photo proportion
(3 tall stories + raised basement + entablature/parapet), chimney 16.0m.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'39dfd9dd-ed3d-48ae-a243-6d2342cf4daf','version':2,
  'outline':[[-111.3040593,47.5070637],[-111.3041155,47.5070639],[-111.3041185,47.5066291],[-111.3037482,47.5066279],[-111.3037484,47.5066067],[-111.303547,47.506606],[-111.3035472,47.5065794],[-111.3033138,47.5065787],[-111.3033137,47.5066053],[-111.3030996,47.5066046],[-111.303098,47.506841],[-111.3034332,47.5068421],[-111.3034317,47.5070617],[-111.3034988,47.507062],[-111.3034983,47.5071361],[-111.3040588,47.5071379],[-111.3040593,47.5070637]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000681", "39dfd9dd-ed3d-48ae-a243-6d2342cf4daf"
MAIN_H, WEST_H, ANNEX_H, TOTAL = 13.6, 9.4, 5.2, 16.0

def block(B, x0, x1, y0, y1, h, roof_h=None):
    B.c = ((x0+x1)/2, (y0+y1)/2)
    for seg in [([x0,y0],[x1,y0]), ([x1,y0],[x1,y1]), ([x1,y1],[x0,y1]), ([x0,y1],[x0,y0])]:
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
    rh = h-0.25 if roof_h is None else roof_h
    B.g.quad("roof", P([x0,y0],rh),P([x1,y0],rh),P([x1,y1],rh),P([x0,y1],rh),
             u=max(2,(x1-x0)/6), v=max(2,(y1-y0)/6), normal=[0,1,0])
    return [([x0,y0],[x1,y0]), ([x1,y0],[x1,y1]), ([x1,y1],[x0,y1]), ([x0,y1],[x0,y0])]

def cornice(B, faces, h, dentils_front=None):
    for seg in faces:
        B.strip(seg[0], seg[1], h-1.35, h-0.95, "trim", 0.10)  # entablature
        B.strip(seg[0], seg[1], h-0.95, h-0.45, "trim", 0.34)  # projecting cornice
        B.strip(seg[0], seg[1], h-0.45, h, "wall", 0.10)       # parapet
        B.strip(seg[0], seg[1], h-0.14, h, "trim", 0.18)       # coping
    if dentils_front:
        seg, n = dentils_front
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.22, h-1.28, h-0.98,
                   mat="trim", trim=False, mullions=0)

def rustication(B, seg, h1=4.6):
    for i in range(6):
        B.strip(seg[0], seg[1], 0.75+i*0.65, 0.88+i*0.65, "wall", 0.09)
    B.strip(seg[0], seg[1], h1, h1+0.32, "trim", 0.16)  # belt course

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # massing blocks following merged polygon, heights per evidence
    main = block(B, -6.7, 43.3, -26.0, 0.0, MAIN_H)
    salient = block(B, 11.0, 25.5, -28.6, -25.6, MAIN_H+0.35)
    west = block(B, -33.3, -6.7, -25.8, 0.0, WEST_H)
    annex1 = block(B, -29.0, 18.2, 0.0, 24.5, ANNEX_H)
    annex2 = block(B, -28.9, 13.2, 24.5, 32.8, ANNEX_H)
    # cornices/parapets (annex plain coping only)
    B.c = (18.3, -13); cornice(B, main, MAIN_H, dentils_front=(main[0], 72))
    B.c = (18.25, -27); cornice(B, salient, MAIN_H+0.35, dentils_front=(salient[0], 22))
    B.c = (-20, -13); cornice(B, west, WEST_H, dentils_front=(west[0], 40))
    for faces, ctr in [(annex1, (-5,12)), (annex2, (-8,28))]:
        B.c = ctr
        for seg in faces:
            B.strip(seg[0], seg[1], ANNEX_H-0.3, ANNEX_H, "trim", 0.14)
    # rusticated ground story + belt course: main front/east, salient, west front/west
    B.c = (18.3,-13); rustication(B, main[0]); rustication(B, main[1])
    B.c = (18.25,-27); rustication(B, salient[0])
    B.c = (-20,-13); rustication(B, west[0]); rustication(B, west[3])
    # basement sandstone band
    for seg, ctr in [(main[0],(18,-13)),(main[1],(18,-13)),(west[0],(-20,-13)),(west[3],(-20,-13))]:
        B.c = ctr; B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.08)
    # ---- main front wings: 4 bays each, 3 floors, window treatment varies
    front = main[0]; B.c = (18.3,-13)
    def ft(x): return (x+6.7)/50.0
    for x in (-4.5, 0.0, 4.4, 8.9, 27.7, 32.2, 36.6, 41.1):
        B.rect(front[0], front[1], ft(x), 1.7, 1.5, 4.15, mullions=1)   # ground
        B.rect(front[0], front[1], ft(x), 1.7, 5.6, 9.3, mullions=1)    # 2nd tall
        B.rect(front[0], front[1], ft(x), 1.6, 10.1, 12.0, mullions=1)  # 3rd
    # salient: 3 segmental-arch entries + 3 tall round-arch windows, pilasters
    sf = salient[0]; B.c = (18.25,-27)
    def st(x): return (x-11.0)/14.5
    for x in (14.2, 18.25, 22.3):
        B.arch(sf[0], sf[1], st(x), 2.5, 1.15, 4.35, mat="accent")
        B.door(sf[0], sf[1], st(x), w=2.1, h0=1.15, h1=3.6, double=True, transom=False)
        B.arch(sf[0], sf[1], st(x), 2.3, 5.5, 12.05, keystone=False)
        B.rect(sf[0], sf[1], st(x), 2.3, 8.55, 8.72, mat="trim", trim=False, mullions=0)
    for x in (11.7, 16.2, 20.3, 24.8):
        B.rect(sf[0], sf[1], st(x), 0.8, 4.95, 12.25, mat="wall", trim=False, mullions=0)
    B.steps(sf[0], sf[1], 0.5, w=13.0, top=1.15, n=5)
    for x in (11.9, 24.6):  # globe lamps on pedestals
        B.column(x, -30.3, 0, 2.2, r=0.34, square=True)
        B.column(x, -30.3, 2.2, 3.1, r=0.07, mat="accent")
        g.cylinder("trim", [x, 3.1, 30.3], 0.26, 0.5, segments=10)
    # salient side windows (narrow returns)
    for seg in (salient[1], salient[3]):
        B.rect(seg[0], seg[1], 0.5, 1.1, 5.8, 9.2, mullions=0)
    # ---- east side: 4 bays, entry at south bay (photo p.1)
    east = main[1]; B.c = (18.3,-13)
    for i, y in enumerate((-22.5, -16.5, -10.5, -4.5)):
        t = (y+26.0)/26.0
        if i == 0:
            B.arch(east[0], east[1], t, 2.0, 1.0, 4.1, mat="accent")
            B.door(east[0], east[1], t, w=1.7, h0=1.0, h1=3.4, double=True, transom=False)
            B.steps(east[0], east[1], t, w=2.6, top=1.0, n=4)
        else:
            B.rect(east[0], east[1], t, 1.7, 1.5, 4.15, mullions=1)
        B.rect(east[0], east[1], t, 1.7, 5.6, 9.3, mullions=1)
        B.rect(east[0], east[1], t, 1.6, 10.1, 12.0, mullions=1)
    # main rear (above annex roof): regular windows
    rear = main[2]
    for x in (-2, 4, 10, 16, 22, 28, 34, 40):
        B.rect(rear[0], rear[1], 1-ft(x), 1.6, 6.2, 9.3, mullions=1)
        B.rect(rear[0], rear[1], 1-ft(x), 1.5, 10.1, 12.0, mullions=1)
    # ---- 1937 west addition: south 8 bays, west 4 bays, own entry
    wf = west[0]; B.c = (-20,-13)
    for i in range(8):
        x = -31.2 + i*3.35; t = (x+33.3)/26.6
        if i == 6:
            B.arch(wf[0], wf[1], t, 1.9, 0.95, 3.9, mat="accent")
            B.door(wf[0], wf[1], t, w=1.6, h0=0.95, h1=3.25, double=True, transom=False)
            B.steps(wf[0], wf[1], t, w=2.4, top=0.95, n=4)
        else:
            B.rect(wf[0], wf[1], t, 1.55, 1.45, 4.0, mullions=1)
        B.rect(wf[0], wf[1], t, 1.55, 5.55, 8.35, mullions=1)
    ww = west[3]
    for i, y in enumerate((-21.5, -15.5, -9.5, -3.5)):
        t = (y+25.8)/25.8
        B.rect(ww[0], ww[1], 1-t, 1.55, 1.45, 4.0, mullions=1)
        B.rect(ww[0], ww[1], 1-t, 1.55, 5.55, 8.35, mullions=1)
    # ---- north annex: plain regular windows (merged massing, flagged)
    for seg, ctr, n in [(annex1[3], (-5,12), 5), (annex1[1], (-5,12), 5),
                        (annex2[2], (-8,28), 8), (annex2[3], (-8,28), 2)]:
        B.c = ctr
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 1.5, 1.6, 4.2, mullions=1)
    # chimney stack w/ cap disc on main roof toward east (photos pp.1,3)
    B.chimney(35.5, -11.0, MAIN_H-0.4, TOTAL-0.55, w=1.7)
    g.cylinder("accent", [35.5, TOTAL-0.35, 11.0], 0.70, 0.14, segments=14)
    g.cylinder("accent", [35.5, TOTAL-0.75, 11.0], 0.30, 0.45, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office and Courthouse--Great Falls", GERS, B,
        [0.86,0.73,0.53,1], [0.34,0.33,0.32,1], [0.17,0.20,0.23,1], MAIN_H, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Buff brick Second Renaissance Revival: rusticated ground story, projecting central salient w/ 3 arched entries + tall round-arch windows through 2nd/3rd floors, 4-bay wings, terra-cotta entablature, projecting cornice, flat roof, 2-story 1937 west addition, chimney. Merged L footprint: north arm modeled as low plain annex (flagged, not asserted historic); ML height 9.44m = west addition, main parapet 13.6m photo proportion. No generator, no photo textures.",
        texture="brick")
