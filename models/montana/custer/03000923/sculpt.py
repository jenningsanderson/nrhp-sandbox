#!/usr/bin/env python3
"""MANUAL bespoke: Snell, Walrond and Elizabeth, House (03000923), Miles City.
Read S7 + Photos pp.1,3,5,7,9,11 (captions even; west/north/south/east).
Evidence: 2-story bearing-wall brick (soft red painted yellow 1930s), T-plan,
front (west) half 2 full stories side-gabled, rear 1.5-story front-gable wing
extending over 1910s SE frame addition (narrow clapboard) and NE enclosed
porches; green metal roof (2001), wide eaves; west 1-story open porch/veranda
unfluted Doric columns wrapping north to screened porch, shallow hipped NW
corner, railing on porch roof + 2nd-story central door = open balcony;
symmetrical facade, single tall 1/1 windows segmental arches in N/S bays each
level, central slightly protruding bay cross-gabled dormer with stepped-
triangle inset brick, louvered shutters remaining on facade; north 3 bays
(gable end / enclosed screened porch beadboard+inverted pickets / 1-story
mud-room porch); south frame addition bay window (footprint bump) + pair
above; east rear wing + clapboard addition, shingle gable end.
FOOTPRINT: Overture 15.0x13.5m polygon incl. west porch and south bay-window
bump - fits house+porch; massing split inside it is interpretation.
Heights: main eave 6.1 / ridge 8.4 (2 full stories, photo proportion);
Overture ML height 4.21m rejected as too low, flagged. Rear eave 4.4/6.9."""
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
 {'gersId':'c8dd9bcb-eedd-44d8-a5a1-7311a16fbec8','version':2,
  'outline':[[-105.8379279,46.4043094],[-105.8378674,46.4043096],[-105.8378681,46.4043992],[-105.8379146,46.4043991],[-105.8379148,46.4044263],[-105.8380629,46.4044258],[-105.8380621,46.4043083],[-105.8379619,46.4043087],[-105.8379568,46.4043041],[-105.837933,46.4043041],[-105.8379279,46.4043094]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "03000923", "c8dd9bcb-eedd-44d8-a5a1-7311a16fbec8"
EAVE, RIDGE = 6.1, 8.4

def seg(B, a, b, h, mat="wall", h0=0.0, off=0.0): B.wall(a, b, h, mat, h0, off)
def rect_block(B, x0, x1, y0, y1, h, mat="wall"):
    seg(B, [x0, y0], [x0, y1], h, mat); seg(B, [x0, y1], [x1, y1], h, mat)
    seg(B, [x1, y1], [x1, y0], h, mat); seg(B, [x1, y0], [x0, y0], h, mat)

def build():
    pts, b = footprint(GERS); B = Builder(pts)
    # main brick block (west/front half), side-gabled ridge N-S
    rect_block(B, -4.7, 0.6, -6.2, 6.8, EAVE)
    B.strip([-4.7, -6.2], [-4.7, 6.8], 0, 0.5, "trim", 0.06)  # sandstone found.
    B.gable(-4.7, 0.6, -6.2, 6.8, EAVE, RIDGE, axis="y", over=0.45)
    # central protruding bay + cross-gabled dormer (west)
    rect_block(B, -5.05, -4.6, -1.15, 1.15, EAVE)
    B.gable(-5.3, -1.2, -1.15, 1.15, EAVE-0.15, 7.9, axis="x", over=0.25, gable_mat="trim")
    # stepped-triangle inset brick in dormer gable
    for i, w in enumerate((1.1, 0.75, 0.4)):
        B.rect([-5.05, -1.15], [-5.05, 1.15], 0.5, w, 6.55+i*0.32, 6.8+i*0.32,
               mat="trim", trim=False, mullions=0)
    B.poly([-5.05, -1.15], [-5.05, 1.15], 0.5, 0.55, [(-0.5, 6.9), (0.5, 6.9), (0, 7.65)], "accent", off=0.12)
    # rear wing + SE frame addition (clapboard = trim overlay S/E), front-gable
    rect_block(B, 0.6, 7.8, -6.1, 3.8, 4.4)
    seg(B, [0.6, -6.1], [7.8, -6.1], 4.4, "trim", 0, 0.05)
    seg(B, [7.8, 3.8], [7.8, -6.1], 4.4, "trim", 0, 0.05)
    B.gable(0.6, 7.8, -6.1, 3.8, 4.4, 6.9, axis="x", over=0.4, gable_mat="trim")
    # NE enclosed porches (screened + mud room), beadboard, 1 story
    rect_block(B, 0.6, 4.2, 3.8, 6.8, 3.0, mat="trim")
    B.hip(0.6, 4.2, 3.8, 6.8, 3.0, 3.9, inset=1.1, over=0.3)
    for t in (0.2, 0.5, 0.8):  # north windows of enclosed porch
        B.rect([0.6, 6.8], [4.2, 6.8], t, 0.85, 1.0, 2.4, mullions=1)
    for i in range(10):  # inverted pickets under north porch roofline
        B.rect([0.6, 6.8], [4.2, 6.8], (i+0.5)/10, 0.09, 2.55, 2.95,
               mat="trim", trim=False, mullions=0)
    B.rect([4.2, 6.8], [4.2, 3.8], 0.35, 0.85, 1.0, 2.4, mullions=1)
    B.door([4.2, 6.8], [4.2, 3.8], 0.78, w=0.9, h0=0.05, h1=2.2, transom=False)
    # west veranda: deck, Doric columns, shallow hip roof, balcony railing
    B.box("trim", -7.15, -4.6, -6.25, 6.85, 0, 0.35)
    for y in (-6.0, -3.6, -1.2, 1.2, 3.6, 6.0):
        B.column(-6.85, y, 0.35, 3.15, r=0.14)
    B.column(-5.6, 6.55, 0.35, 3.15, r=0.14)  # NW wrap corner
    B.hip(-7.2, -4.55, -6.3, 6.9, 3.15, 3.55, inset=1.15, over=0.15, mat="accent")
    # balcony railing along porch roof west edge + returns
    B.box("trim", -7.05, -6.95, -6.1, 6.7, 4.15, 4.25)
    for i in range(25):
        y = -6.0 + i*0.53
        B.box("trim", -7.03, -6.97, y, y+0.05, 3.55, 4.2)
    # facade (west wall x=-4.7): symmetrical N/S bay windows + shutters
    west = ([-4.7, -6.2], [-4.7, 6.8])
    for y in (-3.7, 3.7):
        t = (y+6.2)/13.0
        for h0, h1 in ((0.9, 2.75), (3.95, 5.8)):
            B.arch(west[0], west[1], t, 0.95, h0, h1)
            for s in (-1, 1):  # louvered shutters
                B.rect(west[0], west[1], t+s*0.055, 0.42, h0, h1-0.15,
                       mat="trim", trim=False, mullions=0)
    # central doors both levels (in protruding bay face x=-5.05)
    bay = ([-5.05, -1.15], [-5.05, 1.15])
    B.door(bay[0], bay[1], 0.5, w=1.05, h0=0.35, h1=2.6, transom=True)
    B.arch(bay[0], bay[1], 0.5, 1.0, 3.85, 5.95)  # balcony door, segmental arch
    B.steps([-7.15, -1.0], [-7.15, 1.0], 0.5, w=1.8, top=0.35, n=2)
    # north + south gable ends of main block
    for y, sgn in ((6.8, 1), (-6.2, -1)):
        a, bb = ([-4.7, y], [0.6, y]) if sgn > 0 else ([0.6, y], [-4.7, y])
        for h0, h1 in ((0.9, 2.75), (3.95, 5.8)):
            B.arch(a, bb, 0.42, 0.95, h0, h1)
        B.disc(a, bb, 0.42, 0.5, 7.2, "accent", ring=True)
    # south addition: bay window in footprint bump + pair above + east window
    rect_block(B, 0.95, 2.85, -6.7, -6.05, 2.9, mat="trim")
    B.box("roof", 0.85, 2.95, -6.8, -6.0, 2.9, 3.05)
    for t in (0.2, 0.5, 0.8):
        B.rect([0.95, -6.7], [2.85, -6.7], t, 0.5, 0.8, 2.5, mullions=0)
    for x in (1.5, 2.3):
        B.rect([0.6, -6.1], [7.8, -6.1], (x-0.6)/7.2, 0.7, 3.3, 4.25, mullions=0)
    B.rect([0.6, -6.1], [7.8, -6.1], 0.82, 0.8, 0.9, 2.5, mullions=0)
    B.rect([0.6, -6.1], [7.8, -6.1], 0.82, 0.8, 3.3, 4.25, mullions=0)
    # east elevation: addition windows both levels, rear wing windows
    east = ([7.8, 3.8], [7.8, -6.1])
    B.rect(east[0], east[1], 0.72, 0.85, 0.9, 2.5, mullions=0)
    B.rect(east[0], east[1], 0.72, 0.95, 3.35, 4.25, mullions=1)
    B.arch(east[0], east[1], 0.3, 0.85, 0.9, 2.6)
    B.arch(east[0], east[1], 0.3, 0.85, 3.2, 4.5)
    B.chimney(-0.2, -4.5, 6.5, 9.0, w=0.65)
    B.chimney(5.5, 1.5, 5.5, 7.6, w=0.6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Snell, Walrond and Elizabeth, House", GERS, B,
        [0.78, 0.66, 0.38, 1], [0.22, 0.42, 0.34, 1], [0.16, 0.20, 0.18, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7 + Photos pp.1,3,5,7,9,11 viewed. Yellow-painted brick 2-story side-gabled front block, central cross-gabled dormer bay, Doric-column west veranda with balcony railing and 2nd-story door, segmental-arch windows with shutters, rear front-gable wing over clapboard SE addition (south bay window) and NE enclosed porches, green metal roof. Main eave 6.1/ridge 8.4 by photo proportion (Overture ML 4.21m rejected, flagged); footprint incl. porch used as-is. No generator, no photo textures.",
        texture="brick")
