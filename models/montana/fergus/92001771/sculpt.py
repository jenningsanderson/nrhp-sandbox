#!/usr/bin/env python3
"""MANUAL bespoke: Schroeder Hospital (92001771), 1903, Queen Anne stone.
Read S7 + Photos pp.1,3 (captions 2,4: south+east elevations; northwest).
Evidence: two-story T-shaped sandstone residence, steep intersecting gables
EQUAL ridge height; projecting leg on north side of street (east/SE) elevation
with projecting bay window centred first floor, bay steep hipped roof, large
fixed window + stained-glass transom, flanking 1-over-1; entrance in re-entrant
corner sheltered by one-story hipped porch filling corner, 3 chamfered columns,
vertical-board balustrade, concrete deck, transom over door; penteave in gable
ends interrupted by pair inset wood 1-over-1 on street elevation (p.1, also
pair in NW gable p.3); walls broken-range ashlar sandstone pitched face, wood
shingling under gable ends + bay walls; sandstone lintels/sills; composition
shingles, narrow 2-piece fascia, modest boxed overhang; two large brick
chimneys (interior ridge near T intersection + added one back of central leg);
one-story stone element in back corner; rear frame addition + frame garage
non-historic (p.3 shed mass) NOT modeled.
FOOTPRINT: Overture polygon 15.9x9.3m rectangle (NE-SW x NW-SE); house is
T-shaped inside that envelope, corners empty, bay/porch within envelope.
Overture ML height 3.19m is plainly not 2-story eave; eave 6.1/ridge 9.4 by
photo proportion + steep pitch, total 10.0 chimney. Local u NE along street
frontage (+NE=north leg), v SE toward street (front v~+4.0, bay to +4.7).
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
 {'gersId':'fa145e94-91ef-4a0c-809b-a01b49aaa6c4','version':2,
  'outline':[[-109.425457,47.062609],[-109.425608,47.062508],[-109.425522,47.062449],[-109.425372,47.06255],[-109.425457,47.062609]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001771", "fa145e94-91ef-4a0c-809b-a01b49aaa6c4"
EU = (0.713, 0.700)    # NE along frontage
EV = (0.700, -0.713)   # SE toward street
YAW = math.atan2(-EU[1], EU[0])
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.1, 9.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def block(u0, u1, v0, v1, h=EAVE, mat="wall"):
        for seg in [S(u0, v1, u1, v1), S(u1, v1, u1, v0), S(u1, v0, u0, v0), S(u0, v0, u0, v1)]:
            B.wall(seg[0], seg[1], h, mat, 0, 0)
            B.strip(seg[0], seg[1], 0, 0.5, "roof", 0.05)  # stone base course
    def gable_roof(u0, u1, v0, v1, axis):
        # axis 'u': ridge along u (gable ends at u0/u1); 'v': ridge along v
        o = 0.32
        if axis == 'u':
            vm = (v0+v1)/2
            for sgn, vv in [(1, v1+o), (-1, v0-o)]:
                B.roof_quad("roof", (T(u0-o, vv), EAVE), (T(u1+o, vv), EAVE),
                            (T(u1+o, vm), RIDGE), (T(u0-o, vm), RIDGE))
            for u in (u0, u1):
                g.triangle("roof", P(T(u, v0), EAVE), P(T(u, v1), EAVE), P(T(u, vm), RIDGE))
        else:
            um = (u0+u1)/2
            for sgn, uu in [(1, u1+o), (-1, u0-o)]:
                B.roof_quad("roof", (T(uu, v0-o), EAVE), (T(uu, v1+o), EAVE),
                            (T(um, v1+o), RIDGE), (T(um, v0-o), RIDGE))
            for v in (v0, v1):
                g.triangle("roof", P(T(u0, v), EAVE), P(T(u1, v), EAVE), P(T(um, v), RIDGE))
    # main/rear block: u -7.4..3.4, v -4.6..0.6, ridge along u
    block(-7.4, 3.4, -4.6, 0.6)
    # projecting north leg: u 1.6..7.4, v -1.2..4.0, ridge along v (gable to street)
    block(1.6, 7.4, -1.2, 4.0)
    gable_roof(-7.4, 3.4, -4.6, 0.6, 'u')
    gable_roof(1.6, 7.4, -1.2, 4.0, 'v')
    # one-story stone element, back (NW) corner behind north leg
    block(3.4, 7.0, -4.6, -1.2, h=3.1)
    lbox("roof", 3.25, 7.15, -4.75, -1.05, 3.1, 3.38)
    # bay window: centred on north leg front (u=4.5), wood-shingled, hipped cap
    block(3.1, 5.9, 4.0, 4.72, h=3.15, mat="roof")
    # bay hip cap
    B.roof_quad("roof", (T(2.95, 4.9), 3.15), (T(6.05, 4.9), 3.15),
                (T(5.5, 3.95), 4.05), (T(3.5, 3.95), 4.05))
    for seg in [S(3.15, 4.9, 3.3, 3.95), S(5.7, 3.95, 5.85, 4.9)]:
        pass
    g.triangle("roof", P(T(2.95, 4.9), 3.15), P(T(3.1, 3.95), 3.15), P(T(3.5, 3.95), 4.05))
    g.triangle("roof", P(T(5.9, 3.95), 3.15), P(T(6.05, 4.9), 3.15), P(T(5.5, 3.95), 4.05))
    bf = S(3.1, 4.72, 5.9, 4.72)
    B.rect(bf[0], bf[1], 0.5, 1.95, 0.95, 2.45, mullions=0)          # large fixed
    B.rect(bf[0], bf[1], 0.5, 1.95, 2.52, 2.92, mullions=2)  # stained transom band
    for seg in [S(3.1, 4.72, 3.1, 4.0), S(5.9, 4.0, 5.9, 4.72)]:
        B.rect(seg[0], seg[1], 0.5, 0.5, 1.0, 2.6, mullions=0)
    # penteave strips across street gable + SW gable, interrupted by window pair
    pf = S(1.6, 4.0, 7.4, 4.0)
    B.strip(pf[0], pf[1], EAVE-0.12, EAVE+0.28, "roof", 0.42)
    for t in (0.40, 0.60):  # pair inset 1-over-1, street elevation, in shingled gable
        B.rect(pf[0], pf[1], t, 0.78, 6.35, 8.05, mullions=0)
    B.rect(pf[0], pf[1], 0.5, 0.9, 4.15, 5.75, mullions=0)  # upper front window above bay roof
    sw = S(-7.4, 0.6, -7.4, -4.6)
    B.strip(sw[0], sw[1], EAVE-0.12, EAVE+0.28, "roof", 0.42)
    for t in (0.38, 0.62):
        B.rect(sw[0], sw[1], t, 0.78, 6.35, 7.95, mullions=0)
    # porch filling re-entrant corner u -0.6..1.6, v 0.6..4.0: deck, columns,
    # balustrade, hipped roof, entrance door in re-entrant wall
    lbox("trim", -0.6, 1.6, 0.6, 4.0, 0, 0.42)
    for u, v in [(-0.35, 3.75), (0.5, 3.75), (1.35, 3.75), (-0.35, 1.6)]:
        c = T(u, v); g.box("trim", [c[0], 1.85, -c[1]], [0.24, 2.85, 0.24], yaw=YAW)
    # balustrade: vertical-board panels front + SW side
    for seg in [S(-0.6, 3.92, 1.6, 3.92), S(-0.52, 0.7, -0.52, 3.92)]:
        B.wall(seg[0], seg[1], 1.25, "roof", 0.42, 0)
        B.strip(seg[0], seg[1], 1.25, 1.38, "trim", 0.05)
    # porch hip roof
    B.roof_quad("roof", (T(-0.85, 4.25), 3.35), (T(1.85, 4.25), 3.35),
                (T(1.35, 2.2), 4.25), (T(-0.35, 2.2), 4.25))
    B.roof_quad("roof", (T(-0.85, 0.45), 3.35), (T(-0.85, 4.25), 3.35),
                (T(-0.35, 2.2), 4.25), (T(-0.35, 0.45), 4.25))
    g.triangle("roof", P(T(1.85, 4.25), 3.35), P(T(1.85, 0.45), 3.35), P(T(1.35, 2.2), 4.25))
    door_wall = S(-0.6, 0.6, 1.6, 0.6)
    B.door(door_wall[0], door_wall[1], 0.78, w=1.05, h0=0.42, h1=2.6, transom=True)
    B.rect(door_wall[0], door_wall[1], 0.22, 0.85, 1.15, 2.75, mullions=0)
    # windows: recessed street wall SW of porch, sides, rear (1-over-1, stone sills=trim)
    rec = S(-7.4, 0.6, -0.6, 0.6)
    for t in (0.18, 0.45, 0.72):
        B.rect(rec[0], rec[1], t, 0.9, 1.15, 2.8, mullions=0)
        B.rect(rec[0], rec[1], t, 0.9, 4.15, 5.75, mullions=0)
    ne = S(7.4, 4.0, 7.4, -1.2)   # NE side of north leg
    for t in (0.3, 0.72):
        B.rect(ne[0], ne[1], t, 0.9, 1.15, 2.8, mullions=0)
        B.rect(ne[0], ne[1], t, 0.9, 4.15, 5.75, mullions=0)
    rear = S(3.4, -4.6, -7.4, -4.6)
    for t in (0.16, 0.42, 0.68, 0.88):
        B.rect(rear[0], rear[1], t, 0.9, 1.15, 2.8, mullions=0)
        B.rect(rear[0], rear[1], t, 0.9, 4.15, 5.75, mullions=0)
    # pair in NW-facing gable of north leg (p.3) + stone element window
    nwg = S(7.4, -1.2, 1.6, -1.2)
    for t in (0.40, 0.60):
        B.rect(nwg[0], nwg[1], t, 0.78, 6.35, 8.05, mullions=0)
    # two large brick chimneys (accent = dark brick-brown)
    for u, v in [(2.4, -0.6), (-3.2, -3.4)]:
        lbox("roof", u-0.42, u+0.42, v-0.42, v+0.42, 7.6, 10.0)
        lbox("trim", u-0.52, u+0.52, v-0.52, v+0.52, 9.82, 10.0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Schroeder Hospital", GERS, B,
        [0.72, 0.63, 0.48, 1], [0.36, 0.31, 0.27, 1], [0.20, 0.24, 0.28, 1],
        EAVE, 10.0,
        "Manual bespoke from S7+Photos pp.1,3 viewed. T-plan sandstone (ashlar texture), steep intersecting gables equal ridge 9.4m eave 6.1m (Overture ML 3.19 rejected), shingled gable ends+bay, bay fixed window/stained transom/hip cap, penteaves, re-entrant hipped porch 3 columns+board balustrade, 2 brick chimneys total 10.0m, one-story stone back element; rear frame addition/garage not modeled. Footprint rectangle is envelope, T corners empty. No generator, no photo textures.",
        texture="stone")
