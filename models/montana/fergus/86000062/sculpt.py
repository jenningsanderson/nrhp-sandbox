#!/usr/bin/env python3
"""MANUAL bespoke: House at 618 West Janeaux (86000062), Lewistown, c.1900.
Read inventory/nomination text + Photos PDF p.1 (caption p.2, Fall 1983),
cache-first. NOT the generic generator.
Evidence: modest L-shaped cut stone residence, hip roof on southwest leg,
intersecting gable roof on southeast leg, wood frame enclosed porch with
shed roof tucked into re-entrant corner of the L, grey composition shingles,
flat narrow wood fascia, main windows wood double-hung 1/1 with wood storms,
porch double-hung 6/6, shed dormer projects from southwest hip, two brick
chimneys near center, clay tile shed addition at back, rubble stone walls
with raised geometric mortar joints, sandstone infill of doorway on
southeast elevation. Photo p.1: enclosed multi-light porch center-left with
screen door, stone gable wing right with one large window, hip leg behind
porch at left, two small chimneys, raised lot with steps (not modeled).
Footprint (OSM via Overture, u=NE 45deg / v=NW 45deg): rectangle
u[-4.47,4.47] v[-4.99,4.99] -- the L re-entrant is filled in the footprint;
model decomposes it as SE gable wing (NE portion in plan), SW hip leg set
back at NW, enclosed porch in the re-entrant at SE, clay-tile rear strip,
all inside the footprint (flagged; join confidence low/provisional).
HEIGHT FLAG: Overture ML 5.81m is plausibly the gable peak, not an eave;
one-story eave 3.1m / gable 5.4m set by photo proportion.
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
 {'gersId':'c9084bf9-e6a3-4c4e-91d5-40b890476409','version':2,
  'outline':[[-109.4292201,47.0624806],[-109.4293084,47.0625441],[-109.4293921,47.0624901],[-109.4293038,47.0624266],[-109.4292201,47.0624806]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86000062", "c9084bf9-e6a3-4c4e-91d5-40b890476409"
TH = math.radians(45)
EU = (math.cos(TH), math.sin(TH)); EV = (-math.sin(TH), math.cos(TH))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
EAVE, TOP = 3.1, 5.4

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts); g = B.g
    def center(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def uvbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=-TH)
    def walls(u0, u1, v0, v1, h, mat="wall"):
        center((u0 + u1) / 2, (v0 + v1) / 2)
        for s in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                  seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(s[0], s[1], h, mat)
    def fascia(u0, u1, v0, v1, h):
        center((u0 + u1) / 2, (v0 + v1) / 2)
        for s in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                  seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.strip(s[0], s[1], h - 0.18, h, "trim", 0.16)

    # ---- southeast gable leg: stone, gable end to street (SE), ridge NW ----
    walls(0.8, 4.47, -4.99, 2.6, EAVE)
    fascia(0.8, 4.47, -4.99, 2.6, EAVE)
    center(2.63, -1.2)
    # gable roof, overhang; stone gable triangles front/back
    B.roof_quad("roof", (T(4.75, -5.3), EAVE), (T(4.75, 2.9), EAVE),
                (T(2.63, 2.9), TOP), (T(2.63, -5.3), TOP))
    B.roof_quad("roof", (T(0.52, 2.9), EAVE), (T(0.52, -5.3), EAVE),
                (T(2.63, -5.3), TOP), (T(2.63, 2.9), TOP))
    for v in (-4.99, 2.6):
        g.triangle("wall", P(T(0.8, v), EAVE), P(T(4.47, v), EAVE), P(T(2.63, v), TOP))
    gf = seg(0.8, -4.99, 4.47, -4.99)
    # large window on gable front (sandstone-infilled doorway elevation, p.1)
    B.rect(gf[0], gf[1], 0.5, 1.45, 0.85, 2.75, mullions=1)
    B.rect(gf[0], gf[1], 0.5, 0.7, 3.65, 4.55, mullions=0)      # gable window
    ne = seg(4.47, -4.99, 4.47, 2.6)
    for v in (-2.8, 0.4):
        B.rect(ne[0], ne[1], (v + 4.99) / 7.59, 1.0, 1.0, 2.65, mullions=0)

    # ---- southwest hip leg: stone, set back, hip roof, shed dormer ----
    walls(-4.47, 0.8, -2.2, 3.8, EAVE)
    fascia(-4.47, 0.8, -2.2, 3.8, EAVE)
    center(-1.83, 0.8)
    # hip roof over rectangle, ridge along v
    u0, u1, v0, v1, top, over = -4.75, 1.08, -2.48, 4.08, 4.55, 0.28
    ru, rv0, rv1 = -1.83, -0.2, 1.8
    B.roof_quad("roof", (T(u1, v0), EAVE), (T(u1, v1), EAVE), (T(ru, rv1), top), (T(ru, rv0), top))
    B.roof_quad("roof", (T(u0, v1), EAVE), (T(u0, v0), EAVE), (T(ru, rv0), top), (T(ru, rv1), top))
    g.triangle("roof", P(T(u0, v1), EAVE), P(T(u1, v1), EAVE), P(T(ru, rv1), top))
    g.triangle("roof", P(T(u1, v0), EAVE), P(T(u0, v0), EAVE), P(T(ru, rv0), top))
    # shed dormer projecting from southwest hip slope
    center(-1.83, 0.8)
    df = seg(-4.47, 2.6, -4.47, 0.4)   # SW face segment, dormer front proud
    B.wall(T(-4.2, 1.4), T(-4.2, -0.8), 4.05, "wall", 3.3, 0.0)
    sdf = seg(-4.2, 1.4, -4.2, -0.8)
    for t in (0.3, 0.7):
        B.rect(sdf[0], sdf[1], t, 0.85, 3.42, 3.95, mullions=0)
    for vv in (-0.8, 1.4):
        g.triangle("wall", P(T(-4.2, vv), 3.3), P(T(-3.0, vv), 4.35), P(T(-4.2, vv), 4.05))
    B.roof_quad("roof", (T(-4.35, -0.9), 4.12), (T(-4.35, 1.5), 4.12),
                (T(-3.0, 1.5), 4.42), (T(-3.0, -0.9), 4.42))
    # hip leg windows: SW side, front wall west of porch, NW rear
    sw = seg(-4.47, 3.8, -4.47, -2.2)
    for v in (-1.2, 3.1):
        B.rect(sw[0], sw[1], (3.8 - v) / 6.0, 1.0, 1.0, 2.65, mullions=0)
    hf = seg(-4.47, -2.2, 0.8, -2.2)
    B.rect(hf[0], hf[1], (-3.55 + 4.47) / 5.27, 1.0, 1.0, 2.65, mullions=0)
    hr = seg(0.8, 3.8, -4.47, 3.8)
    B.rect(hr[0], hr[1], 0.55, 1.0, 1.0, 2.65, mullions=0)

    # ---- enclosed wood-frame porch in the re-entrant corner, shed roof ----
    walls(-2.4, 0.8, -4.99, -2.2, 2.95, mat="accent")
    center(-0.8, -3.6)
    B.roof_quad("roof", (T(-2.6, -5.25), 2.95), (T(1.0, -5.25), 2.95),
                (T(1.0, -2.0), 3.55), (T(-2.6, -2.0), 3.55))
    pf = seg(-2.4, -4.99, 0.8, -4.99)
    def tpf(u): return (u + 2.4) / 3.2
    # multi-light 6/6 porch windows + screen door at right (p.1)
    for u in (-1.75, -0.65):
        B.rect(pf[0], pf[1], tpf(u), 0.95, 0.95, 2.65, mullions=2)
    B.rect(pf[0], pf[1], tpf(0.3), 0.95, 0.25, 2.6, mat="trim", mullions=0)
    for u in (-2.35, -1.2, -0.1, 0.75):   # wood frame posts
        B.rect(pf[0], pf[1], tpf(u), 0.16, 0.25, 2.95, mat="trim",
               trim=False, mullions=0)
    B.strip(pf[0], pf[1], 0.25, 0.85, "accent", 0.08)   # solid porch base panel
    pw = seg(-2.4, -2.2, -2.4, -4.99)
    B.rect(pw[0], pw[1], 0.5, 1.15, 0.95, 2.65, mullions=2)
    B.steps(pf[0], pf[1], tpf(0.3), w=1.5, top=0.3, n=2)

    # ---- clay tile shed addition at back (NW strip, inside footprint) ----
    walls(-3.6, 0.8, 3.8, 4.99, 2.65, mat="trim")
    center(-1.4, 4.4)
    B.roof_quad("accent", (T(-3.8, 5.2), 2.65), (T(1.0, 5.2), 2.65),
                (T(1.0, 3.65), 3.15), (T(-3.8, 3.65), 3.15))
    ar = seg(0.8, 4.99, -3.6, 4.99)
    B.rect(ar[0], ar[1], 0.45, 0.9, 0.95, 2.3, mullions=0)
    # infill gap NE of hip leg / behind gable wing: low stone rear wall
    walls(0.8, 4.47, 2.6, 4.99, 2.9)
    B.roof_quad("roof", (T(0.6, 5.2), 2.9), (T(4.67, 5.2), 2.9),
                (T(4.67, 2.45), 3.45), (T(0.6, 2.45), 3.45))
    center(2.63, 3.8)
    rr = seg(4.47, 4.99, 0.8, 4.99)
    B.rect(rr[0], rr[1], 0.5, 1.0, 1.0, 2.55, mullions=0)
    # two brick chimneys near center (p.1)
    for (u, v, h1) in [(0.1, 0.9, 5.5), (2.35, -0.6, 5.75)]:
        uvbox("wall", u - 0.38, u + 0.38, v - 0.38, v + 0.38, 4.0, h1)
        uvbox("trim", u - 0.42, u + 0.42, v - 0.42, v + 0.42, h1 - 0.14, h1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "House at 618 West Janeaux", GERS, B,
                [0.72, 0.64, 0.51, 1], [0.42, 0.42, 0.42, 1], [0.20, 0.17, 0.14, 1],
                EAVE, TOP,
                "Manual bespoke from nomination text + Photos p.1 viewed. L-shaped cut "
                "stone/sandstone residence decomposed inside rectangular footprint: SE "
                "intersecting gable leg with large front window, SW hip leg with shed "
                "dormer, wood-frame enclosed 6/6 porch with shed roof in re-entrant "
                "corner, clay-tile rear shed strip, two central brick chimneys, grey "
                "composition shingles. Eave 3.1m/gable 5.4m by photo proportion; "
                "Overture ML 5.81m treated as peak-ish, not eave (flagged). "
                "No generator, no photo textures.",
                texture="stone")
