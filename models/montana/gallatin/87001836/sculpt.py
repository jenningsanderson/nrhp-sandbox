#!/usr/bin/env python3
"""MANUAL bespoke: Bozeman Sheet Metal Works (87001836), 1936, Fred Willson.
Read nomination + Photo p.1 (caption p.2: 26 S. Grand, looking E, Apr
1987 -- camera west, facade is the WEST face; north at left).
Evidence: small one-story brick commercial, rectangular plan, flat roof;
Streamline Moderne facade of vertical/horizontally grooved sheet metal
in BLACK with RAW ALUMINUM RIBBING at apron, awning and parapet levels;
curved marquee + corner display window, horizontally striped parapet,
central display window and flanking BLACK GLAZED TILE piers (white mortar)
which LEAN OUTWARD toward sidewalk; large fixed windows at projecting
angle, curved and clipped corner windows, raw aluminum frames; entrance
curved raw aluminum ribbed panels, 2-light aluminum door; brick coursing
with terra cotta coping on rear.
Footprint (OSM via Overture): 20.5 (E-W) x 12.0 m; west short face is the
12 m storefront, depth runs east. Height 4.8 m Overture (USGS lidar),
kept. Sign in photo is a later tenant sign -- modeled as blank sign panel.
Plan: x east (front x=-10.3), y north (left in photo).
Materials: wall=brick (sides/rear), accent=black sheet metal/glazing,
trim=raw aluminum/cream ribs+frames, roof=dark flat.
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
 {'gersId':'b9bcce27-7af6-4160-9eae-e8d9504a6e68','version':1,
  'outline':[[-111.0397347,45.6785421],[-111.0397334,45.6786499],[-111.0399969,45.6786514],[-111.0399981,45.6785436],[-111.0397347,45.6785421]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001836", "b9bcce27-7af6-4160-9eae-e8d9504a6e68"
X0, X1, Y0, Y1, H = -10.3, 10.3, -6.0, 6.0, 4.8

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0, 0)
    west = ([X0, Y1], [X0, Y0]); east = ([X1, Y0], [X1, Y1])
    north = ([X1, Y1], [X0, Y1]); south = ([X0, Y0], [X1, Y0])
    for seg in (west, east, north, south):
        B.wall(seg[0], seg[1], H, "wall", 0, 0)
    # flat roof slab + terra cotta coping on sides/rear
    g.quad("roof", P([X0, Y0], H - 0.12), P([X1, Y0], H - 0.12),
           P([X1, Y1], H - 0.12), P([X0, Y1], H - 0.12), u=8, v=5,
           normal=[0, 1, 0])
    for seg in (east, north, south):
        B.strip(seg[0], seg[1], H - 0.28, H, "trim", 0.1)
    # --- west facade composition (photo p.1, north->south = left->right)
    # black sheet-metal field over brick front, full width/height
    B.strip(west[0], west[1], 0, H, "accent", 0.06)
    def wt(y): return (Y1 - y) / (Y1 - Y0)
    # horizontally striped parapet: aluminum ribs over black, y -5.7..5.2
    for i in range(6):
        h = 3.62 + i * 0.21
        B.rect(west[0], west[1], wt(-0.25), 10.9, h, h + 0.075, mat="trim",
               trim=False, mullions=0)
    # curved marquee / flat awning canopy projecting west, ribbed edge
    g.box("accent", [X0 - 0.62, 3.32, 0], [1.35, 0.3, 12.5])
    g.box("trim", [X0 - 1.28, 3.32, 0], [0.09, 0.34, 12.5])
    for h in (3.24, 3.40):
        g.box("trim", [X0 - 1.3, h, 0], [0.05, 0.05, 12.5])
    # rounded north end of marquee + curved corner pier (photo far left)
    g.cylinder("accent", [X0 - 0.62, 3.17, -6.05], 0.68, 0.3, segments=14)
    g.cylinder("accent", [X0 + 0.15, 0, -5.75], 0.85, H, segments=14)
    for i in range(5):   # ribs wrapping curved north pier
        g.cylinder("trim", [X0 + 0.15, 3.62 + i * 0.21, -5.75], 0.88, 0.07,
                   segments=14)
    # blank tenant sign panel centred on parapet (lettering not reproduced)
    B.rect(west[0], west[1], wt(-0.3), 3.1, 3.78, 4.42, mat="trim",
           trim=False, mullions=0)
    for dy in (-0.9, -0.3, 0.3):  # abstract sign lettering bars
        B.rect(west[0], west[1], wt(-0.3 + dy), 0.42, 3.98, 4.22, mat="accent",
               trim=False, mullions=0)
    # leaning black-tile piers: slanted prisms, top projecting west.
    # Custom quads: front face leans, side cheeks close the prism.
    def leaning_pier(yc, w=0.72):
        y0, y1 = yc - w / 2, yc + w / 2
        xb, xt = X0 - 0.28, X0 - 0.78          # bottom / top front x
        g.quad("accent", P([xb, y1], 0), P([xb, y0], 0),
               P([xt, y0], 3.18), P([xt, y1], 3.18), u=1, v=3)
        for y in (y0, y1):
            g.quad("accent", P([X0, y], 0), P([xb, y], 0),
                   P([xt, y], 3.18), P([X0, y], 3.18), u=1, v=3)
        for i in range(6):  # white-mortar tile courses on pier front
            h = 0.45 + i * 0.5
            x = xb + (xt - xb) * h / 3.18 - 0.02
            g.quad("trim", P([x, y1], h), P([x, y0], h),
                   P([x, y0], h + 0.045), P([x, y1], h + 0.045), u=1, v=1)
    leaning_pier(4.95)      # north of door
    leaning_pier(1.15)      # central pier between curved window + display
    leaning_pier(-5.35)     # south clipped-corner pier
    # entrance: 2-light aluminum door, ribbed curved surround panels
    B.door(west[0], west[1], wt(3.85), w=1.05, h0=0.06, h1=2.55,
           double=False, transom=True)
    B.rect(west[0], west[1], wt(3.85), 0.82, 0.25, 2.35, mat="trim",
           trim=False, mullions=0)  # light aluminum 2-light door
    for y in (4.55, 3.15):
        B.rect(west[0], west[1], wt(y), 0.34, 0.06, 3.05, mat="trim",
               trim=False, mullions=0)
    # curved corner display window between door and central pier:
    # half-cylinder glazing embedded in facade
    g.cylinder("roof", [X0 + 0.55, 0.55, -2.15], 0.95, 2.45, segments=16)
    g.cylinder("trim", [X0 + 0.55, 2.95, -2.15], 0.98, 0.09, segments=16)
    g.cylinder("accent", [X0 + 0.55, 0, -2.15], 0.98, 0.55, segments=16)
    # large display glazing south of central pier: 3 panes, aluminum frames,
    # apron panel below with ribbing
    B.rect(west[0], west[1], wt(-2.15), 5.6, 0.62, 3.05, mat="roof",
           trim=False, mullions=0)  # reflective display glazing
    for y in (-4.95, -3.1, -1.25, 0.6):
        B.rect(west[0], west[1], wt(y), 0.13, 0.62, 3.05, mat="accent",
               trim=False, mullions=0)
    B.strip(west[0], west[1], 0, 0.55, "accent", 0.14)
    B.rect(west[0], west[1], wt(-2.15), 5.6, 0.24, 0.32, mat="trim",
           trim=False, mullions=0)
    # clipped SW corner window: diagonal glass panel
    g.quad("roof", P([X0 - 0.1, -4.95], 0.62), P([X0 + 0.85, Y0 - 0.05], 0.62),
           P([X0 + 0.85, Y0 - 0.05], 3.05), P([X0 - 0.1, -4.95], 3.05),
           u=1, v=2)
    # --- sides/rear: brick, sparse small windows (unseen, inferred),
    # rear door; south side gets 2 windows, north 2, rear 3 + door
    for seg, ts in ((south, (0.3, 0.65)), (north, (0.35, 0.7))):
        for t in ts:
            B.rect(seg[0], seg[1], t, 1.15, 1.9, 3.4, mullions=0)
    for t in (0.22, 0.5, 0.78):
        B.rect(east[0], east[1], t, 1.15, 1.9, 3.4, mullions=0)
    B.door(east[0], east[1], 0.9, w=1.0, h0=0.05, h1=2.4, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Bozeman Sheet Metal Works", GERS, B,
        [0.50, 0.30, 0.22, 1], [0.25, 0.25, 0.26, 1], [0.07, 0.07, 0.08, 1],
        H, H,
        "Manual bespoke from nomination + Photo p.1 viewed (looking E; west "
        "facade). Black grooved sheet metal with raw-aluminum ribbing, "
        "striped parapet, curved marquee, leaning black glazed-tile piers, "
        "curved display window, clipped corner, brick sides/rear with "
        "terra cotta coping; height 4.8m Overture lidar kept. No "
        "generator, no photo textures.",
        texture="brick")
