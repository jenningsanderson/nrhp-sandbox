#!/usr/bin/env python3
"""MANUAL bespoke: John Ryan's House (87001277), 15 N. Helen St, Lodge Grass, 1920.
Read S7 (short) + Photos pp.1,3 (captions 2,4, 1986, snow).
Evidence: rectangular one-story wood-frame bungalow, modified gable roof,
brackets under eaves; three steps on north side of front (west) facade,
facing Helen Street, up to covered porch with shed roof and brick pillar
support on NW corner, to doorway; west elevation brick chimney in centre
with two sets of multi-paned windows, one either side, bracketed window
boxes under them. Photo p.3: west gable front, wide overhang + exposed
brackets, tall brick chimney centred on gable, multi-pane window + flower
box left (south) of chimney, porch at left/north with brick pillar, long
south side elevation with regular windows, lower one-story wing extending
east (right). Photo p.1: distant, snow, evergreens obscure facade.
FOOTPRINT FLAG (MAJOR): Microsoft ML polygon is a 6.3x17.4 m hexagon long
N-S (73 m2, low confidence, provisional, NRHP point 15.1 m away) whereas
text+photo give a house long E-W with west gable front on Helen St.
Evidence form sculpted E-W centred on footprint centroid; polygon not
followed. Colour not stated; photos show light siding, modeled pale.
Heights by photo: eave 3.1 m, ridge 4.9 m (manifest area-default 5.0/8.13
rejected for one-story bungalow). Plan x=east, y=north, front west x=-7.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'eb8d5b95-2e1c-4b56-8bfd-c676777061d0','version':4,
  'outline':[[-107.3644817,45.3143669],[-107.3645074,45.3143663],[-107.3645129,45.3144907],[-107.3645611,45.3144897],[-107.3645543,45.3143333],[-107.3644803,45.3143349],[-107.3644817,45.3143669]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001277", "eb8d5b95-2e1c-4b56-8bfd-c676777061d0"
EAVE, RIDGE = 3.1, 4.9
def build():
    pts, b = footprint(GERS)
    B = Builder([[-8, -4], [8, -4], [8, 4], [-8, 4]]); g = B.g
    # main block x -7..3, y -3.2..3.2
    west = ([-7, 3.2], [-7, -3.2]); south = ([-7, -3.2], [3, -3.2])
    east = ([3, -3.2], [3, 3.2]);   north = ([3, 3.2], [-7, 3.2])
    for seg in (west, south, east, north):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.06)
    B.gable(-7, 3, -3.2, 3.2, EAVE, RIDGE, axis="x", over=0.55, gable_mat="wall")
    # lower east wing x 3..7.6, y -2.7..2.7
    w_s = ([3, -2.3], [7.6, -2.3]); w_e = ([7.6, -2.3], [7.6, 2.3]); w_n = ([7.6, 2.3], [3, 2.3])
    for seg in (w_s, w_e, w_n):
        B.wall(seg[0], seg[1], 2.65, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.06)
    B.gable(3, 7.6, -2.3, 2.3, 2.65, 3.85, axis="x", over=0.5, gable_mat="wall")
    # eave brackets south/north (photo p.3) + gable brackets west
    for x in (-6.2, -4.4, -2.6, -0.8, 1.0, 2.6):
        for y, sgn in ((-3.38, -1), (3.38, 1)):
            B.box("trim", x - 0.09, x + 0.09, min(y, y + sgn * 0.42),
                  max(y, y + sgn * 0.42), 2.62, 3.08)
    for y in (-2.4, -1.2, 1.2, 2.4):
        B.box("trim", -7.62, -7.05, y - 0.09, y + 0.09, 2.95, 3.42)
    # covered porch NW: deck x -8.7..-7, y 0.9..3.2, shed roof, brick pillar NW
    B.box("trim", -8.7, -7.0, 0.9, 3.25, 0, 0.45)
    B.roof_quad("roof", ([-8.85, 0.75], 2.72), ([-8.85, 3.4], 2.72),
                ([-6.9, 3.4], 3.28), ([-6.9, 0.75], 3.28))
    B.box("roof", -8.72, -8.28, 2.82, 3.26, 0.45, 2.72)   # brick pillar (dark tone)
    B.column(-8.5, 1.05, 0.45, 2.72, r=0.08, mat="trim", square=True)
    # three steps on north side of porch
    for i in range(3):
        B.box("trim", -8.55 + i * 0.0, -7.35, 3.25 + i * 0.34, 3.59 + i * 0.34,
              0, 0.45 - i * 0.15)
    # west front: door under porch (north), multi-pane windows either side of chimney
    def tw(y): return (3.2 - y) / 6.4
    B.door(west[0], west[1], tw(2.35), w=0.98, h0=0.45, h1=2.5, transom=False)
    for y in (-1.95, 1.05):
        B.rect(west[0], west[1], tw(y), 1.45, 1.05, 2.45, mullions=2)
        B.box("trim", -7.42, -7.02, y - 0.82, y + 0.82, 0.78, 1.0)  # window box
    B.rect(west[0], west[1], tw(0), 0.55, 3.75, 4.35, mullions=0)   # gable vent
    # central brick chimney on west elevation, protruding, tall (photo p.3)
    B.box("roof", -7.62, -6.95, -0.42, 0.42, 0, 5.4)
    B.box("trim", -7.72, -6.85, -0.52, 0.52, 5.28, 5.45)
    # south side windows (photo p.3 regular rhythm) + east wing
    def ts(x): return (x + 7) / 10.0
    for x in (-4.8, -1.6, 1.4):
        B.rect(south[0], south[1], ts(x), 1.05, 1.0, 2.5, mullions=1)
    B.rect(w_s[0], w_s[1], 0.5, 1.0, 1.0, 2.35, mullions=1)
    B.rect(w_e[0], w_e[1], 0.5, 0.95, 1.0, 2.35, mullions=1)
    # north side windows + rear door
    def tn(x): return (3 - x) / 10.0
    for x in (-3.8, 0.2):
        B.rect(north[0], north[1], tn(x), 1.05, 1.0, 2.5, mullions=1)
    B.door(north[0], north[1], tn(2.2), w=0.95, h0=0.38, h1=2.42, transom=False)
    B.rect(w_n[0], w_n[1], 0.45, 1.0, 1.0, 2.35, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Ryan's, John, House", GERS, B,
        [0.86, 0.83, 0.76, 1], [0.36, 0.32, 0.29, 1], [0.18, 0.22, 0.26, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3 viewed. One-story bungalow, modified gable wide overhang with eave brackets, west gable front on Helen St, central brick chimney flanked by multi-pane windows with window boxes, NW shed-roof porch on brick pillar, lower east wing. Eave 3.1/ridge 4.9 by photo. MAJOR footprint mismatch: ML polygon long N-S vs evidence long E-W; evidence form centered, polygon not followed. No generator, no photo textures.",
        texture="clapboard")
