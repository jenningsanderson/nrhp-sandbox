#!/usr/bin/env python3
"""MANUAL bespoke: Conway House (88001291), Hamilton, ca.1930 late Craftsman log house.
Read S7 + Photo p.1 (caption p.2: looking southwest, Apr 1988; tree obscures centre).
Evidence: 1.5-story log building, 8/8 double-hung windows, flush wood front door with small
glass lite + decorative metal strap hinges, three-riser concrete stoop with iron railing,
small raked/gable motif above door, gable roof over rectangular plan parallel to 4th Street,
wood shingles in gable end above logs, peeled round logs with chinking, ~1ft overhang,
shed dormer with three double-hung windows toward 4th Street, rectangular brick chimney
near centre of gable, concrete foundation, small gable front porch roof on 2.5in pipe
columns, shed-roof one-story bay on south end projecting ~4ft x 12ft wide, lap-joint corners.
Photo: long log facade with small gable porch at left end, shed dormer above centre-left,
gable end at right with single window, horizontal log courses, concrete stoop.
Footprint 16.1x10.3m L-shaped (NW notch): east main block + lower west wing whose north
wall is recessed - modeled as two log volumes under aligned EW ridge, principal facade
SOUTH with east gable end: iteration-1 north-front render was mirror-reversed vs photo
composition (porch left, dormer centre, gable end right), so front flipped south to match
photo+footprint; caption 'looking southwest' then conflicts (view would be NW) - flagged
as caption/orientation ambiguity. Text 'parallel to 4th St' orientation also flagged. Shed bay modeled
on south elevation at east gable end, within footprint south edge. Heights: eave 3.4,
ridge 6.0, chimney 6.7 by 1.5-story proportion; Overture ML 4.93 / manifest total 8.62
not used as ridge (flagged)."""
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
 {'gersId':'627fb33c-fe35-4e9b-9a2c-fcb369228aa3','version':2,
  'outline':[[-114.1597071,46.2388098],[-114.1597012,46.2387463],[-114.159497,46.2387553],[-114.1595047,46.2388394],[-114.1596351,46.2388337],[-114.1596332,46.238813],[-114.1597071,46.2388098]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001291", "627fb33c-fe35-4e9b-9a2c-fcb369228aa3"
EAVE, RIDGE = 3.4, 6.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # east main block + west wing (footprint L)
    volumes = [(-2.9, 7.4, -3.7, 5.0, EAVE, RIDGE), (-8.4, -2.9, -4.7, 2.4, 3.0, 5.35)]
    RY = 0.65  # shared ridge line y
    for (x0, x1, y0, y1, eave, ridge) in volumes:
        segs = [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]), ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]
        for seg in segs:
            B.wall(seg[0], seg[1], eave, "wall")
            B.strip(seg[0], seg[1], 0, 0.42, "trim", 0.07)   # concrete foundation
        # roof slopes to shared ridge, ~0.3 overhang
        B.roof_quad("roof", ([x0-0.3, y0-0.3], eave), ([x1+0.3, y0-0.3], eave),
                    ([x1+0.3, RY], ridge), ([x0-0.3, RY], ridge))
        B.roof_quad("roof", ([x1+0.3, y1+0.3], eave), ([x0-0.3, y1+0.3], eave),
                    ([x0-0.3, RY], ridge), ([x1+0.3, RY], ridge))
    # gable ends: wood shingles above logs (trim = lighter shingle tone)
    g.triangle("trim", P([7.4, -3.7], EAVE), P([7.4, 5.0], EAVE), P([7.4, RY], RIDGE))
    g.triangle("trim", P([-8.4, 2.4], 3.0), P([-8.4, -4.7], 3.0), P([-8.4, RY], 5.35))
    # lap-joint corner log ends (small accent boxes at corners)
    for (x, y, eave) in [(7.4, 5.0, EAVE), (7.4, -3.7, EAVE), (-8.4, 2.4, 3.0), (-8.4, -4.7, 3.0)]:
        for i in range(6):
            h = 0.55 + i * (eave - 0.7) / 6
            B.box("accent", x-0.16, x+0.16, y-0.16, y+0.16, h, h+0.16)
    # shed dormer, south slope of main block, three double-hung windows
    B.box("wall", 0.4, 4.6, -3.65, -1.8, 3.3, 5.05)
    B.box("roof", 0.2, 4.8, -3.95, -1.6, 5.05, 5.28)
    df = ([4.6, -3.65], [0.4, -3.65])
    for t in (0.2, 0.5, 0.8):
        B.rect(df[0], df[1], t, 0.85, 3.65, 4.85, mullions=1)
    # small gable front porch on pipe columns, south face of west wing (photo left)
    B.door([-2.9, -4.7], [-8.4, -4.7], 0.58, w=1.0, h0=0.42, h1=2.55, transom=False)
    for x in (-6.9, -4.9):
        B.column(x, -6.05, 0.42, 2.85, r=0.055, mat="accent")   # 2.5in pipe columns
    B.gable(-7.2, -4.6, -6.3, -4.6, 2.85, 3.75, axis="y", mat="roof", over=0.18, gable_mat="trim")
    B.box("trim", -7.0, -4.8, -6.2, -4.7, 0, 0.42)               # concrete stoop
    B.steps([-4.8, -6.2], [-7.0, -6.2], 0.5, w=1.6, top=0.42, n=3)
    # iron railing beside stoop
    B.box("accent", -7.05, -6.97, -7.05, -6.2, 0.75, 0.83)
    # shed-roof one-story bay, south elevation at east end (4ft deep x 12ft wide)
    B.box("wall", 3.4, 7.1, -4.95, -3.7, 0, 2.55)
    B.box("trim", 3.4, 7.1, -4.95, -3.7, 0, 0.42)
    B.roof_quad("roof", ([3.25, -5.1], 2.55), ([7.25, -5.1], 2.55),
                ([7.25, -3.55], 3.15), ([3.25, -3.55], 3.15))
    bf = ([3.4, -4.95], [7.1, -4.95])
    for t in (0.25, 0.55, 0.82):
        B.rect(bf[0], bf[1], t, 0.9, 0.95, 2.25, mullions=1)
    # windows 8/8 double-hung
    nf = ([-2.9, 5.0], [7.4, 5.0])
    for t in (0.16, 0.5, 0.86):
        B.rect(nf[0], nf[1], t, 0.95, 1.05, 2.55, mullions=1)
    B.rect([-8.4, 2.4], [-2.9, 2.4], 0.5, 0.95, 1.05, 2.45, mullions=1)
    ef = ([7.4, -3.7], [7.4, 5.0])
    B.rect(ef[0], ef[1], 0.55, 0.95, 1.05, 2.55, mullions=1)   # gable-end window (photo)
    B.rect(ef[0], ef[1], 0.5, 0.65, 3.9, 4.8, mullions=1)      # attic gable window
    sf = ([7.4, -3.7], [-2.9, -3.7])
    for t in (0.78, 0.94):
        B.rect(sf[0], sf[1], t, 0.95, 1.05, 2.55, mullions=1)
    B.rect([-2.9, -4.7], [-8.4, -4.7], 0.14, 0.95, 1.0, 2.4, mullions=1)
    B.rect([-8.4, -4.7], [-8.4, 2.4], 0.5, 0.9, 1.0, 2.4, mullions=1)
    # rectangular brick chimney near centre of ridge
    B.chimney(1.6, RY, 4.6, 6.7, w=0.75, mat="roof")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Conway House", GERS, B,
        [0.46, 0.34, 0.23, 1], [0.34, 0.30, 0.28, 1], [0.16, 0.19, 0.23, 1], EAVE, 6.7,
        "Manual bespoke from S7+Photo p.1 viewed (looking SW). Peeled log walls (clapboard-line texture as log courses), concrete foundation, gable ridge EW eave 3.4m ridge 6.0m chimney 6.7m by 1.5-story proportion (Overture ML 4.93/manifest 8.62 not used, flagged), shed dormer 3 windows south (flipped in iteration 2 to match photo composition; caption conflict flagged), small gable porch on pipe columns, shed bay south-east, brick chimney, shingle gable ends. L-footprint modeled as main+west wing; street-orientation text ambiguity flagged. No generator, no photo textures.",
        texture="clapboard")
