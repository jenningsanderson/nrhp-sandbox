#!/usr/bin/env python3
"""MANUAL bespoke model: First Baptist Church (87001803), Bozeman.

Sculpted from inventory PHYSICAL DESCRIPTION (.cache-nrhp-text/
87001803.txt) and Photos PDF p.1 viewed from cache (120 S. Grand,
looking NE; caption p.2), NOT the generic generator. No photo textures.
Evidence: 1911 Gothic Revival brick church (Fred Willson), rectangular
plan with projecting square tower at the entry with crenelated parapet,
one-bay asymmetrical facade, one-over-one double-hung windows at
daylight basement level, enormous Gothic arched stained-glass window
in the center with heavy wooden tracery in Gothic/lancet pattern,
fixed rectangular stained-glass windows with brick buttresses between
each set of three windows down the southern and northern elevations,
second double wooden door entrance on the west facade with Gothic arch
transom above, running-bond brick, corbeled water table, gable roof
light grey asphalt shingles, small dormer with stained-glass insets,
large round ventilator on the gable peak, 1958 brick stairway at front,
handicapped ramp to the north doorway of the front facade.
Photo p.1 (looking NE): west gable front with big Gothic window,
crenelated tower at the southwest corner projecting from the front/
south walls, steep nave roof extending east, south elevation window
sets with buttresses.
FOOTPRINT MISMATCH FLAGGED: Overture/OSM plain rectangle 26.3x13.7m
has no tower projection; tower is sculpted proud of the west and
south walls at the SW corner (0.4m), nave rooted in the rectangle.
Heights: eave 6.8m, ridge 11.2m, tower parapet 11.6m / crenellations
12.1m by photo proportion (Overture ML 7.56m ~ eave; generic total
14.17m rejected). Dormer placed on south roof slope near east end and
east-gable window inferred - neither is visible in the single photo.
Plan coords x east, y north (footprint centroid origin).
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'e4d27f99-e4a0-467f-9714-6084cf4f6e37','version':2,
  'outline':[[-111.0399143,45.6774146],[-111.0395767,45.6774177],[-111.039579,45.6775411],[-111.0399165,45.6775381],[-111.0399143,45.6774146]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "87001803", "e4d27f99-e4a0-467f-9714-6084cf4f6e37"
X0, X1, Y0, Y1 = -13.2, 13.2, -6.85, 6.85   # nave rectangle
EAVE, RIDGE, TOWER = 6.8, 11.2, 11.6
WATER = 1.55                                  # corbeled water table / basement top
TX0, TX1, TY0, TY1 = -13.6, -9.4, -7.25, -3.05  # SW tower, proud W+S

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    CTR = [0, 0]
    def quad(mat, a, b, c, d):
        g.quad(mat, P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=5, v=2)
    def gothic(a, b, t, w, h0, h1, ref=CTR, tracery=False):
        """Pointed-arch stained-glass opening with trim surround."""
        def outline(wid, hh0, hh1):
            spring = hh1 - wid * 0.62
            return [(-0.5, hh0), (0.5, hh0), (0.5, spring),
                    (0.30, hh1 - wid * 0.22), (0, hh1),
                    (-0.30, hh1 - wid * 0.22), (-0.5, spring)]
        B.poly_on_face(a, b, t, w + 0.30, outline(w + 0.30, h0 - 0.05, h1 + 0.16),
                       "trim", 0.055, ref=ref)
        B.poly_on_face(a, b, t, w, outline(w, h0, h1), "accent", 0.075, ref=ref)
        n, L = B.outward(a, b, ref=ref)
        if tracery:  # heavy wooden tracery: 3 lancet mullions + circle
            for dt in (-w / 6, w / 6):
                B.rect(a, b, t + dt / L, 0.11, h0, h1 - w * 0.42, "trim", 0.10, ref=ref)
            B.rect(a, b, t, 0.11, h0, h1 - w * 0.18, "trim", 0.10, ref=ref)
            B.disc(a, b, t, w * 0.34, h1 - w * 0.42, "trim", 0.10, ref=ref)
            B.disc(a, b, t, w * 0.25, h1 - w * 0.42, "accent", 0.12, ref=ref)
        else:
            B.rect(a, b, t, 0.07, h0, h1 - w * 0.35, "trim", 0.10, ref=ref)
        B.rect(a, b, t, w + 0.26, h0 - 0.16, h0 - 0.03, "trim", 0.09, ref=ref)

    # ---------- nave walls ----------
    west = ([X0, TY1], [X0, Y1])          # front north of tower
    north = ([X1, Y1], [X0, Y1])
    east = ([X1, Y1], [X1, Y0])
    south = ([TX1, Y0], [X1, Y0])         # south east of tower
    for a, b in (west, north, east, south):
        B.wall(a, b, EAVE, "wall", 0.0, 0.0, ref=CTR)
        B.strip(a, b, 0.0, WATER, "wall", 0.07, ref=CTR)        # basement brick
        B.strip(a, b, WATER - 0.14, WATER + 0.10, "trim", 0.16, ref=CTR)  # water table
        B.strip(a, b, EAVE - 0.32, EAVE, "wall", 0.14, ref=CTR)  # corbelled eave band
    # gable triangles west (front, full width) + east
    g.triangle("wall", P([X0, Y0], EAVE), P([X0, Y1], EAVE), P([X0, 0], RIDGE))
    g.triangle("wall", P([X1, Y1], EAVE), P([X1, Y0], EAVE), P([X1, 0], RIDGE))
    # steep gable roof, light grey shingles, slight overhang
    quad("roof", ([X0 - 0.35, Y0 - 0.35], EAVE), ([X1 + 0.35, Y0 - 0.35], EAVE),
         ([X1 + 0.35, 0], RIDGE + 0.12), ([X0 - 0.35, 0], RIDGE + 0.12))
    quad("roof", ([X1 + 0.35, Y1 + 0.35], EAVE), ([X0 - 0.35, Y1 + 0.35], EAVE),
         ([X0 - 0.35, 0], RIDGE + 0.12), ([X1 + 0.35, 0], RIDGE + 0.12))
    g.box("trim", [0, RIDGE + 0.16, 0], [X1 - X0 + 0.8, 0.14, 0.34])  # ridge cap

    # ---------- SW tower ----------
    tctr = [(TX0 + TX1) / 2, (TY0 + TY1) / 2]
    tw = ([TX0, TY0], [TX0, TY1]); ts = ([TX1, TY0], [TX0, TY0])
    te = ([TX1, TY1], [TX1, TY0]); tn = ([TX0, TY1], [TX1, TY1])
    for a, b in (tw, ts, te, tn):
        B.wall(a, b, TOWER, "wall", 0.0, 0.0, ref=tctr)
        B.strip(a, b, 0.0, WATER, "wall", 0.07, ref=tctr)
        B.strip(a, b, WATER - 0.14, WATER + 0.10, "trim", 0.16, ref=tctr)
        B.strip(a, b, TOWER - 0.55, TOWER - 0.18, "wall", 0.16, ref=tctr)  # corbel table
        B.strip(a, b, TOWER - 0.18, TOWER, "trim", 0.20, ref=tctr)
    g.box("roof", [tctr[0], TOWER - 0.06, -tctr[1]], [TX1 - TX0 - 0.3, 0.12, TY1 - TY0 - 0.3])
    # crenellations (merlons) around tower parapet
    for i in range(5):
        x = TX0 + 0.45 + i * (TX1 - TX0 - 0.9) / 4
        for y in (TY0 + 0.18, TY1 - 0.18):
            g.box("wall", [x, TOWER + 0.25, -y], [0.52, 0.50, 0.36])
    for i in range(5):
        y = TY0 + 0.45 + i * (TY1 - TY0 - 0.9) / 4
        for x in (TX0 + 0.18, TX1 - 0.18):
            g.box("wall", [x, TOWER + 0.25, -y], [0.36, 0.50, 0.52])
    # corner buttresses on tower (diagonal-ish stepped piers, photo)
    for cx, cy in [(TX0, TY0), (TX0, TY1)]:
        g.box("wall", [cx - 0.18, 2.6, -(cy + (0.18 if cy < 0 else -0.18))],
              [0.72, 5.2, 0.72])
        g.box("trim", [cx - 0.18, 5.32, -(cy + (0.18 if cy < 0 else -0.18))],
              [0.84, 0.24, 0.84])
    # tower entry west + tall arched window above; south arched window
    gothic(tw[0], tw[1], 0.5, 1.55, 0.95, 3.85, ref=tctr)
    B.door(tw[0], tw[1], 0.5, w=1.35, h0=0.95, h1=3.05, ref=tctr)
    B.steps(tw[0], tw[1], 0.5, w=2.6, top=0.95, nsteps=5, ref=tctr)  # 1958 brick stair
    gothic(tw[0], tw[1], 0.5, 1.25, 6.1, 9.6, ref=tctr, tracery=True)
    gothic(ts[0], ts[1], 0.5, 1.25, 6.1, 9.6, ref=tctr, tracery=True)
    B.window(tw[0], tw[1], 0.5, 0.8, 0.35, 1.25, ref=tctr)   # basement 1/1
    B.window(ts[0], ts[1], 0.5, 0.8, 0.35, 1.25, ref=tctr)

    # ---------- west front: enormous Gothic window + north door ----------
    # window centered north of tower (asymmetrical one-bay facade)
    gothic(west[0], west[1], 0.42, 3.3, 2.35, 8.75, tracery=True)
    B.disc(west[0], west[1], 0.42, 0.95, 9.85, "accent", 0.09, ref=CTR)  # round ventilator
    B.disc(west[0], west[1], 0.42, 1.15, 9.85, "trim", 0.07, ref=CTR)
    # second double door, north part of west facade, Gothic transom
    gothic(west[0], west[1], 0.87, 1.6, 2.95, 4.35)
    B.door(west[0], west[1], 0.87, w=1.45, h0=0.95, h1=2.95, ref=CTR)
    B.steps(west[0], west[1], 0.87, w=2.2, top=0.95, nsteps=5, ref=CTR)
    # handicapped ramp to north doorway (simplified slab along front)
    g.box("trim", [X0 - 0.70, 0.48, -(Y1 - 0.75)], [1.25, 0.96, 1.6])
    g.box("trim", [X0 - 0.70, 0.24, -(Y1 + 0.55)], [1.25, 0.48, 1.2])
    # basement 1/1 windows on front
    for t in (0.18, 0.42, 0.66):
        B.window(west[0], west[1], t, 0.85, 0.35, 1.25, ref=CTR)

    # ---------- north + south elevations: sets of three + buttresses ----------
    def side(edge, x_from, x_to, ref=CTR):
        a, b = edge
        L = abs(x_to - x_from)
        for cx in (-4.2, 2.6, 9.4):     # three sets of three lancets
            for dx in (-1.15, 0.0, 1.15):
                t = (cx + dx - x_from) / (x_to - x_from)
                if 0.02 < t < 0.98:
                    gothic(a, b, t, 0.78, 2.65, 6.05, ref=ref)
            B.window(a, b, (cx - x_from) / (x_to - x_from), 0.85, 0.35, 1.25, ref=ref)
        for cx in (-7.6, -0.8, 6.0, 12.55):  # brick buttresses between sets
            t = (cx - x_from) / (x_to - x_from)
            if not (0.01 < t < 0.99):
                continue
            n, _ = B.outward(a, b, ref=ref)
            px = a[0] + (b[0] - a[0]) * t + n[0] * 0.30
            py = a[1] + (b[1] - a[1]) * t + n[1] * 0.30
            g.box("wall", [px, 2.45, -py], [0.78, 4.9, 0.62])
            g.box("wall", [px, 5.02, -py], [0.90, 0.24, 0.74])   # sloped cap simplified
            g.box("wall", [px, 5.55, -py], [0.62, 0.85, 0.48])
    side(south, TX1, X1)
    side(north, X1, X0)

    # ---------- east gable (inferred) + small dormer ----------
    gothic(east[0], east[1], 0.5, 2.2, 2.6, 7.6, tracery=True)
    B.window(east[0], east[1], 0.5, 0.85, 0.35, 1.25, ref=CTR)
    # small dormer with stained-glass insets, south roof slope (inferred side)
    dx, dy = 7.5, -4.95
    g.box("wall", [dx, 8.05, -dy], [1.55, 2.1, 1.35])
    quad("roof", ([dx - 0.95, dy - 0.82], 9.05), ([dx + 0.95, dy - 0.82], 9.05),
         ([dx + 0.95, dy], 9.85), ([dx - 0.95, dy], 9.85))
    quad("roof", ([dx + 0.95, dy + 0.82], 9.05), ([dx - 0.95, dy + 0.82], 9.05),
         ([dx - 0.95, dy], 9.85), ([dx + 0.95, dy], 9.85))
    da, db = [dx - 0.77, dy - 0.68], [dx + 0.77, dy - 0.68]
    gothic(da, db, 0.5, 0.82, 7.45, 8.90, ref=[dx, 0])
    return B

def main():
    B = build()
    write_model(REF, "First Baptist Church", GERS, B,
                [0.48, 0.30, 0.24, 1],   # running-bond brick
                [0.52, 0.52, 0.50, 1],   # light grey asphalt shingles
                [0.20, 0.26, 0.34, 1],   # stained glass
                EAVE, TOWER + 0.5,
                "Manual model from inventory physical description + Photos PDF p.1 "
                "(looking NE); eave 6.8m, ridge 11.2m, crenelated SW tower 12.1m "
                "by photo proportion (Overture ML 7.56m). FOOTPRINT MISMATCH: "
                "plain 26.3x13.7m rectangle, tower built proud at SW corner. "
                "No generic generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()
