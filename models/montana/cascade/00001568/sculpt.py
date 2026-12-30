#!/usr/bin/env python3
"""MANUAL bespoke: Masonic Temple (00001568), 821 Central Ave, Great Falls, 1914.
Read S7 + Photos p.1 south, p.3 east, p.5 north, p.7 west (captions 2,4,6,8).
Evidence: 3-story massive brown brick, symmetrical, stone foundation/veneer
midway into 1st story, common-bond brick polychrome details, gabled towers
tying into continuous flat parapet of blond brick w/ checkerboard polychrome
trim + dark coping. South: massive full-height gabled entry tower dividing
facade, grouped 6-paned windows banded pairs/triplets, sandstone surrounds,
flanking round-arch entrances w/ double doors + arched transoms, stepped
polychrome gable trim framing terra-cotta Masonic medallion. Outer raised
gabled bays: 2nd-floor balconet French doors iron rail on consoles, 3rd pair
under sandstone lintel. Inner bays: paired casements 1st/2nd, triad 9/1 3rd,
checkerboard spandrels 2nd-3rd, terra-cotta squares. East: engaged side tower,
2 gable-capped piers, large 1st arch infill, tiered windows, side entrance.
West: broad arch infill tripartite pilasters. North: salmon brick planar wall,
1-story flat appendage, round-arch entrances each end, segmental windows
infilled, fire escape. Dims 96x120ft in S8.
Footprint: main x-15..15 y-11.8..9.1, entry tower protrudes S x-5.6..3.9
y-17.8..-11.7, north appendage strip y9.1..15.3. Height: lodge ceilings 18ft
(S7) => parapet 14.2m, corner gables 15.7m, tower gable 17.3m by photo
proportion; Overture eave 9.3/total 15.08 rejected as too low, flagged.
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
 {'gersId':'5b654b05-ead9-4196-8f2e-3723d667237c','version':2,
  'outline':[[-111.2926126,47.505734],[-111.2926666,47.5057346],[-111.2926706,47.5055469],[-111.2925437,47.5055456],[-111.2925449,47.5054921],[-111.29242,47.5054909],[-111.2924188,47.5055457],[-111.2922741,47.5055442],[-111.29227,47.5057326],[-111.2923216,47.5057331],[-111.2923204,47.5057886],[-111.2926114,47.5057915],[-111.2926126,47.505734]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "00001568", "5b654b05-ead9-4196-8f2e-3723d667237c"
PARAPET = 14.2
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, YS, YN = -15.0, 15.0, -11.8, 9.1
    south = ([X0, YS], [X1, YS]); north = ([X1, YN], [X0, YN])
    east = ([X1, YS], [X1, YN]); west = ([X0, YN], [X0, YS])
    for seg in (south, north, east, west):
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.7, "trim", 0.07)          # stone base/veneer
        B.strip(seg[0], seg[1], 12.9, PARAPET, "trim", 0.13)   # blond parapet band
        B.strip(seg[0], seg[1], PARAPET, PARAPET + 0.18, "accent", 0.17)  # dark coping
    g.quad("roof", P([X0, YS], 13.8), P([X1, YS], 13.8), P([X1, YN], 13.8),
           P([X0, YN], 13.8), u=8, v=6, normal=[0, 1, 0])
    # checkerboard polychrome trim under parapet (south/east) + diamonds
    for seg in (south, east):
        n = 56
        for i in range(n):
            if i % 2 == 0:
                B.rect(seg[0], seg[1], (i + 0.5) / n, 0.34, 12.45, 12.85,
                       mat="accent", trim=False, mullions=0)
    def at(x): return (x - X0) / (X1 - X0)
    # --- central entry tower (footprint protrusion) ---
    TX0, TX1, TY = -5.6, 3.9, -17.8
    tf = ([TX0, TY], [TX1, TY]); te = ([TX1, TY], [TX1, YS]); tw = ([TX0, YS], [TX0, TY])
    for seg in (tf, te, tw):
        B.wall(seg[0], seg[1], 15.1, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.7, "trim", 0.07)
    # tower gable (front triangle + roof slopes back to main roof)
    cx = (TX0 + TX1) / 2
    g.triangle("wall", P([TX0, TY], 15.1), P([TX1, TY], 15.1), P([cx, TY], 17.3))
    g.triangle("wall", P([TX1, YS], 15.1), P([TX0, YS], 15.1), P([cx, YS], 17.3))
    B.roof_quad("roof", ([TX0, TY], 15.1), ([cx, TY], 17.3), ([cx, YS], 17.3), ([TX0, YS], 15.1))
    B.roof_quad("roof", ([cx, TY], 17.3), ([TX1, TY], 15.1), ([TX1, YS], 15.1), ([cx, YS], 17.3))
    for i in range(7):  # stepped polychrome gable trim approx: light blocks up slopes
        for sgn in (-1, 1):
            x = cx + sgn * (0.7 + i * 0.62); h = 17.05 - i * 0.3
            B.rect(tf[0], tf[1], (x - TX0) / (TX1 - TX0), 0.34, h - 0.3, h,
                   mat="trim", trim=False, mullions=0)
    B.disc(tf[0], tf[1], 0.5, 0.85, 16.15, "trim", 0.1, ring=True, seg=4)  # Masonic diamond medallion
    def tat(x): return (x - TX0) / (TX1 - TX0)
    # tower grouped windows: triplet 3rd, triplet 2nd, pair 1st + name band
    for x in (cx - 1.7, cx, cx + 1.7):
        B.rect(tf[0], tf[1], tat(x), 1.25, 10.6, 13.9, mullions=1)
        B.rect(tf[0], tf[1], tat(x), 1.25, 7.3, 9.7, mullions=1)
    B.strip(tf[0], tf[1], 6.35, 6.95, "trim", 0.12)            # MASONIC TEMPLE band
    B.rect(tf[0], tf[1], tat(cx), 1.7, 3.1, 5.6, mullions=1)
    B.rect(tf[0], tf[1], tat(cx), 1.1, 0.55, 1.55, mullions=1)  # basement window
    for seg in (te, tw):
        B.rect(seg[0], seg[1], 0.5, 1.1, 10.8, 13.4, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.1, 7.5, 9.6, mullions=1)
    # --- south inner + corner bays ---
    for sgn in (-1, 1):
        xi = sgn * 8.6   # inner bay centre
        xo = sgn * 12.7  # outer gabled bay centre
        # checkerboard spandrel between 2nd/3rd inner bay
        for i in range(9):
            for j in range(2):
                if (i + j) % 2 == 0:
                    B.rect(south[0], south[1], at(xi - 1.9 + i * 0.475), 0.42,
                           9.95 + j * 0.45, 10.38 + j * 0.45, mat="trim", trim=False, mullions=0)
        for dx in (-1.05, 1.05):  # paired casements 1st/2nd
            B.rect(south[0], south[1], at(xi + dx), 1.45, 2.6, 5.7, mullions=1)
            B.rect(south[0], south[1], at(xi + dx), 1.45, 7.2, 9.9, mullions=1)
        for dx in (-1.6, 0, 1.6):  # triad 9/1 third
            B.rect(south[0], south[1], at(xi + dx), 1.25, 10.95, 12.75, mullions=1)
        B.strip([xi - 2.5, YS], [xi + 2.5, YS], 12.8, 13.05, "trim", 0.1)
        # corner raised gabled bay: projection + gable
        bx0, bx1 = (xo - 2.3, xo + 2.3)
        B.box("wall", bx0, bx1, YS - 0.55, YS + 0.1, 0, 14.9)
        g.triangle("wall", P([bx0, YS - 0.55], 14.9), P([bx1, YS - 0.55], 14.9),
                   P([xo, YS - 0.55], 15.95))
        B.roof_quad("roof", ([bx0, YS - 0.55], 14.9), ([xo, YS - 0.55], 15.95),
                    ([xo, YS + 2.2], 15.95), ([bx0, YS + 2.2], 14.9))
        B.roof_quad("roof", ([xo, YS - 0.55], 15.95), ([bx1, YS - 0.55], 14.9),
                    ([bx1, YS + 2.2], 14.9), ([xo, YS + 2.2], 15.95))
        B.disc(south[0], south[1], at(xo), 0.5, 15.15, "trim", 0.62, seg=4)
        bf = ([bx0, YS - 0.55], [bx1, YS - 0.55])
        for dx in (-0.95, 0.95):  # 3rd pair + 1st pair on bay face
            B.rect(bf[0], bf[1], (dx + 2.3) / 4.6, 1.3, 11.2, 13.2, mullions=1)
            B.rect(bf[0], bf[1], (dx + 2.3) / 4.6, 1.3, 2.6, 5.7, mullions=1)
        # balconet: French doors 2nd + iron rail slab on consoles
        B.door(bf[0], bf[1], 0.5, w=1.9, h0=7.15, h1=10.05, double=True, transom=True)
        B.box("accent", xo - 1.5, xo + 1.5, YS - 1.45, YS - 0.5, 7.0, 7.14)
        B.box("accent", xo - 1.5, xo + 1.5, YS - 1.48, YS - 1.4, 8.02, 8.14)
        for k in range(13):
            B.box("accent", xo - 1.44 + k * 0.24 - 0.025, xo - 1.44 + k * 0.24 + 0.025,
                  YS - 1.47, YS - 1.41, 7.14, 8.02)
        for dx in (-1.15, 0, 1.15):
            B.box("trim", xo + dx - 0.16, xo + dx + 0.16, YS - 1.3, YS - 0.55, 6.35, 7.0)
        # flanking arched entrance beside tower
        ex = -7.3 if sgn < 0 else 5.6
        B.arch(south[0], south[1], at(ex), 1.95, 0.75, 4.6, mat="trim", keystone=True)
        B.door(south[0], south[1], at(ex), w=1.6, h0=0.75, h1=3.55, double=True, transom=False)
        B.steps(south[0], south[1], at(ex), w=2.5, top=0.75, n=4)
    # --- east elevation: engaged tower, big arch infill, tiered windows, door ---
    def eat(y): return (y - YS) / (YN - YS)
    B.box("wall", X1 - 0.1, X1 + 0.55, -3.4, 5.6, 0, 14.9)
    for y in (-3.0, 5.2):  # gable-capped piers
        g.triangle("wall", P([X1 + 0.55, y - 0.9], 14.9), P([X1 + 0.55, y + 0.9], 14.9),
                   P([X1 + 0.55, y], 15.8))
    ef = ([X1 + 0.55, -3.4], [X1 + 0.55, 5.6])
    B.arch(ef[0], ef[1], 0.5, 6.4, 1.7, 6.4, mat="trim", keystone=True)  # infilled arch
    for dy in (-2.4, -0.8, 0.8, 2.4):  # tiered arched windows above
        B.arch(ef[0], ef[1], (dy + 4.5) / 9.0, 1.25, 8.2, 13.3, mat="accent")
    B.strip(ef[0], ef[1], 14.35, 14.75, "trim", 0.1)  # open parapet rail band approx
    for y in (-8.6, -6.2):  # south portion windows + side entrance
        B.rect(east[0], east[1], eat(y), 1.35, 7.2, 10.0, mullions=1)
        B.rect(east[0], east[1], eat(y), 1.2, 11.3, 13.1, mullions=1)
    B.arch(east[0], east[1], eat(-7.4), 1.9, 0.75, 4.5, mat="trim", keystone=True)
    B.door(east[0], east[1], eat(-7.4), w=1.55, h0=0.75, h1=3.5, double=True, transom=False)
    B.steps(east[0], east[1], eat(-7.4), w=2.4, top=0.75, n=4)
    # --- west elevation: broad arch infill + windows (photo p.7) ---
    def wat(y): return (YN - y) / (YN - YS)
    B.arch(west[0], west[1], wat(-1.0), 7.2, 1.7, 6.6, mat="trim", keystone=True)
    for dy in (-2.4, 0, 2.4):
        B.rect(west[0], west[1], wat(-1.0 + dy), 0.55, 1.7, 6.0, mat="wall", trim=False, mullions=0)
    for y in (-8.5, -5.5, 2.5, 5.5):
        B.arch(west[0], west[1], wat(y), 1.2, 7.4, 10.1)
        B.arch(west[0], west[1], wat(y), 1.2, 11.2, 13.3)
    # --- north: planar wall small segmental windows + 1-story appendage ---
    for x in (-11, -7, -3, 1, 5, 9, 12.5):
        B.arch(north[0], north[1], (X1 - x) / (X1 - X0), 1.15, 11.6, 13.2, mat="accent")
        B.rect(north[0], north[1], (X1 - x) / (X1 - X0), 1.1, 8.3, 9.6, mullions=0)
    AX0, AX1, AY = -10.6, 11.3, 15.3
    af = ([AX1, AY], [AX0, AY]); ae = ([AX1, YN], [AX1, AY]); aw = ([AX0, AY], [AX0, YN])
    for seg in (af, ae, aw):
        B.wall(seg[0], seg[1], 5.6, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.2, "trim", 0.06)
        B.strip(seg[0], seg[1], 5.35, 5.6, "trim", 0.14)
    g.quad("roof", P([AX0, YN], 5.5), P([AX1, YN], 5.5), P([AX1, AY], 5.5),
           P([AX0, AY], 5.5), u=7, v=2, normal=[0, 1, 0])
    for x in (-8.5, 9.5):  # round-arch entrances each end (S7)
        B.arch(af[0], af[1], (AX1 - x) / (AX1 - AX0), 1.8, 0.15, 3.9, mat="accent", keystone=True)
    for x in (-4.5, -1.5, 1.5, 4.5):  # infilled segmental windows
        B.arch(af[0], af[1], (AX1 - x) / (AX1 - AX0), 1.3, 1.6, 3.9, mat="trim")
    # fire escape north wall (photo p.5): platforms + diagonal stair, accent iron
    for h in (6.2, 10.4):
        B.box("accent", 5.2, 8.6, YN + 0.15, YN + 1.05, h, h + 0.14)
        B.box("accent", 5.2, 8.6, YN + 0.95, YN + 1.05, h + 0.14, h + 1.05)
    for i in range(9):
        B.box("accent", 8.6 - i * 0.38 - 0.2, 8.6 - i * 0.38 + 0.2,
              YN + 0.2, YN + 1.0, 6.4 + i * 0.46, 6.54 + i * 0.46)
    B.chimney(-12.5, 6.0, 13.8, 15.6, w=0.9)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Masonic Temple", GERS, B,
        [0.42, 0.27, 0.21, 1], [0.30, 0.29, 0.28, 1], [0.14, 0.17, 0.21, 1],
        PARAPET, 17.3,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Brown-brick Tudor/Gothic temple, "
        "full-height gabled entry tower w/ medallion + grouped windows, corner gabled bays w/ "
        "balconets, checkerboard spandrels/parapet, blond parapet, arched entrances, east engaged "
        "tower w/ infilled arch, west arch infill, north 1-story appendage + fire escape. Parapet "
        "14.2m/tower 17.3m from 18ft lodge ceilings + photo proportion; Overture 9.3/15.08 rejected, flagged. "
        "Footprint incl tower protrusion + north strip used as-is. No generator, no photo textures.",
        texture="brick")
