#!/usr/bin/env python3
"""MANUAL bespoke: Upper Park Creek Patrol Cabin (86003702), 1928, Glacier NP.
Read nomination text (arch. description + 1993 addendum S7) and Photos
pp.1,3 (exterior),5,7 (interior). Evidence: 'log cabin measuring 15x18'
with a 9' porch overhang'; lap-notched logs, sapling chinking, square-cut
crowns; gable roof (corrugated metal in 1985 photos, replaced with wood
shingles 1986-87 reconstruction), log purlins; door double-layer vertical
planks from porch to one room; multi-light hopper windows, heavy shutters
replacing metal window bands; rock-slab porch floor, creek-rock foundation;
stove pipe through roof. Photo p.1: front gable, open porch on two log
posts, front beam, exposed rafters/purlins in porch gable, door left of
centre, firewood stacked right bay (movable, not modeled). Photo p.3:
side elevation, porch open at front third, small window toward rear,
stovepipe near rear.
FOOTPRINT FLAG (major): Overture/OSM polygon 7.9x9.7m is far larger than
the nominated 15x18ft (4.6x5.5m) cabin + 9ft (2.7m) porch. Model uses
evidence dimensions (5.5m wide x 4.6m cabin + 2.7m porch, centred in
footprint, ridge N-S along footprint long axis, porch south - orientation
inferred from footprint elongation, not stated in nomination).
Heights: eave 2.55m, ridge 4.25m by door/photo proportion; manifest
area-default 5.0/6.53m rejected for a one-room cabin (flagged).
Plan: x east, y north. Cabin x[-2.75,2.75], y[-0.95,3.65]; porch to y-3.65.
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
 {'gersId':'acc2a5e6-9eca-4141-bfdc-77b7e2df4e43','version':1,
  'outline':[[-113.4602194,48.4150723],[-113.4602235,48.4151578],[-113.4603262,48.4151556],[-113.4603221,48.4150701],[-113.4602194,48.4150723]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86003702", "acc2a5e6-9eca-4141-bfdc-77b7e2df4e43"
EAVE, RIDGE = 2.55, 4.25
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, YF, YR, YP = -2.75, 2.75, -0.95, 3.65, -3.65
    front = ([X0, YF], [X1, YF]); rear = ([X1, YR], [X0, YR])
    east = ([X1, YF], [X1, YR]); west = ([X0, YR], [X0, YF])
    for a, bb in (front, rear, east, west):
        B.wall(a, bb, EAVE, "wall", 0, 0)
        # horizontal log courses: shadow strips every ~0.3m
        for i in range(1, 8):
            B.strip(a, bb, i*0.32-0.02, i*0.32+0.02, "roof", 0.03)
    # square-cut log crowns protruding at corners, alternating direction
    for i in range(8):
        h = 0.18 + i*0.32
        for cx, cy in ((X0, YF), (X1, YF), (X0, YR), (X1, YR)):
            if i % 2 == 0:
                B.box("wall", cx-0.30, cx+0.30, cy-0.12, cy+0.12, h-0.10, h+0.10)
            else:
                B.box("wall", cx-0.13, cx+0.13, cy-0.34, cy+0.34, h-0.11, h+0.11)
    # creek-rock foundation + rock-slab porch floor
    B.box("roof", X0-0.08, X1+0.08, YF-0.08, YR+0.08, -0.05, 0.2)
    B.box("roof", X0-0.1, X1+0.1, YP-0.05, YF, -0.02, 0.14)
    # cabin gables (log) front/rear
    for y in (YF, YR):
        g.triangle("wall", P([X0, y], EAVE), P([X1, y], EAVE), P([0, y], RIDGE))
        for i in range(1, 5):
            h = EAVE + i*0.34; w = 2.75*(RIDGE-h)/(RIDGE-EAVE)
            seg = ([-w, y], [w, y]) if y == YF else ([w, y], [-w, y])
            B.strip(seg[0], seg[1], h-0.02, h+0.02, "roof", 0.03)
    # roof: wood shingles (post-1987), wide overhangs, ridge N-S over porch
    for sx in (-1, 1):
        B.roof_quad("roof", ([sx*3.2, YP-0.35], EAVE-0.12), ([sx*3.2, YR+0.4], EAVE-0.12),
                    ([0, YR+0.4], RIDGE+0.08), ([0, YP-0.35], RIDGE+0.08)) if sx > 0 else \
        B.roof_quad("roof", ([sx*3.2, YR+0.4], EAVE-0.12), ([sx*3.2, YP-0.35], EAVE-0.12),
                    ([0, YP-0.35], RIDGE+0.08), ([0, YR+0.4], RIDGE+0.08))
    B.box("roof", -0.14, 0.14, YP-0.35, YR+0.4, RIDGE+0.02, RIDGE+0.16)  # ridge cap
    # log purlins under roof, exposed in porch gable (photo p.1)
    for px in (-2.0, -1.0, 0.0, 1.0, 2.0):
        h = RIDGE - abs(px)/3.2*(RIDGE-EAVE+0.12) - 0.16
        B.box("wall", px-0.09, px+0.09, YP-0.1, YR, h-0.09, h+0.09)
    # porch: two log posts, front beam, side beams, rafter tails
    for px in (-2.5, 2.5):
        g.cylinder("wall", [px, 0.1, -(-3.45)], 0.15, 2.35, segments=10)
        B.box("wall", px-0.11, px+0.11, -3.55, YF, 2.28, 2.48)  # side beam
    B.box("wall", -2.85, 2.85, -3.62, -3.3, 2.32, 2.56)          # front beam
    for rx in (-2.4, -1.6, -0.8, 0.0, 0.8, 1.6, 2.4):            # rafters in open gable
        top_h = RIDGE - abs(rx)/3.2*(RIDGE-EAVE) - 0.05
        g.quad("wall", P([rx-0.06, -3.5], 2.5), P([rx+0.06, -3.5], 2.5),
               P([rx+0.06, -3.5], top_h), P([rx-0.06, -3.5], top_h), u=1, v=1)
    # door: double-layer vertical planks, left (west) of centre, iron latch
    B.poly(front[0], front[1], 0.40, 1.1, [(-.5,0.14),(.5,0.14),(.5,2.18),(-.5,2.18)], "wall", 0.05)
    B.poly(front[0], front[1], 0.40, 0.95, [(-.5,0.18),(.5,0.18),(.5,2.12),(-.5,2.12)], "accent", 0.075)
    for dx in (-0.3, 0.0, 0.3):
        B.rect(front[0], front[1], 0.40+dx/5.5, 0.05, 0.25, 2.05, mat="accent", trim=False, mullions=0)
    B.rect(front[0], front[1], 0.40, 0.95, 0.62, 0.74, mat="accent", trim=False, mullions=0)  # cross brace
    B.steps(front[0], front[1], 0.40, w=1.3, top=0.18, n=2)
    # windows: multi-light hopper, heavy shutters; front-east (behind woodpile
    # in photo, placement inferred), both sides toward rear, rear centre
    def shuttered(a, bb, t):
        B.rect(a, bb, t, 0.78, 1.25, 2.0, mullions=2)
        for s in (-1, 1):
            B.rect(a, bb, t+s*0.62/5.5 if abs(bb[0]-a[0])>abs(bb[1]-a[1]) else t+s*0.62/4.6,
                   0.4, 1.22, 2.03, mat="wall", trim=False, mullions=0)
    shuttered(front[0], front[1], 0.76)
    B.rect(east[0], east[1], 0.72, 0.78, 1.3, 2.0, mullions=2)
    B.rect(west[0], west[1], 0.28, 0.78, 1.3, 2.0, mullions=2)
    B.rect(rear[0], rear[1], 0.5, 0.78, 1.3, 2.0, mullions=2)
    # stovepipe through roof near rear (photo p.3), cement chimney base inside
    g.cylinder("accent", [0.75, 3.1, -2.7], 0.09, 1.9, segments=10)
    g.cylinder("accent", [0.75, 4.92, -2.7], 0.14, 0.1, segments=10)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Upper Park Creek Patrol Cabin", GERS, B,
        [0.50, 0.40, 0.29, 1], [0.38, 0.33, 0.27, 1], [0.20, 0.16, 0.12, 1],
        EAVE, RIDGE + 0.16,
        "Manual bespoke from nomination text + Photos pp.1,3,5,7 viewed. Log cabin 15x18ft + 9ft porch (evidence dimensions; Overture/OSM footprint 7.9x9.7m oversize, flagged), lap-notched crowns, log purlins, open porch on log posts, plank door, shuttered multi-light windows, wood-shingle gable roof (1986-87 reconstruction; 1985 photos show corrugated metal). Eave 2.55m/ridge 4.41m by photo proportion; area-default heights rejected. No generator, no photo textures.",
        texture="clapboard")
