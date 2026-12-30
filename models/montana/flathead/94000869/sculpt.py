#!/usr/bin/env python3
"""MANUAL bespoke model: Alexander and Busey Houses (94000869), Kalispell.

Sculpted from nomination Section 7 (.cache-nrhp-text/94000869.txt)
and Photos PDF pp.1,3,5,7,9,11,13 viewed (15 = rear garage,
excluded), NOT the generic generator. No photo textures.
Evidence: mirror-image Queen Anne pattern-book houses c.1905, 106
(Busey, north lot) and 112 (Alexander) Fifth Ave W. Hipped roof,
gabled wall dormers north+south, shed dormer west/rear, front-gabled
wing with canted sides, wrap-around porch with pedimented entry and
turned supports/scrollwork, clapboard + decorative shingles in
dormers/gable, exposed rafter tails, 1/1 double-hung windows,
projecting bay window (Alexander south / Busey north), 2nd floor
flares slightly. Alexander porch reduced since 1956, railing
removed, picture window in front wing (photos pp.3,5,7); Busey
full-width porch with turned rails, wide vinyl siding (p.13).
FOOTPRINT MISMATCH FLAGGED: single Overture/OSM rectangle
23.15x9.32m, low-confidence provisional join, cannot be either house
alone. Model sculpts BOTH mirror houses side by side along the
footprint long axis (front on long south edge); street orientation
and which end is 106 vs 112 are inferred, join needs review.
Heights from stories/photos: eave 6.3m, ridge 8.9m (Overture
height 4.03m conflicts with 2 stories, not used).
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
 {'gersId':'8c7eb205-c7a0-4d40-b872-a47d8c34c49c','version':2,
  'outline':[[-114.32043,48.196855],[-114.320734,48.196808],[-114.320705,48.196726],[-114.320401,48.196773],[-114.32043,48.196855]]},
]
footprints.use(FOOTPRINTS)
import manual_lib

REF, GERS = "94000869", "8c7eb205-c7a0-4d40-b872-a47d8c34c49c"
EAVE, RIDGE = 6.3, 8.9
TH = math.radians(13.0)          # footprint long-axis angle
U = [math.cos(TH), math.sin(TH)]     # along street (local +u)
V = [-math.sin(TH), math.cos(TH)]    # local +v = rear/north-ish
def R(p): return [p[0] * U[0] + p[1] * V[0], p[0] * U[1] + p[1] * V[1]]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(a, b): return R(a), R(b)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(R(a[0]), a[1]), P(R(b[0]), b[1]), P(R(c[0]), c[1]), P(R(d[0]), d[1]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(R(a[0]), a[1]), P(R(b[0]), b[1]), P(R(c[0]), c[1]))
    def box(mat, cu, cv, su, sv, h0, h1):
        c = R([cu, cv]); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [su, h1 - h0, sv], yaw=-TH)
    def balustrade(a, b, hbase, ref):
        aa, bb = seg(a, b)
        B.strip(aa, bb, hbase + 0.78, hbase + 0.9, "trim", 0.04, ref=R(ref))
        count = max(3, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 0.3))
        for i in range(count):
            B.rect(aa, bb, (i + 0.5) / count, 0.07, hbase + 0.08, hbase + 0.78, "trim", 0.04, ref=R(ref))

    def house(cu, wing, full_porch, gable_mat, label):
        """wing=+1 front-gabled wing on +u side (Alexander), -1 Busey."""
        x0, x1 = cu - 5.0, cu + 5.0
        y0, y1 = -2.7, 4.55           # body front/rear
        ref = [cu, 0.9]
        # body walls + foundation + 2nd-floor flare band
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            aa, bb = seg(a, b)
            B.wall(aa, bb, EAVE, "wall", 0.0, 0.0, ref=R(ref))
            B.strip(aa, bb, 0.0, 0.65, "roof", 0.05, ref=R(ref))
            B.strip(aa, bb, 3.5, 3.82, "wall", 0.14, ref=R(ref))   # flare
            B.strip(aa, bb, EAVE - 0.28, EAVE, "trim", 0.22, ref=R(ref))  # eave/rafter band
        # hipped main roof, ridge along u
        ry, rx0, rx1 = 0.95, x0 + 2.3, x1 - 2.3
        wcx0 = cu + wing * 2.55
        for sx0, sx1 in [(x0 - .35, wcx0 - 2.75), (wcx0 + 2.75, x1 + .35)]:
            if sx1 - sx0 > 0.4:
                quad("roof", ([sx0, y0 - .35], EAVE), ([sx1, y0 - .35], EAVE),
                     ([sx1, ry], 8.65), ([sx0, ry], 8.65))
        quad("roof", ([x1 + .35, y1 + .35], EAVE), ([x0 - .35, y1 + .35], EAVE),
             ([rx0, ry], 8.65), ([rx1, ry], 8.65))
        tri("roof", ([x1 + .35, y0 - .35], EAVE), ([x1 + .35, y1 + .35], EAVE), ([rx1, ry], 8.65))
        tri("roof", ([x0 - .35, y1 + .35], EAVE), ([x0 - .35, y0 - .35], EAVE), ([rx0, ry], 8.65))
        # front-gabled wing: gable face + roof planes back into hip
        wcx = cu + wing * 2.55
        wx0, wx1 = wcx - 2.45, wcx + 2.45
        tri(gable_mat, ([wx0, y0 - 0.02], EAVE - 0.55), ([wx1, y0 - 0.02], EAVE - 0.55),
            ([wcx, y0 - 0.02], RIDGE))
        quad("roof", ([wx1 + .3, y0 - .4], EAVE), ([wx1 + .3, 1.5], EAVE),
             ([wcx, 1.5], RIDGE), ([wcx, y0 - .4], RIDGE))
        quad("roof", ([wx0 - .3, 1.5], EAVE), ([wx0 - .3, y0 - .4], EAVE),
             ([wcx, y0 - .4], RIDGE), ([wcx, 1.5], RIDGE))
        # canted wing sides (1st floor chamfer strips)
        for sx in (wx0, wx1):
            aa, bb = seg([sx, y0], [sx + (0.55 if sx == wx0 else -0.55), y0 - 0.02])
            B.wall(aa, bb, 3.5, "wall", 0.65, 0.10, ref=R(ref))
        front = seg([x0, y0], [x1, y0])
        # paired windows in gable + picture window below (wing)
        for s in (-0.55, 0.55):
            t = (wcx + s - x0) / 10.0
            B.window(front[0], front[1], t, 0.85, 4.35, 5.95, ref=R(ref))
        B.window(front[0], front[1], (wcx - x0) / 10.0, 1.9, 1.25, 2.95, ref=R(ref), mullions=1)
        # door side: door + narrow window, 2nd window above porch
        dcx = cu - wing * 2.9
        B.door(front[0], front[1], (dcx - x0) / 10.0, w=1.0, h0=0.85, h1=3.05, ref=R(ref))
        B.window(front[0], front[1], (dcx + wing * 1.35 - x0) / 10.0, 0.7, 1.35, 2.95, ref=R(ref))
        B.window(front[0], front[1], (dcx - x0) / 10.0, 0.9, 4.35, 5.95, ref=R(ref))
        # rear windows + shed dormer (photo p.11)
        rear = seg([x1, y1], [x0, y1])
        for t in (0.22, 0.5, 0.78):
            B.window(rear[0], rear[1], t, 0.9, 1.35, 2.95, ref=R(ref))
            B.window(rear[0], rear[1], t, 0.9, 4.35, 5.95, ref=R(ref))
        # shed dormer on rear slope
        da, db = [cu - 1.6, y1 - 1.15], [cu + 1.6, y1 - 1.15]
        aa, bb = seg(da, db)
        B.wall(aa, bb, 7.85, "wall", 6.55, 0.0, ref=R(ref))
        quad("roof", (da, 7.85), (db, 7.85), ([cu + 1.6, y1 - 3.1], 8.35), ([cu - 1.6, y1 - 3.1], 8.35))
        for t in (0.3, 0.7):
            B.window(aa, bb, t, 0.85, 6.75, 7.7, ref=R(ref))
        # side windows + gabled wall dormers + bay on outer side
        for side in (-1, 1):
            sx = x1 if side > 0 else x0
            a, b = ([sx, y0], [sx, y1]) if side > 0 else ([sx, y1], [sx, y0])
            aa, bb = seg(a, b)
            for t in (0.24, 0.76):
                B.window(aa, bb, t, 0.9, 4.35, 5.95, ref=R(ref))
            B.window(aa, bb, 0.24, 0.9, 1.35, 2.95, ref=R(ref))
            # gabled wall dormer centered on side
            t = 0.55
            cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            # front face of dormer offset outward in u
            fa = [sx + side * 0.15, cy - 0.85]; fb = [sx + side * 0.15, cy + 0.85]
            aa2, bb2 = seg(fa, fb)
            B.wall(aa2, bb2, 7.3, "wall", 5.9, 0.0, ref=R(ref))
            tri(gable_mat, (fa, 7.3), (fb, 7.3), ([sx + side * 0.15, cy], 7.95))
            quad("roof", (fa, 7.3), ([sx + side * 0.15, cy], 7.95),
                 ([sx - side * 1.9, cy], 8.2), ([sx - side * 1.9, cy - 0.85], 7.55))
            quad("roof", ([sx + side * 0.15, cy], 7.95), (fb, 7.3),
                 ([sx - side * 1.9, cy + 0.85], 7.55), ([sx - side * 1.9, cy], 8.2))
            B.window(aa2, bb2, 0.5, 0.8, 6.15, 7.15, ref=R(ref))
        # projecting bay window, outer side, 1st floor with hip cap
        oside = 1 if cu > 0 else -1
        sx = x1 if oside > 0 else x0
        bx = sx + oside * 0.55
        for a, b in [([sx, -1.15], [bx, -0.55]), ([bx, -0.55], [bx, 1.15]), ([bx, 1.15], [sx, 1.75])]:
            aa, bb = seg(a, b)
            B.wall(aa, bb, 3.45, "wall", 0.65, 0.0, ref=R(ref))
            B.window(aa, bb, 0.5, 0.95, 1.3, 2.95, ref=R(ref))
        quad("roof", ([sx, -1.3], 3.45), ([bx + oside * .15, -0.65], 3.45),
             ([bx + oside * .15, 1.25], 3.45), ([sx, 1.9], 3.45))
        box("roof", (sx + bx) / 2, 0.3, 0.85, 3.1, 3.45, 3.72)
        # chimney near rear ridge
        box("wall", cu - wing * 1.2, 2.6, 0.7, 0.7, 7.4, 9.35)
        box("trim", cu - wing * 1.2, 2.6, 0.9, 0.9, 9.35, 9.5)
        # ---- porch
        py = -4.55
        if full_porch:
            px0, px1 = x0 + 0.15, x1 - 0.15
        else:  # Alexander reduced porch, door side only
            px0, px1 = (x0 + 0.15, cu + 0.4) if wing > 0 else (cu - 0.4, x1 - 0.15)
        pcx = (px0 + px1) / 2
        box("trim", pcx, (py + y0) / 2, px1 - px0, y0 - py, 0.55, 0.72)  # porch floor
        # pedimented gable porch roof over entry portion
        ex0, ex1 = dcx - 2.35, dcx + 2.35
        tri(gable_mat, ([ex0, py - 0.1], 3.55), ([ex1, py - 0.1], 3.55), ([dcx, py - 0.1], 4.95))
        quad("roof", ([ex1 + .25, py - .3], 3.55), ([ex1 + .25, y0 + .3], 3.55),
             ([dcx, y0 + .3], 4.75), ([dcx, py - .3], 4.75))
        quad("roof", ([ex0 - .25, y0 + .3], 3.55), ([ex0 - .25, py - .3], 3.55),
             ([dcx, py - .3], 4.75), ([dcx, y0 + .3], 4.75))
        if full_porch:  # shed/hip porch roof over remaining front + wrap side
            rx0, rx1 = (px0, ex0) if wing < 0 else (ex1, px1)
            # Busey wing=-1, door +u side, remaining porch is -u portion
            if rx1 - rx0 > 0.6:
                quad("roof", ([rx0 - .2, py - .25], 3.5), ([rx1 + .2, py - .25], 3.5),
                     ([rx1 + .2, y0 + .25], 3.95), ([rx0 - .2, y0 + .25], 3.95))
        for x in [px0 + 0.25, dcx - 1.95, dcx + 1.95, px1 - 0.25]:
            if px0 <= x <= px1:
                B.column(R([x, py + 0.22]), 0.09, 0.72, 3.5)  # turned supports
                box("trim", x, py + 0.22, 0.34, 0.34, 3.28, 3.5)
        if full_porch:
            balustrade([px0 + 0.1, py + 0.18], [dcx - 1.0, py + 0.18], 0.72, ref)
            balustrade([dcx + 1.0, py + 0.18], [px1 - 0.1, py + 0.18], 0.72, ref)
        aa, bb = seg([x0, py], [x1, py])
        B.steps(aa, bb, (dcx - x0) / 10.0, w=1.7, top=0.72, nsteps=4, ref=R(ref))

    house(-5.85, wing=-1, full_porch=True, gable_mat="wall", label="Busey 106")
    house(5.85, wing=+1, full_porch=False, gable_mat="roof", label="Alexander 112")
    return B

def main():
    B = build()
    result = manual_lib.write_model(
        REF, "Alexander and Busey Houses", GERS, B,
        [0.89, 0.86, 0.79, 1], [0.30, 0.26, 0.23, 1], [0.17, 0.20, 0.24, 1],
        EAVE, RIDGE,
        "Manual model of BOTH mirror houses from nomination Section 7 + Photos PDF pp.1,3,5,7,9,11,13; eave 6.3m ridge 8.9m by stories/photos (Overture 4.03m conflicts). Single 23.15x9.32m footprint is a flagged mismatch/low-confidence join. No generic generator, no photo textures.",
        texture="clapboard")
    print(result)

if __name__ == "__main__":
    main()
