#!/usr/bin/env python3
"""MANUAL bespoke: Babb-Piegan Inspection Station (06000252), 1933, NPS Rustic.
Read S7 (9pp continuation) + Photos pp.1,3,5,7,9 (captions even pp.).
Evidence: symmetrical 2-story + basement/attic, ~144x35 ft, platform frame
resembling log cabin, half-log siding painted dark brown with heavy white
chinking, stone-faced foundation + two stone chimneys at gable ends, side
gable roofs (main + each garage wing) asphalt shingles, exposed log rafter
tails, saddle-notched full-log corners. East facade main, faces US 89:
2 historic main doors (north one infilled to window), triple casements
flanking, upper double 6/1 + two sets white French doors (former canopy,
removed; 2 log columns remain), batten doors on garage wings, garage wings
set back, historically 3 bays each separated by half-log columns: north 3
white garage doors, south 2 + northern bay converted to triple window.
West rear: 17 6/1 windows near-symmetrical, two 1-story wood-room projections
with shed roofs, later enclosed-porch additions (south runs full garage-wing
length, horizontal board siding). North/south ends: triple/double windows,
attic window + triangular louvred vent in gables, stone chimney between
garage and main. Photo p.3 east elevation, p.7 east oblique, pp.1/5/9 ends.
FOOTPRINT: fits evidence in uv (u=81.2deg N, v=W): u -21.2..23.6 (44.8m ~
144ft), main block u -8.2..9.5, east face v=-7.6, depth to v=4.2; garage
wings set back (S v=-4.3, N v=-5.2), rear projections to v~7.9. Model as
footprint uv. Heights (no Overture height): main eave 6.3m ridge 9.1m,
garage eave 3.3m ridge 5.4m by photo proportion.
Local: u north along east facade, v west inward.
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
 {'gersId':'7cbdddd8-0357-47c1-a061-a26c9d75708d','version':4,
  'outline':[[-113.3808213,48.9930687],[-113.3808723,48.9930737],[-113.380903,48.9929395],[-113.3807378,48.9929232],[-113.3807114,48.9930385],[-113.3806657,48.993034],[-113.3806294,48.9931923],[-113.380662,48.9931955],[-113.380633,48.9933219],[-113.3807368,48.9933321],[-113.380751,48.9932702],[-113.380814,48.9932764],[-113.3808302,48.9932058],[-113.3807908,48.9932019],[-113.3808213,48.9930687]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "06000252", "7cbdddd8-0357-47c1-a061-a26c9d75708d"
_ang = math.radians(81.2)
EU = (math.cos(_ang), math.sin(_ang)); EV = (-EU[1], EU[0])  # u N, v W
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
ME, MR = 6.3, 9.1      # main eave/ridge
GE, GR = 3.3, 5.4      # garage eave/ridge

def block(B, u0, u1, v0, v1, eave, ridge, mat="wall", gable_mat=None):
    """Rectangular block, side-gable ridge along u (gable ends at u0/u1)."""
    g = B.g
    for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
        B.wall(seg[0], seg[1], eave, mat)
    vm = (v0+v1)/2
    for (a, bb, c, d) in [(T(u0-0.3, v0-0.45), T(u1+0.3, v0-0.45), T(u1+0.3, vm), T(u0-0.3, vm)),
                          (T(u1+0.3, v1+0.45), T(u0-0.3, v1+0.45), T(u0-0.3, vm), T(u1+0.3, vm))]:
        g.quad("roof", P(a, eave), P(bb, eave), P(c, ridge), P(d, ridge), u=6, v=2)
    for u in (u0, u1):
        g.triangle(gable_mat or mat, P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))

def chinking(B, seg, h0, h1):
    """Heavy white chinking lines over dark half-log siding."""
    h = h0+0.32
    while h < h1-0.1:
        B.strip(seg[0], seg[1], h, h+0.09, "trim", 0.035)
        h += 0.38

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(1, 0); g = B.g
    # main block + garage wings (set back east faces) + rear projections
    block(B, -8.2, 9.5, -7.6, 4.2, ME, MR)
    block(B, -21.1, -8.2, -4.3, 4.2, GE, GR)          # south garage wing
    block(B, 9.5, 23.6, -5.2, 2.5, GE, GR)            # north garage wing
    # rear shed-roof projections (board siding = trim-dark via accent? use wall, lower)
    for (u0, u1, v1) in [(8.7, 16.6, 7.1), (-21.1, -8.2, 7.9)]:
        for seg in [S(u0, 4.2 if u0 > 0 else 4.2, u1, 4.2), S(u1, 2.5 if u0 > 0 else 4.2, u1, v1),
                    S(u1, v1, u0, v1), S(u0, v1, u0, 2.5 if u0 > 0 else 4.2)]:
            B.wall(seg[0], seg[1], 2.9, "wall")
        a, bb, c, d = T(u0-0.2, 2.3 if u0 > 0 else 4.0), T(u1+0.2, 2.3 if u0 > 0 else 4.0), \
                      T(u1+0.2, v1+0.35), T(u0-0.2, v1+0.35)
        g.quad("roof", P(a, 3.55), P(bb, 3.55), P(c, 2.85), P(d, 2.85), u=4, v=1)
    east = S(-8.2, -7.6, 9.5, -7.6)
    def eat(u): return (u+8.2)/17.7
    chinking(B, east, 0, ME)
    chinking(B, S(-21.1, -4.3, -8.2, -4.3), 0, GE)
    chinking(B, S(9.5, -5.2, 23.6, -5.2), 0, GE)
    chinking(B, S(9.5, -7.6, 9.5, 4.2), 0, ME)   # north gable end
    chinking(B, S(-8.2, 4.2, -8.2, -7.6), 0, ME) # south gable end
    # stone foundation band
    for seg in [east, S(-21.1, -4.3, -8.2, -4.3), S(9.5, -5.2, 23.6, -5.2)]:
        B.strip(seg[0], seg[1], 0, 0.45, "accent", 0.06)
    # east main: surviving door (south of centre) + infilled north door/window
    B.door(east[0], east[1], eat(-1.6), w=1.05, h0=0.35, h1=2.55, transom=False)
    B.rect(east[0], east[1], eat(2.6), 1.0, 1.15, 2.55, mullions=0)   # infilled door
    B.steps(east[0], east[1], eat(-1.6), w=2.2, top=0.35, n=2)
    # two remaining log canopy columns flanking main doors
    for u in (-3.4, 4.4):
        c = T(u, -8.55); B.column(c[0], c[1], 0, 3.35, r=0.17, mat="wall", square=True)
    c1, c2 = T(-3.4, -8.55), T(4.4, -8.55)
    g.quad("trim", P(c1, 0.32), P(c2, 0.32), P(T(4.4, -7.6), 0.32), P(T(-3.4, -7.6), 0.32),
           u=3, v=1, normal=[0, 1, 0])  # stone/concrete slab
    # triple casements flanking doors, ground; upper double 6/1 + French doors
    for uc in (-5.6, 6.4):
        for du in (-1.05, 0, 1.05):
            B.rect(east[0], east[1], eat(uc+du), 0.92, 1.05, 2.65, mullions=0)
    for uc in (-5.6, 6.4):
        for du in (-0.62, 0.62):
            B.rect(east[0], east[1], eat(uc+du), 1.0, 3.95, 5.75, mullions=0)
    for uc in (-1.6, 2.6):  # white French doors, upper (former canopy)
        B.rect(east[0], east[1], eat(uc), 1.7, 3.55, 5.85, mat="trim", trim=False, mullions=1)
        B.rect(east[0], east[1], eat(uc), 1.7, 5.05, 5.12, mat="accent", trim=False, mullions=0)
    # garage bays: white doors, half-log columns between, batten side doors
    def garage(u0, u1, v, doors):
        seg = S(u0, v, u1, v)
        for i, uc in enumerate(doors):
            if uc is None:  # converted bay: triple window
                c = u0 + (i+0.5)*(u1-u0)/3
                for du in (-1.05, 0, 1.05):
                    B.rect(seg[0], seg[1], (c+du-u0)/(u1-u0), 0.92, 0.95, 2.35, mullions=0)
            else:
                B.rect(seg[0], seg[1], (uc-u0)/(u1-u0), 2.55, 0.08, 2.65,
                       mat="trim", trim=False, mullions=0)
                for hh in (0.75, 1.4, 2.05):
                    B.rect(seg[0], seg[1], (uc-u0)/(u1-u0), 2.55, hh, hh+0.07,
                           mat="accent", trim=False, mullions=0)
        for i in range(4):  # half-log bay columns
            u = u0 + i*(u1-u0)/3
            c = T(u, v-0.18); B.column(c[0], c[1], 0.3, GE, r=0.16, mat="wall", square=True)
    garage(9.5, 23.6, -5.2, [11.85, 16.55, 21.25])       # north: 3 white doors
    garage(-21.1, -8.2, -4.3, [-19.0, -14.7, None])      # south: 2 + converted
    # batten doors on wings near main block
    B.door(S(-21.1, -4.3, -8.2, -4.3)[0], S(-21.1, -4.3, -8.2, -4.3)[1],
           (-9.6+21.1)/12.9, w=0.95, h0=0.45, h1=2.5, transom=False)
    # west rear: 17 windows near-symmetrical (9 ground groups, 8 upper)
    west = S(9.5, 4.2, -8.2, 4.2)
    def wat(u): return (9.5-u)/17.7
    for u in (-7.2, -4.6, -3.5, -2.4, 0.65, 3.6, 4.7, 5.8, 8.4):
        B.rect(west[0], west[1], wat(u), 0.92, 1.05, 2.55, mullions=0)
    for u in (-6.2, -4.0, -1.8, -0.55, 1.85, 3.1, 5.3, 7.5):
        B.rect(west[0], west[1], wat(u), 0.92, 3.95, 5.7, mullions=0)
    # rear projection windows/door
    seg = S(16.6, 7.1, 8.7, 7.1)
    for t in (0.35, 0.62):
        B.rect(seg[0], seg[1], t, 0.95, 1.1, 2.3, mullions=0)
    seg = S(-8.2, 7.9, -21.1, 7.9)
    for t in (0.18, 0.38, 0.58, 0.78):
        B.rect(seg[0], seg[1], t, 0.95, 1.05, 2.35, mullions=0)
    B.door(seg[0], seg[1], 0.92, w=0.95, h0=0.1, h1=2.3, transom=False)
    # gable ends: triple ground, double upper, attic window, triangular vent
    for (u, flip) in [(9.5, False), (-8.2, True)]:
        seg = S(u, -7.6, u, 4.2) if not flip else S(u, 4.2, u, -7.6)
        for t in (0.32, 0.47, 0.62):
            B.rect(seg[0], seg[1], t, 0.92, 1.05, 2.6, mullions=0)
        for t in (0.40, 0.56):
            B.rect(seg[0], seg[1], t, 0.92, 3.95, 5.7, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 0.8, 6.75, 7.65, mullions=0)      # attic
        # triangular louvred vent above attic window
        vv = -1.7
        g.triangle("accent", P(T(u, vv-0.55), 7.95), P(T(u, vv+0.55), 7.95),
                   P(T(u, vv), 8.65))
    # garage gable ends: attic window + vent, end windows (photos pp.1,5)
    for (u, v0, v1) in [(23.6, -5.2, 2.5), (-21.1, -4.3, 4.2)]:
        seg = S(u, v0, u, v1)
        for t in (0.35, 0.65):
            B.rect(seg[0], seg[1], t, 0.95, 1.05, 2.4, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 0.75, 3.7, 4.45, mullions=0)
    # stone chimneys at main gable ends, between garage and main
    for u in (-8.2, 9.5):
        c = T(u, -1.7); yaw = math.atan2(-EU[1], EU[0])
        g.box("accent", [c[0], 7.6, -c[1]], [1.05, 5.4, 1.5], yaw=yaw)
        g.box("trim", [c[0], 10.32, -c[1]], [1.25, 0.22, 1.7], yaw=yaw)
    # exposed rafter tails under main eaves (east)
    for i in range(15):
        u = -7.8 + i*1.22; c = T(u, -8.15); yaw = math.atan2(-EU[1], EU[0])
        g.box("wall", [c[0], ME-0.18, -c[1]], [0.16, 0.16, 0.85], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Babb--Piegan, Montana, Inspection Station", GERS, B,
        [0.30, 0.20, 0.13, 1], [0.36, 0.33, 0.30, 1], [0.20, 0.23, 0.26, 1],
        ME, 10.43,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. NPS Rustic "
        "half-log dark brown with white chinking geometry, 2-story main "
        "(eave 6.3m ridge 9.1m) + set-back 1-story garage wings (3 white "
        "doors N, 2+converted bay S), stone chimneys/foundation, east "
        "facade doors/triple casements/French doors/canopy columns, west "
        "17-window rear + shed projections, attic vents. Footprint uv fits "
        "144ft evidence length. No generator, no photo textures.",
        texture="clapboard")
