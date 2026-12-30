#!/usr/bin/env python3
"""MANUAL bespoke: House at 22 West Lamme (87001806), Bozeman, 1890.
Read inventory/nomination text + Photos PDF p.1 (caption p.2, looking S),
cache-first. NOT the generic generator.
Evidence: detached two-story single-family brick Second Empire residence,
L-shaped plan, mansard-style front porch on chamfered posts in the ell
formed by an extension to one side of the front, asymmetrical facade,
offset front entrance with transom, 1/1 double-hung windows with segmental
arch lintels and wooden storms, upper windows cut through eave line with
gabled dormer roofs built out from main mansard, pairs of decorative
brackets under overhanging eaves, two central brick chimneys, small frame
addition to rear. Photo p.1 (looking south): projecting west front bay with
paired ground windows and tall gabled dormer above, porch recessed east of
it with door + single window behind, paired windows east of porch on the
main front wall, dark brick, dark mansard, one chimney visible.
Footprint (OSM via Overture): near-rectangle 9.0m E-W x 16.0m N-S, front
north; the L re-entrant is filled by the porch in the footprint, so the
model decomposes it as main block + projecting west front wing + porch in
the NE ell + small frame rear addition, all inside the footprint.
Heights: Overture lidar height 6.5m taken as eave-ish; eave 6.2m, mansard
top 8.8m by photo proportion (flagged as interpretation).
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
 {'gersId':'ae55add7-bc6d-426d-86bd-7498cc1c0b75','version':1,
  'outline':[[-111.0383225,45.6812008],[-111.0384382,45.6811995],[-111.0384349,45.6810544],[-111.0383192,45.6810557],[-111.0383225,45.6812008]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87001806", "ae55add7-bc6d-426d-86bd-7498cc1c0b75"
EAVE, TOP = 6.2, 8.8
# plan: u=x east, v=y north; front v=+8, rear v=-8
def T(u, v): return [u, v]

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts); g = B.g
    def center(u, v): B.c = (u, v)
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        center((u0 + u1) / 2, (v0 + v1) / 2)
        for s in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                  seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(s[0], s[1], h, mat, h0)
    def mansard(u0, u1, v0, v1, inset, bell=True):
        """Steep mansard frustum (2-stage bell) + flat cap over a rectangle."""
        stages = [(EAVE, 0.0), ((EAVE + TOP) / 2, inset * 0.42), (TOP, inset)] \
            if bell else [(EAVE, 0.0), (TOP, inset)]
        for (h0, i0), (h1, i1) in zip(stages, stages[1:]):
            a = [(u0 + i0, v0 + i0), (u1 - i0, v0 + i0), (u1 - i0, v1 - i0), (u0 + i0, v1 - i0)]
            b = [(u0 + i1, v0 + i1), (u1 - i1, v0 + i1), (u1 - i1, v1 - i1), (u0 + i1, v1 - i1)]
            for k in range(4):
                B.roof_quad("roof", (list(a[k]), h0), (list(a[(k + 1) % 4]), h0),
                            (list(b[(k + 1) % 4]), h1), (list(b[k]), h1))
        g.quad("roof", P(T(u0 + inset, v0 + inset), TOP), P(T(u1 - inset, v0 + inset), TOP),
               P(T(u1 - inset, v1 - inset), TOP), P(T(u0 + inset, v1 - inset), TOP),
               u=3, v=3, normal=[0, 1, 0])
    def gabled_dormer(face, t, w=1.15, h0=5.55, h1=7.35):
        """Dormer built out from mansard: face segment + window + gable cap.
        Cheeks/roof approximated with a shallow box proud of the slope."""
        a, b = face
        n, L = B.outward(a, b)
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        yaw = math.atan2(-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
        # body box from eave line back into slope
        g.box("wall", [cx - n[0] * 0.55, (h0 + h1) / 2, -(cy - n[1] * 0.55)],
              [w, h1 - h0, 1.25], yaw=yaw)
        B.arch(a, b, t, w * 0.68, h0 + 0.25, h1 - 0.15)
        # gable cap: two sloped quads + front triangle
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        def pt(s, out, h):
            return [cx + d[0] * s + n[0] * out, cy + d[1] * s + n[1] * out], h
        for sgn in (-1, 1):
            B.roof_quad("roof", pt(sgn * (w / 2 + 0.14), 0.16, h1),
                        pt(sgn * (w / 2 + 0.14), -1.25, h1),
                        pt(0, -1.25, h1 + 0.55), pt(0, 0.16, h1 + 0.55))
        g.triangle("trim", P(pt(-w / 2, 0.1, h1)[0], h1), P(pt(w / 2, 0.1, h1)[0], h1),
                   P(pt(0, 0.1, h1 + 0.5)[0], h1 + 0.5))

    # ---- main block + projecting west front wing ----
    walls(-4.5, 4.5, -6.0, 5.6, EAVE)                 # main block
    walls(-4.5, 0.1, 5.6, 8.0, EAVE)                  # west front extension
    mansard(-4.72, 4.72, -6.22, 5.82, 1.55)           # main mansard, overhang
    mansard(-4.72, 0.32, 5.2, 8.22, 1.3)             # wing mansard merges in
    # eave cornice + paired brackets under overhang (front + sides)
    center(0, 0)
    for s in [seg(-4.5, 8.0, 0.1, 8.0), seg(0.1, 5.6, 4.5, 5.6),
              seg(4.5, 5.6, 4.5, -6.0), seg(-4.5, -6.0, -4.5, 8.0)]:
        B.strip(s[0], s[1], EAVE - 0.28, EAVE, "trim", 0.20)
        n, L = B.outward(s[0], s[1])
        for i in range(int(L / 0.85)):
            B.rect(s[0], s[1], (i + 0.5) / int(L / 0.85), 0.16,
                   EAVE - 0.62, EAVE - 0.28, mat="trim", trim=False, mullions=0)
    B.strip(seg(-4.5, 8.0, 0.1, 8.0)[0], seg(-4.5, 8.0, 0.1, 8.0)[1], 0, 0.5, "trim", 0.06)

    # front: projecting west bay, paired segmental-arch windows (p.1)
    center(-2.2, 6.8)
    wf = seg(-4.5, 8.0, 0.1, 8.0)
    for u in (-3.35, -1.55):
        B.rect(wf[0], wf[1], (u + 4.5) / 4.6, 1.05, 1.05, 3.45, mullions=0)
        B.rect(wf[0], wf[1], (u + 4.5) / 4.6, 1.3, 3.45, 3.68, mat="trim", trim=False, mullions=0)
    gabled_dormer(wf, (-2.45 + 4.5) / 4.6, w=1.55, h0=5.4, h1=7.7)
    # main front wall behind/east of porch: offset door w/ transom, windows
    center(2.3, 2.0)
    mf = seg(0.1, 5.6, 4.5, 5.6)
    B.door(mf[0], mf[1], (1.35 - 0.1) / 4.4, w=1.1, h0=0.35, h1=2.75)
    B.rect(mf[0], mf[1], (3.35 - 0.1) / 4.4, 1.0, 1.05, 3.3, mullions=0)
    # paired windows east of porch are on this wall in p.1 (upper via dormer)
    gabled_dormer(mf, (2.7 - 0.1) / 4.4, w=1.15)
    # east + west side elevations: segmental-arch windows, side dormers
    center(0, 0)
    east = seg(4.5, 5.6, 4.5, -6.0)
    for v in (3.2, 0.2, -3.0):
        t = (5.6 - v) / 11.6
        B.rect(east[0], east[1], t, 1.0, 1.05, 3.35, mullions=0)
        B.rect(east[0], east[1], t, 1.0, 3.85, 5.85, mullions=0)
    gabled_dormer(east, (5.6 - 1.6) / 11.6, w=1.1)
    west = seg(-4.5, -6.0, -4.5, 8.0)
    for v in (6.8, 3.2, 0.2, -3.0):
        t = (v + 6.0) / 14.0
        B.rect(west[0], west[1], t, 1.0, 1.05, 3.35, mullions=0)
        if v < 6:
            B.rect(west[0], west[1], t, 1.0, 3.85, 5.85, mullions=0)
    gabled_dormer(west, (1.6 + 6.0) / 14.0, w=1.1)
    # rear wall of main block
    rear = seg(4.5, -6.0, -4.5, -6.0)
    for u in (3.0, -3.2):
        B.rect(rear[0], rear[1], (4.5 - u) / 9.0, 1.0, 3.85, 5.85, mullions=0)
    B.rect(rear[0], rear[1], (4.5 - 3.0) / 9.0, 1.0, 1.05, 3.35, mullions=0)
    gabled_dormer(rear, 0.5, w=1.1)

    # ---- mansard-style front porch in the NE ell, chamfered posts ----
    center(2.3, 6.8)
    for (u, v) in [(0.45, 7.8), (2.3, 7.8), (4.3, 7.8), (4.3, 6.1)]:
        B.column(u, v, 0.35, 3.45, r=0.14, mat="trim", square=True)
    # porch floor + steps
    g.box("trim", [2.3, 0.18, -6.8], [4.5, 0.36, 2.5])
    
    # porch roof: shallow mansard slab (steep front slope + flat top)
    B.roof_quad("roof", (T(0.0, 8.15), 3.45), (T(4.65, 8.15), 3.45),
                (T(4.4, 7.55), 4.05), (T(0.25, 7.55), 4.05))
    B.roof_quad("roof", (T(4.65, 8.15), 3.45), (T(4.65, 5.5), 3.45),
                (T(4.4, 5.6), 4.05), (T(4.4, 7.55), 4.05))
    g.quad("roof", P(T(0.25, 5.55), 4.05), P(T(4.4, 5.55), 4.05),
           P(T(4.4, 7.55), 4.05), P(T(0.25, 7.55), 4.05), u=3, v=2, normal=[0, 1, 0])
    pf = seg(0.1, 8.0, 4.5, 8.0)
    B.strip(pf[0], pf[1], 3.18, 3.45, "trim", 0.14)   # porch frieze
    B.steps(pf[0], pf[1], (1.35 - 0.1) / 4.4, w=1.7, top=0.35, n=2)

    # ---- small frame rear addition (clapboard-pale trim, shed roof) ----
    walls(-4.5, 1.6, -8.0, -6.0, 3.15, mat="trim")
    center(-1.45, -7.0)
    B.roof_quad("roof", (T(-4.65, -8.15), 3.15), (T(1.75, -8.15), 3.15),
                (T(1.75, -5.9), 3.75), (T(-4.65, -5.9), 3.75))
    ra = seg(1.6, -8.0, -4.5, -8.0)
    B.rect(ra[0], ra[1], 0.35, 1.0, 1.0, 2.5, mullions=0)
    B.door(ra[0], ra[1], 0.72, w=0.95, h0=0.15, h1=2.4, transom=False)
    # two central brick chimneys
    for (u, v) in [(-0.9, 1.2), (1.3, -3.1)]:
        g.box("wall", [u, 8.95, -v], [0.75, 1.9, 0.75])
        g.box("trim", [u, 9.82, -v], [0.92, 0.16, 0.92])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "House at 22 West Lamme", GERS, B,
                [0.42, 0.26, 0.22, 1], [0.25, 0.24, 0.25, 1], [0.14, 0.17, 0.20, 1],
                EAVE, TOP,
                "Manual bespoke from nomination text + Photos p.1 viewed (looking S). "
                "Two-story brick Second Empire, L-plan decomposed inside rectangular "
                "footprint: projecting west front bay, mansard roof with gabled dormers "
                "cut through eave, bracketed eaves, segmental-arch 1/1 windows, "
                "mansard-roofed porch on chamfered posts in NE ell, offset door with "
                "transom, two central brick chimneys, frame rear addition. Eave 6.2m "
                "(Overture lidar 6.5m as eave-ish), mansard top 8.8m by photo "
                "proportion. No generator, no photo textures.",
                texture="brick")
