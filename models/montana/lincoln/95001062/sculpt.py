#!/usr/bin/env python3
"""MANUAL bespoke model: Farmers and Merchants State Bank (95001062), Eureka.

Sculpted from nomination Section 7 (.cache-nrhp-text/95001062.txt) and
Photos PDF pp.1,3,5,7,9 viewed from cache (east, east+south, north,
west, front detail), NOT the generic generator. No photo textures.
Evidence: two-story common-bond red brick Western Commercial, step-
parapet roof, east primary facade symmetrically organized around a
wide central round arch (four-panel storefront + sidelights, square
stained-glass pieces on point in transom) flanked by two narrow arched
doorways with rounded transoms, granite pilaster bases and steps,
two broad upper windows, inset cornice panels ("19 BANK 07" in photo);
north facade large round arches (four-panel + rounded transom) on
first story, a pair of smaller arches at rear (door + 1/1 window),
individual upper windows, brick dentil course between stories, brick
pilasters, continuous coursed brickwork around first-floor openings;
south planar wall, one small square casement near center upper,
abutting single-story building; west upper open pole porch (1985,
shed corrugated-metal roof 1990) across upper story, flat brick
arches over 1/1 windows, gable-roofed clapboard vestibule at first-
floor door, panel door at center opening onto porch.
FOOTPRINT MISMATCH FLAGGED: Overture/OSM polygon is an L merging the
bank (north strip, local u -5.7..9.9 east-west depth 15.6m, v 2.3..9.65
front width 7.35m) with the abutting single-story commercial building
to the south (u -10.4..7.6, v -9..2.3). Only the bank is sculpted;
the southern footprint area is left empty. Local frame: u east-ish
(bearing ~81deg), v north-ish (bearing ~-10deg), matching footprint
edges. Heights: Overture ML 5.69m is below two stories + parapet and
is rejected; dentil course 3.7m, parapet 8.5m front stepping down to
7.7m at rear, by photo proportion against the 7.35m front width.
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
 {'gersId':'8a4f6778-d6f0-4d69-948b-69e9fba62f4c','version':2,
  'outline':[[-115.053459,48.880689],[-115.053669,48.880666],[-115.05365,48.880591],[-115.053714,48.880584],[-115.053691,48.880493],[-115.053448,48.880519],[-115.053474,48.88062],[-115.053442,48.880624],[-115.053459,48.880689]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "95001062", "8a4f6778-d6f0-4d69-948b-69e9fba62f4c"
# local frame from footprint edges: u = depth west->east, v = south->north
U = (0.987, 0.163); V = (-0.170, 0.985)
def T(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
YAW = math.atan2(-U[1], U[0])
# bank rectangle (north strip of merged footprint)
U0, U1, V0, V1 = -5.68, 9.93, 2.30, 9.65
CTR = T((U0 + U1) / 2, (V0 + V1) / 2)
EAVE, PARAPET = 7.55, 8.5

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def quad(mat, a, b, c, d):  # (u,v,h) corners
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def box(mat, uc, vc, du, dv, h0, h1):
        c = T(uc, vc)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [du, h1 - h0, dv], yaw=YAW)

    # main brick mass: four walls to eave, stone foundation band
    edges = {"east": seg(U1, V0, U1, V1), "north": seg(U1, V1, U0, V1),
             "west": seg(U0, V1, U0, V0), "south": seg(U0, V0, U1, V0)}
    for a, b in edges.values():
        B.wall(a, b, EAVE, "wall", 0.0, 0.0, ref=CTR)
        B.strip(a, b, 0.0, 0.55, "roof", 0.05, ref=CTR)       # stone foundation
        B.strip(a, b, 3.55, 3.85, "wall", 0.14, ref=CTR)      # dentil course band
        B.strip(a, b, 3.85, 3.95, "trim", 0.10, ref=CTR)  # string course above dentils
    # flat asphalt roof behind parapet
    quad("roof", (U0 + .2, V0 + .2, EAVE - .05), (U1 - .2, V0 + .2, EAVE - .05),
         (U1 - .2, V1 - .2, EAVE - .05), (U0 + .2, V1 - .2, EAVE - .05))
    # solid parapet rim (thickness visible from above)
    box("wall", U1 - 0.17, (V0 + V1) / 2, 0.36, V1 - V0, EAVE, PARAPET)
    box("wall", U0 + 0.17, (V0 + V1) / 2, 0.36, V1 - V0, EAVE, 7.72)
    for vc in (V1 - 0.17, V0 + 0.17):
        box("wall", U1 - 2.65, vc, 5.3, 0.36, EAVE, PARAPET)
        box("wall", (U0 + U1) / 2 + 0.1, vc, 5.2, 0.36, EAVE, 8.05)
        box("wall", U0 + 2.55, vc, 5.1, 0.36, EAVE, 7.72)
    # step parapet: high at east front, stepping down toward west rear
    a, b = edges["east"]
    B.strip(a, b, EAVE, PARAPET, "wall", 0.10, ref=CTR)
    B.strip(a, b, PARAPET - .16, PARAPET, "trim", 0.18, ref=CTR)  # cornice cap
    for t, w in [(0.16, 0.85), (0.5, 1.5), (0.84, 0.85)]:          # inset panels 19/BANK/07
        B.rect(a, b, t, w, 7.78, 8.22, "trim", 0.13, ref=CTR)
        B.rect(a, b, t, w - .18, 7.86, 8.14, "wall", 0.16, ref=CTR)
    for name in ("north", "south"):
        a, b = edges[name]
        # three steps along depth (east high -> west low); t measured a->b
        steps = [(0.0, 0.34, PARAPET), (0.34, 0.67, 8.05), (0.67, 1.0, 7.72)]
        if name == "south":
            steps = [(0.0, 0.33, 7.72), (0.33, 0.66, 8.05), (0.66, 1.0, PARAPET)]
        n, L = B.outward(a, b, ref=CTR)
        for t0, t1, h in steps:
            pa = [a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0]
            pb = [a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1]
            B.strip(pa, pb, EAVE, h, "wall", 0.10, ref=CTR)
            B.strip(pa, pb, h - .14, h, "trim", 0.17, ref=CTR)
            # inset cornice panels on the high step
            if h == PARAPET:
                B.rect(pa, pb, 0.5, 1.6, 7.82, 8.2, "trim", 0.13, ref=CTR)
    a, b = edges["west"]
    B.strip(a, b, EAVE, 7.72, "wall", 0.10, ref=CTR)
    B.strip(a, b, 7.58, 7.72, "trim", 0.17, ref=CTR)

    # corner / bay pilasters with granite bases (east + north)
    def pilaster(edge, t, h1=EAVE):
        a, b = edge
        B.rect(a, b, t, 0.50, 0.55, h1, "wall", 0.15, ref=CTR)
        B.rect(a, b, t, 0.66, h1 - 0.30, h1, "trim", 0.17, ref=CTR)
        B.rect(a, b, t, 0.72, 0.0, 0.55, "roof", 0.19, ref=CTR)  # granite base
    for t in (0.045, 0.30, 0.70, 0.955):
        pilaster(edges["east"], t)
    for t in (0.03, 0.30, 0.55, 0.80, 0.97):
        pilaster(edges["north"], t)

    # ---- EAST primary facade: wide central arch + narrow door arches
    a, b = edges["east"]  # south -> north, t .5 center
    # central storefront: arched opening, 4 panels + sidelights, stained transom
    B.arch(a, b, 0.5, 3.35, 0.55, 3.52, ref=CTR)
    for dt in (-0.52, 0.52):  # sidelight mullions
        B.rect(a, b, 0.5 + dt / 7.35, 0.09, 0.55, 2.55, "trim", 0.10, ref=CTR)
    for dt in (-0.26, 0.0, 0.26):
        B.rect(a, b, 0.5 + dt / 7.35, 0.07, 0.55, 2.55, "trim", 0.10, ref=CTR)
    B.rect(a, b, 0.5, 3.0, 2.48, 2.58, "trim", 0.10, ref=CTR)     # transom bar
    for i in range(5):  # stained-glass squares set on point (diamonds)
        t = 0.5 + (i - 2) * 0.48 / 7.35
        B.poly_on_face(a, b, t, 0.36, [(0, 3.30), (0.5, 3.02), (0, 2.74), (-0.5, 3.02)],
                       "trim", 0.10, ref=CTR)
    for t in (0.155, 0.845):  # flanking arched doorways + rounded transoms
        B.arch(a, b, t, 1.05, 0.28, 3.30, ref=CTR)
        B.door(a, b, t, w=0.92, h0=0.28, h1=2.42, ref=CTR)
        B.steps(a, b, t, w=1.5, top=0.28, nsteps=2, ref=CTR)      # granite steps
    for t in (0.205, 0.795):  # two broad upper windows
        B.window(a, b, t, 1.08, 4.75, 6.45, ref=CTR, mullions=1)
        B.rect(a, b, t, 1.28, 6.52, 6.72, "wall", 0.12, ref=CTR)  # flat brick arch head

    # ---- NORTH facade: 2 large arches east, 2 small arches rear, upper windows
    a, b = edges["north"]  # east -> west
    for t in (0.16, 0.42):  # large round arches, four-panel + rounded transom
        B.arch(a, b, t, 2.5, 0.55, 3.40, ref=CTR)
        for dt in (-0.42, 0.0, 0.42):
            B.rect(a, b, t + dt / 15.61, 0.07, 0.55, 2.5, "trim", 0.10, ref=CTR)
        B.rect(a, b, t, 2.4, 2.45, 2.55, "trim", 0.10, ref=CTR)
    # pair of smaller arches at rear: doorway + former door now 1/1 window
    B.arch(a, b, 0.76, 1.1, 0.28, 3.05, ref=CTR)
    B.door(a, b, 0.76, w=0.95, h0=0.28, h1=2.35, ref=CTR)
    B.steps(a, b, 0.76, w=1.5, top=0.28, nsteps=2, ref=CTR)
    B.arch(a, b, 0.90, 1.1, 0.55, 3.05, ref=CTR)
    B.window(a, b, 0.90, 0.8, 1.0, 2.6, ref=CTR)
    for t in (0.16, 0.42, 0.66, 0.88):  # individual upper windows (photo p.5)
        B.window(a, b, t, 1.05, 4.75, 6.45, ref=CTR)
        B.rect(a, b, t, 1.25, 6.52, 6.70, "wall", 0.12, ref=CTR)

    # ---- SOUTH planar wall: one small square casement near center upper
    a, b = edges["south"]
    B.window(a, b, 0.52, 0.85, 5.15, 6.05, ref=CTR)

    # ---- WEST rear: pole porch across upper story, vestibule, 1/1 windows
    a, b = edges["west"]  # north -> south
    B.window(a, b, 0.22, 0.95, 4.7, 6.6, ref=CTR)
    B.window(a, b, 0.78, 0.95, 4.7, 6.6, ref=CTR)
    B.door(a, b, 0.5, w=0.95, h0=3.95, h1=6.15, ref=CTR)   # panel door onto porch
    B.window(a, b, 0.20, 0.9, 1.15, 2.85, ref=CTR)         # flat-arch 1/1 below
    B.rect(a, b, 0.20, 1.1, 2.92, 3.08, "wall", 0.12, ref=CTR)
    # porch deck at second-floor level, poles, rail, shed corrugated roof
    box("roof", U0 - 1.05, (V0 + V1) / 2, 2.1, V1 - V0 - 0.2, 3.78, 3.95)
    for v in (V0 + 0.35, (V0 + V1) / 2, V1 - 0.35):
        c = T(U0 - 1.95, v)
        B.column(c, 0.09, 0.0, 3.95, mat="trim")
        c2 = T(U0 - 1.95, v)
        B.column(c2, 0.07, 3.95, 6.85, mat="trim")
    # porch rail (top rail + baluster panel simplified as open band)
    ra, rb = seg(U0 - 1.95, V1 - 0.25, U0 - 1.95, V0 + 0.25)
    B.strip(ra, rb, 4.85, 4.98, "trim", 0.0, ref=T(U0, (V0 + V1) / 2))
    B.strip(ra, rb, 4.02, 4.12, "trim", 0.0, ref=T(U0, (V0 + V1) / 2))
    for i in range(13):
        v = V0 + 0.45 + i * (V1 - V0 - 0.9) / 12
        c = T(U0 - 1.95, v)
        g.box("trim", [c[0], 4.45, -c[1]], [0.06, 0.85, 0.06], yaw=YAW)
    # shed roof sloping down westward over porch
    quad("roof", (U0 + 0.1, V0 - 0.15, 7.35), (U0 + 0.1, V1 + 0.15, 7.35),
         (U0 - 2.45, V1 + 0.15, 6.75), (U0 - 2.45, V0 - 0.15, 6.75))
    # exterior stair to porch along south end of west face (photo p.7)
    for i in range(8):
        box("trim", U0 - 1.0, V0 + 0.55 + i * 0.32, 1.5, 0.34,
            0.0, 0.48 * (i + 1))
    # gable-roofed clapboard vestibule at first-floor west door
    box("trim", U0 - 0.75, (V0 + V1) / 2 + 1.15, 1.5, 1.7, 0.0, 2.55)
    quad("roof", (U0 - 1.65, (V0 + V1) / 2 + 0.2, 2.55), (U0 - 1.65, (V0 + V1) / 2 + 2.1, 2.55),
         (U0 - 0.75, (V0 + V1) / 2 + 2.1, 3.15), (U0 - 0.75, (V0 + V1) / 2 + 0.2, 3.15))
    quad("roof", (U0 + 0.15, (V0 + V1) / 2 + 2.1, 2.55), (U0 + 0.15, (V0 + V1) / 2 + 0.2, 2.55),
         (U0 - 0.75, (V0 + V1) / 2 + 0.2, 3.15), (U0 - 0.75, (V0 + V1) / 2 + 2.1, 3.15))
    va, vb = seg(U0 - 1.5, (V0 + V1) / 2 + 2.0, U0 - 1.5, (V0 + V1) / 2 + 0.3)
    B.door(va, vb, 0.5, w=0.9, h0=0.1, h1=2.25, ref=T(U0, (V0 + V1) / 2))
    return B

def main():
    B = build()
    write_model(REF, "Farmers and Merchants State Bank", GERS, B,
                [0.63, 0.39, 0.29, 1],   # common-bond red brick
                [0.42, 0.40, 0.38, 1],   # asphalt roof / granite
                [0.16, 0.20, 0.24, 1],   # dark glass / doors
                EAVE, PARAPET,
                "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7,9; "
                "step parapet 8.5m front to 7.7m rear by photo proportion, Overture "
                "ML height 5.69m rejected (below two stories). FOOTPRINT MISMATCH: "
                "polygon merges bank (north strip 15.6x7.35m) with abutting "
                "single-story south building; only bank sculpted. No generic "
                "generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()
