#!/usr/bin/env python3
"""MANUAL bespoke: Pass Creek Snowshoe Cabin (86003689), 1938, Glacier NP.
Read text S7 + Photos pp.1,3,5 (captions 2,4,6; p.3/5 interiors).
Evidence: 'one-story, rectangular log cabin, measuring 20x26' including the
porch'; 'gable roof with seven log purlins, a metal surface, and a metal
stovepipe'; 'logs are saddle notched, with cement and wood chinking';
'roof extends to a full porch with tie beam on three posts and five post
supports beneath the purlin ends'; sill logs/porch posts on rock pads;
'wood entry is partially metal clad, and windows are centered on the south,
west, and north walls with wood and metal shutters'. Photo p.1: gable-end
front, deep porch under extended roof, log side wall, woodpile under porch.
Door therefore on east gable (only wall without a centered window).
FOOTPRINT FLAG: Overture polygon 10.2x5.7m vs text 26x20ft = 7.9x6.1m incl.
porch. Text dimensions override; model 7.9x6.1 centred in footprint, ridge
along footprint long axis (E-W). Eave 2.6m, ridge 4.3m by photo proportion
(higher ceilings noted in addendum); manifest area-default 5.0/6.33 rejected.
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
 {'gersId':'59c17a82-8ef5-42e3-ad5a-de099bf16902','version':1,
  'outline':[[-113.9071808,48.8960727],[-113.9073174,48.8960723],[-113.9073144,48.8960213],[-113.907178,48.8960248],[-113.9071808,48.8960727]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86003689", "59c17a82-8ef5-42e3-ad5a-de099bf16902"
# cabin body x[-3.95,1.55] (5.5m), porch x[1.55,3.95] (2.4m); width y[-3.05,3.05]
X0, XW, X1, Y0, Y1, EAVE, RIDGE = -3.95, 1.55, 3.95, -3.05, 3.05, 2.6, 4.3
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # log walls: stacked horizontal log courses (geometry) over core box
    B.box("wall", X0, XW, Y0, Y1, 0.25, EAVE)
    for i in range(9):
        h = 0.42 + i * 0.26
        for (x0, x1, y0, y1) in [(X0-.06, XW+.06, Y0-.09, Y0+.09), (X0-.06, XW+.06, Y1-.09, Y1+.09),
                                 (X0-.09, X0+.09, Y0, Y1), (XW-.09, XW+.09, Y0, Y1)]:
            B.box("wall", x0, x1, y0, y1, h-.11, h+.11)
    # saddle-notch corner log ends, alternating
    for cx, cy in [(X0, Y0), (X0, Y1), (XW, Y0), (XW, Y1)]:
        for i in range(9):
            h = 0.42 + i * 0.26
            if i % 2: B.box("trim", cx-.28, cx+.28, cy-.10, cy+.10, h-.10, h+.10)
            else: B.box("trim", cx-.10, cx+.10, cy-.28, cy+.28, h-.10, h+.10)
    # rock pads / sill
    for cx, cy in [(X0, Y0), (X0, Y1), (XW, Y0), (XW, Y1), (X1-.25, Y0+.3), (X1-.25, 0), (X1-.25, Y1-.3)]:
        B.box("trim", cx-.32, cx+.32, cy-.32, cy+.32, 0, 0.28)
    # gable roof, metal, extending over east porch; ridge E-W
    # roof planes only (porch gable OPEN per photo p.1; gable() would close it)
    B.roof_quad("roof", ([X0-.45, Y0-.45], EAVE), ([X1+.45, Y0-.45], EAVE), ([X1+.45, 0], RIDGE), ([X0-.45, 0], RIDGE))
    B.roof_quad("roof", ([X1+.45, Y1+.45], EAVE), ([X0-.45, Y1+.45], EAVE), ([X0-.45, 0], RIDGE), ([X1+.45, 0], RIDGE))
    g.triangle("wall", P([X0, Y0], EAVE), P([X0, Y1], EAVE), P([X0, 0], RIDGE-.05))
    # east gable triangle is open porch gable: overlay log gable at cabin wall XW
    g.triangle("wall", P([XW, Y0], EAVE), P([XW, Y1], EAVE), P([XW, 0], RIDGE-.05))
    # seven log purlins under roof, ends visible at porch gable (photo p.1)
    for k in range(7):
        t = k / 6; y = Y0 + 0.35 + t * (Y1 - Y0 - 0.7)
        h = RIDGE - abs(y) / 3.05 * (RIDGE - EAVE) - 0.18
        B.box("wall", X0-.2, X1+.18, y-.07, y+.07, h-.07, h+.07)
    # porch: tie beam on three posts + side posts (text)
    for y in (Y0+.3, 0, Y1-.3):
        B.column(X1-.25, y, 0.25, EAVE+0.55, r=0.11, mat="wall", square=True)
    B.box("wall", X1-.38, X1-.12, Y0+.15, Y1-.15, EAVE+0.42, EAVE+0.68)  # tie beam
    for y in (Y0+.3, Y1-.3):
        B.column(2.75, y, 0.25, EAVE+0.1, r=0.10, mat="wall", square=True)
    # entry door east wall (partially metal clad -> accent), offset north of centre (photo)
    east = ([XW, Y0], [XW, Y1])
    B.door(east[0], east[1], 0.62, w=0.95, h0=0.28, h1=2.25, transom=False)
    B.rect(east[0], east[1], 0.30, 0.8, 1.25, 2.05, mullions=0)  # porch-side window w/ shutter
    B.rect(east[0], east[1], 0.16, 0.45, 1.25, 2.05, mat="trim", trim=False, mullions=0)
    # centered windows south, west, north with shutters (text)
    for seg in [([X0, Y0], [XW, Y0]), ([XW, Y1], [X0, Y1]), ([X0, Y1], [X0, Y0])]:
        B.rect(seg[0], seg[1], 0.5, 0.85, 1.2, 2.05, mullions=1)
        B.rect(seg[0], seg[1], 0.5-0.85/5.5, 0.42, 1.2, 2.05, mat="trim", trim=False, mullions=0)
        B.rect(seg[0], seg[1], 0.5+0.85/5.5, 0.42, 1.2, 2.05, mat="trim", trim=False, mullions=0)
    # metal stovepipe through roof near west end (photo p.1, interior p.3)
    g.cylinder("accent", [-2.2, RIDGE-0.55, 0], 0.09, 1.15, segments=10)
    g.cylinder("accent", [-2.2, RIDGE+0.55, 0], 0.14, 0.10, segments=10)
    # woodpile under porch south side (photo p.1) - stacked log ends
    for row in range(3):
        B.box("wall", 1.85, 3.35, -2.85+row*0.05, -2.35-row*0.05, 0.3+row*0.26, 0.54+row*0.26)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Pass Creek Snowshoe Cabin", GERS, B,
      [0.42,0.30,0.19,1],[0.55,0.56,0.54,1],[0.16,0.18,0.20,1], EAVE, RIDGE+0.6,
      "Manual bespoke from text S7 + Photos pp.1,3,5 viewed. 20x26ft log cabin incl porch (text dims override 10.2x5.7m Overture polygon, flagged), saddle-notched log courses, gable metal roof extended over east porch on 3 posts + tie beam, 7 purlins, centered shuttered windows S/W/N, metal-clad entry, stovepipe, rock pads. Eave 2.6m ridge 4.3m photo proportion. No generator, no photo textures.",
      texture="clapboard")
