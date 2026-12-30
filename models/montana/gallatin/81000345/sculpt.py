#!/usr/bin/env python3
"""MANUAL bespoke: Springhill School (81000345), 1898, near Belgrade.
Read nomination text (two doors for male/female coatrooms separated by two
small windows on north wall; three spaced windows east and west walls;
frame/clapboard; teacherage+privies SE, not modeled) and Photos p.1
(caption p.2: taken from northwest, Feb 1980): white clapboard gable-front
school, steep roof, blank-able sign board over the two small north windows,
two plain doors near the corners with small stoops, three tall narrow
windows on west wall, stone foundation, thin metal chimney pipe near rear
ridge. Principal facade = north gable front (Springhill Road frontage).
FOOTPRINT FLAG (MAJOR): Overture ML polygon is 9.15 x 20.76 m; photo
proportions (side wall ~1.35x front width, 3 windows spanning most of the
side) show depth ~12.4 m, not 20.8 m. Sculpted evidence form 9.0 x 12.35 m
anchored on the footprint north edge; southern ~8 m of polygon left empty.
Heights: eave 3.55 m, peak 6.8 m by photo proportion (manifest total 6.81
kept; ML height 4.33 treated as neither eave nor peak). Rear elevation
unseen: one centered window inferred, flagged in REVIEW.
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
 {'gersId':'fa5fe3da-1bfd-47d1-8868-c98c0a3721c6','version':4,
  'outline':[[-111.035163,45.8390179],[-111.0351685,45.8392057],[-111.0352865,45.839204],[-111.035281,45.8390162],[-111.035163,45.8390179]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "81000345", "fa5fe3da-1bfd-47d1-8868-c98c0a3721c6"
EAVE, PEAK = 3.55, 6.8
X0, X1, Y0, Y1 = -4.5, 4.5, -2.0, 10.35   # north edge = footprint north edge

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    north = ([X0, Y1], [X1, Y1]); south = ([X1, Y0], [X0, Y0])
    east = ([X1, Y1], [X1, Y0]); west = ([X0, Y0], [X0, Y1])
    for seg in (north, south, east, west):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)        # stone foundation
        B.strip(seg[0], seg[1], EAVE - 0.18, EAVE, "trim", 0.06)  # eave trim
    B.gable(X0, X1, Y0, Y1, EAVE, PEAK, axis="y", over=0.35, gable_mat="wall")
    def tx(x): return (x - X0) / (X1 - X0)
    # north front: two plain doors near corners, two small windows between
    for x in (-3.2, 3.2):
        B.poly(north[0], north[1], tx(x), 1.08, [(-.5, 0.12), (.5, 0.12), (.5, 2.38), (-.5, 2.38)], "accent", 0.055)
        B.rect(north[0], north[1], tx(x), 0.95, 0.18, 2.3, mat="trim", trim=False, mullions=0)
        B.rect(north[0], north[1], tx(x), 0.5, 1.55, 2.05, mat="accent", trim=False, mullions=0)
        B.steps(north[0], north[1], tx(x), w=1.3, top=0.22, n=2)
    for x in (-1.05, 1.05):
        B.rect(north[0], north[1], tx(x), 0.8, 1.35, 2.35, mullions=1)
    # sign board (no lettering) above windows
    B.poly(north[0], north[1], 0.5, 2.7, [(-.5, 2.82), (.5, 2.82), (.5, 3.18), (-.5, 3.18)], "accent", 0.06)
    B.poly(north[0], north[1], 0.5, 2.55, [(-.5, 2.87), (.5, 2.87), (.5, 3.13), (-.5, 3.13)], "trim", 0.085)
    B.disc(north[0], north[1], 0.5, 0.28, 4.6, "accent", 0.08, ring=True)  # gable vent/light
    # east & west walls: three tall narrow windows each (text + photo west)
    for seg, flip in ((west, False), (east, True)):
        for y in (0.8, 4.2, 7.6):
            t = (y - Y0) / (Y1 - Y0)
            if flip: t = 1 - t
            B.rect(seg[0], seg[1], t, 0.68, 1.05, 2.95, mullions=0)
    # rear (south, unseen): one centered window, inferred
    B.rect(south[0], south[1], 0.5, 0.9, 1.2, 2.6, mullions=1)
    B.disc(south[0], south[1], 0.5, 0.28, 4.6, "accent", 0.08, ring=True)
    # thin metal chimney pipe near rear ridge (photo)
    g.cylinder("accent", [0, 5.6, -0.6], 0.09, 2.0, segments=8)
    g.box("accent", [0, 7.65, -0.6], [0.3, 0.12, 0.3])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Springhill School", GERS, B,
      [0.92, 0.90, 0.84, 1], [0.55, 0.52, 0.48, 1], [0.16, 0.20, 0.24, 1], EAVE, PEAK,
      "Manual bespoke from nomination text + Photos p.1 viewed (NW view). White clapboard one-room school, north gable front with two coatroom doors flanking two small windows, blank sign board, three tall windows each side wall, stone foundation, chimney pipe. Eave 3.55m peak 6.8m by photo proportion. FOOTPRINT MISMATCH (major): ML polygon 9.15x20.76m is far deeper than photo evidence (~12.4m); model anchored on north edge, southern polygon left empty. Teacherage/privies not modeled. No generator, no photo textures.",
      texture="clapboard")
