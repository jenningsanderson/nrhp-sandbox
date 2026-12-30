#!/usr/bin/env python3
"""MANUAL bespoke: Bridger Arms Apartments (87001799), Bozeman, 1926.
Read S7/physical description + Photo p.1 (caption p.2: looking SW, so
camera NE; long facade = east, short end foreground = north).
Evidence: two-story ten-unit Colonial Revival, rectangular plan (text),
six-light entrance doors, 6/6 and 8/8 double-hung windows, five pairs
of 9-light wooden entrance doors with arched 6-light transoms across
the symmetrical front facade, cast-iron porch lanterns flanking each
pair, brick on concrete foundation, flat roof, patterned brick around
second-story doors, molded frieze with dentils, parapet with colored
decorative arched brick piers over each entrance, concrete coping.
Photo p.1: flat east front, elevated paired doors w/ stoops+steps,
paired windows between entrances, light frieze/cornice band, paired
arched parapet piers, north end 2 windows/floor.
Footprint: detailed OSM comb polygon 45.6m N-S; east edge straight
(front), five west rear wings w/ light courts. Text 'rectangular plan'
is a simplification - model follows footprint (flagged minor).
Entrances aligned to the five wing centres. Height: USGS lidar 7.9m
parapet kept; arched piers to 8.55m by photo proportion.
Plan coords = footprint coords (x east, y north).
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
 {'gersId':'ff843e28-0f3d-4783-92c4-500d624390d8','version':1,
  'outline':[[-111.042642,45.677829],[-111.0425107,45.6778288],[-111.0425096,45.678241],[-111.042633,45.6782412],[-111.042633,45.6782113],[-111.0426989,45.6782114],[-111.042699,45.678177],[-111.0426361,45.678177],[-111.0426362,45.6781403],[-111.042698,45.6781404],[-111.0426981,45.6780962],[-111.0426379,45.6780961],[-111.042638,45.678061],[-111.0427038,45.6780611],[-111.0427039,45.6780209],[-111.0426383,45.6780208],[-111.0426385,45.6779789],[-111.0427016,45.677979],[-111.0427017,45.6779353],[-111.0426415,45.6779352],[-111.0426416,45.6779061],[-111.0427046,45.6779062],[-111.0427048,45.6778591],[-111.0426419,45.677859],[-111.042642,45.677829]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001799", "ff843e28-0f3d-4783-92c4-500d624390d8"
PARAPET = 7.9
ENTRANCES = [17.9, 9.5, 0.97, -8.3, -16.5]   # y centres, wing-aligned
def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    n = len(pts)
    for i in range(n):
        a, bb = pts[i], pts[(i + 1) % n]
        if math.hypot(bb[0] - a[0], bb[1] - a[1]) < 0.05: continue
        B.wall(a, bb, 0.55, "trim", 0, 0.05)                    # concrete foundation
        B.wall(a, bb, PARAPET, "wall", 0.55, 0)                 # brick
        B.strip(a, bb, 6.95, 7.32, "trim", 0.13)                # frieze/cornice band
        B.strip(a, bb, PARAPET - 0.16, PARAPET, "trim", 0.10)   # concrete coping
    # flat roof: fan over footprint at 7.55 (behind parapet)
    cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n
    for i in range(n):
        a, bb = pts[i], pts[(i + 1) % n]
        g.triangle("roof", P([cx, cy], 7.55), P(a, 7.55), P(bb, 7.55))
    # east front face
    E0, E1 = [6.43, -22.49], [6.52, 23.08]
    def ate(y): return (y - E0[1]) / (E1[1] - E0[1])
    # dentils under frieze, east front
    for i in range(72):
        B.rect(E0, E1, (i + 0.5) / 72, 0.30, 6.72, 6.95, mat="trim", trim=False, mullions=0)
    for y in ENTRANCES:
        # paired doors, elevated, arched transom over pair, lanterns, steps
        for dy in (-0.58, 0.58):
            B.door(E0, E1, ate(y + dy), w=0.98, h0=0.95, h1=3.05, transom=False)
        B.arch(E0, E1, ate(y), 2.15, 3.12, 3.95, mat="accent")
        for dy in (-1.55, 1.55):  # cast-iron lanterns
            B.rect(E0, E1, ate(y + dy), 0.24, 2.55, 3.05, mat="accent", trim=False, mullions=0)
        B.steps(E0, E1, ate(y), w=2.5, top=0.95, n=4)
        # patterned brick panel around upper doors + paired upper windows
        B.poly(E0, E1, ate(y), 2.5, [(-.5, 4.35), (.5, 4.35), (.5, 6.65), (-.5, 6.65)], "wall", 0.045)
        for dy in (-0.58, 0.58):
            B.rect(E0, E1, ate(y + dy), 0.9, 4.6, 6.45, mullions=0)
        # paired arched parapet piers over entrance
        for dy in (-0.62, 0.62):
            seg = ([6.52, y + dy - 0.42], [6.52, y + dy + 0.42])
            B.wall(seg[0], seg[1], 8.45, "wall", PARAPET - 0.1, 0.06)
            B.arch(seg[0], seg[1], 0.5, 0.62, 7.95, 8.72, mat="trim")
    # paired windows between entrances + near ends, both floors
    mids = [21.2, 13.7, 5.2, -3.7, -12.4, -20.3]
    for y in mids:
        for dy in (-0.62, 0.62):
            B.rect(E0, E1, ate(y + dy), 0.88, 4.6, 6.45, mullions=0)
            B.rect(E0, E1, ate(y + dy), 0.88, 1.55, 3.4, mullions=0)
    # north + south ends: 2 windows/floor (photo north end)
    for seg in (([6.52, 23.08], [-3.08, 23.10]), ([-3.78, -22.47], [6.43, -22.49])):
        for t in (0.30, 0.68):
            B.rect(seg[0], seg[1], t, 0.9, 4.6, 6.45, mullions=0)
            B.rect(seg[0], seg[1], t, 0.9, 1.55, 3.4, mullions=0)
    # west rear: wing-end windows + court windows
    wing_ends = [(-8.20, 19.8, -8.21, 16.0), (-8.13, 11.96, -8.14, 7.07),
                 (-8.59, 3.19, -8.59, -1.25), (-8.41, -5.89, -8.42, -10.72),
                 (-8.65, -13.93, -8.66, -19.14)]
    for x0, y0, x1, y1 in wing_ends:
        seg = ([x0, y0], [x1, y1])
        for t in (0.32, 0.68):
            B.rect(seg[0], seg[1], t, 0.88, 4.6, 6.45, mullions=0)
            B.rect(seg[0], seg[1], t, 0.88, 1.55, 3.4, mullions=0)
    # recessed court faces (west main wall segments between wings)
    courts = [(-3.32, 16.0, -3.33, 11.94), (-3.46, 7.06, -3.47, 3.18),
              (-3.49, -1.26, -3.51, -5.9), (-3.74, -10.73, -3.75, -13.94)]
    for x0, y0, x1, y1 in courts:
        seg = ([x0, y0], [x1, y1])
        B.rect(seg[0], seg[1], 0.5, 0.88, 4.6, 6.45, mullions=0)
        B.door(seg[0], seg[1], 0.5, w=0.95, h0=0.55, h1=2.75, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Bridger Arms Apartments", GERS, B,
      [0.58, 0.39, 0.31, 1], [0.33, 0.32, 0.31, 1], [0.18, 0.21, 0.25, 1], PARAPET, 8.72,
      "Manual bespoke from description+Photo p.1 (looking SW) viewed. Brick 2-story, flat roof behind parapet (lidar 7.9m), east front: 5 paired doors w/ arched transoms, lanterns, stoops, dentilled frieze, paired arched parapet piers to 8.72m; west comb rear wings per footprint (text 'rectangular plan' simplified). No generator, no photo textures.",
      texture="brick")
