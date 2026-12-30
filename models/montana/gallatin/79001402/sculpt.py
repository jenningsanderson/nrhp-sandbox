#!/usr/bin/env python3
"""MANUAL bespoke: Bozeman Carnegie Library (79001402), 1902-03.
Read nomination Description + Photos pp.1,3 (captions pp.2,4: looking SW
1976 -- east front + north side; looking SE -- north wing + west apse).
Evidence: facing east onto N. Bozeman; main floor raised ~6 ft, rock-faced
ashlar sandstone base 4'7" + dressed band 1'2"; red brick walls, light
almost-white brick quoins, masonry trim; four Roman Doric columns support
triangular pediment (dressed sandstone/light brick, carved plaque);
granite entry stair, sandstone flank walls; slate->composition hip roofs;
modified Greek cross plan, E-W axis, west arm half-octagon apse, low
square hip-roofed tower at crossing with paired square 8-light windows
under cornice (also as entry transom); other windows wood 1/1 double-hung,
basement almost square, main tall rectangular, sandstone sills, light-brick
frames E/N, west wing smaller w/ soldier-brick square heads; north-wing
half-basement entry in concrete tunnel.
Footprint (OSM via Overture): simplified 14.1 x 21.2 m rectangle -- does
NOT capture cross plan/apse/portico. Massing sculpted INSIDE that bbox:
N/S wings, central E-W arm, west half-octagon apse to x=-7, east portico
columns to x=6.4, steps to ~x=8.3 (steps protrude past traced outline,
flagged). Eave 7.0 m = Overture ML height; wing ridges ~9.3, tower hip
top 12.2, chimney 12.6 (Overture total 13.27 kept as upper bound note).
Plan: x east, y north. B.c reset per sub-block for outward faces.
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
 {'gersId':'574c7517-1bff-4bc1-9d06-0c8f35cc3d93','version':2,
  'outline':[[-111.0347025,45.6800719],[-111.0345224,45.6800725],[-111.0345236,45.6802643],[-111.0347037,45.6802637],[-111.0347025,45.6800719]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001402", "574c7517-1bff-4bc1-9d06-0c8f35cc3d93"
EAVE = 7.0
# blocks: (x0,x1,y0,y1) north wing, south wing, central arm (east part)
WINGS = [(-4.5, 3.2, 4.0, 10.6), (-4.5, 3.2, -10.6, -4.0), (-4.5, 5.0, -4.0, 4.0)]

def block_walls(B, x0, x1, y0, y1, h=EAVE):
    B.c = ((x0 + x1) / 2, (y0 + y1) / 2)
    faces = {"e": ([x1, y0], [x1, y1]), "n": ([x1, y1], [x0, y1]),
             "w": ([x0, y1], [x0, y0]), "s": ([x0, y0], [x1, y0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.4, "trim", 0.07)       # ashlar base
        B.strip(seg[0], seg[1], 1.4, 1.75, "trim", 0.11)    # dressed band
        B.strip(seg[0], seg[1], h - 0.42, h, "trim", 0.13)  # cornice
    return faces

def quoins(B, x, y):
    for i in range(7):   # alternating light-brick corner blocks
        h0 = 1.85 + i * 0.72
        B.box("trim", x - 0.24, x + 0.24, y - 0.24, y + 0.24, h0, h0 + 0.5)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = [block_walls(B, *w) for w in WINGS]
    nf, sf, cf = faces
    # hip roofs: wings (ridge N-S) + central arm (ridge E-W)
    B.hip(-4.5, 3.2, 4.0, 10.6, EAVE, 9.25, 2.6, over=0.32)
    B.hip(-4.5, 3.2, -10.6, -4.0, EAVE, 9.25, 2.6, over=0.32)
    B.hip(-4.5, 5.0, -4.0, 4.0, EAVE, 9.45, 2.9, over=0.32)
    for x, y in [(3.2, 10.6), (-4.5, 10.6), (3.2, -10.6), (-4.5, -10.6),
                 (5.0, 4.0), (5.0, -4.0)]:
        quoins(B, x, y)
    # --- west apse: half-octagon, faceted hip roof, smaller windows
    apse = [(-4.5, 4.0), (-6.35, 2.75), (-7.05, 1.05), (-7.05, -1.05),
            (-6.35, -2.75), (-4.5, -4.0)]
    B.c = (-4.5, 0)
    for i in range(len(apse) - 1):
        a, bb = list(apse[i]), list(apse[i + 1])
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 1.4, "trim", 0.07)
        B.strip(a, bb, EAVE - 0.42, EAVE, "trim", 0.13)
        g.triangle("roof", P(a, EAVE + 0.05), P(bb, EAVE + 0.05),
                   P([-4.9, 0], 9.3))
        if i in (1, 2, 3):   # west + diagonal windows (soldier heads)
            B.rect(a, bb, 0.5, 1.05, 2.7, 5.5, mullions=0)
            B.rect(a, bb, 0.5, 0.95, 0.55, 1.3, mullions=0)
    # --- tower at crossing: square, paired 8-light windows, hip cap
    tx0, tx1, ty0, ty1 = -2.6, 2.6, -2.6, 2.6
    tf = block_walls(B, tx0, tx1, ty0, ty1, h=10.55)
    # block_walls added base/cornice strips at ground -- tower base is
    # buried in roofs; its cornice at 10.13..10.55 is the wanted one.
    B.hip(tx0, tx1, ty0, ty1, 10.55, 12.2, 1.9, over=0.35)
    g.cylinder("accent", [0, 12.15, 0], 0.09, 0.55, segments=8)  # finial
    for name, seg in tf.items():
        for t in (0.32, 0.68):
            B.rect(seg[0], seg[1], t, 1.05, 8.55, 9.85, mullions=1)
    # chimney (photo p.3, tall brick stack east of tower)
    B.chimney(3.55, -2.75, 7.5, 11.95, w=0.62)  # SE of tower (photo p.3)
    # --- east portico: 4 Roman Doric columns, entablature, pediment
    for y in (-2.7, -0.9, 0.9, 2.7):
        B.column(6.35, y, 1.83, 6.15, r=0.35)
        B.box("trim", 5.95, 6.75, y - 0.42, y + 0.42, 1.55, 1.85)  # plinth
    B.box("trim", 5.75, 6.85, -3.55, 3.55, 6.15, 6.62)             # entablature
    B.box("trim", 4.9, 6.85, -3.55, -3.15, 6.15, 6.62)             # side beams
    B.box("trim", 4.9, 6.85, 3.15, 3.55, 6.15, 6.62)
    # pediment: front triangle + sloping roof planes to east wall
    g.triangle("trim", P([6.8, -3.55], 6.62), P([6.8, 3.55], 6.62),
               P([6.8, 0], 8.35))
    B.c = (5.9, 0)
    B.rect([6.8, -1.1], [6.8, 1.1], 0.5, 1.9, 6.95, 7.45, mat="wall",
           trim=False, mullions=0)                                  # plaque
    for sgn in (-1, 1):
        g.quad("roof", P([6.9, sgn * 3.65], 6.62), P([4.85, sgn * 3.65], 6.62),
               P([4.85, 0], 8.35), P([6.9, 0], 8.35), u=2, v=2)
    # portico floor + granite steps east (protrude past footprint, flagged)
    B.box("trim", 5.0, 6.9, -3.55, 3.55, 1.35, 1.83)
    for i in range(6):
        B.box("trim", 6.9 + i * 0.34, 7.24 + i * 0.34, -1.9, 1.9,
              0, 1.83 - i * 0.30)
    for sgn in (-1, 1):   # sandstone flank walls
        B.box("trim", 5.0, 8.5, sgn * 1.9, sgn * 2.35, 0, 1.15)
    # --- entry door + paired-square transom + flanking windows (east arm)
    B.c = (0.25, 0)
    e = cf["e"]
    B.door(e[0], e[1], 0.5, w=1.7, h0=1.83, h1=4.35, double=True, transom=False)
    for t in (0.415, 0.585):
        B.rect(e[0], e[1], t, 1.0, 4.6, 5.75, mullions=1)
    for t in (0.14, 0.86):
        B.rect(e[0], e[1], t, 1.15, 2.6, 5.7, mullions=0)
    # --- wing windows: N/S outer faces 4 tall + basement (photo p.1 north)
    for f, outer in ((nf, "n"), (sf, "s")):
        seg = f[outer]
        B.c = (-0.65, 7.3 if outer == "n" else -7.3)
        for t in (0.16, 0.39, 0.61, 0.84):
            B.rect(seg[0], seg[1], t, 1.2, 2.6, 5.75, mullions=0)
            B.rect(seg[0], seg[1], t, 1.05, 0.5, 1.3, mullions=0)
        # east face of wing: 1 tall + basement; west face: 2 tall (p.3)
        B.rect(f["e"][0], f["e"][1], 0.5, 1.2, 2.6, 5.75, mullions=0)
        B.rect(f["e"][0], f["e"][1], 0.5, 1.05, 0.5, 1.3, mullions=0)
        for t in (0.3, 0.7):
            B.rect(f["w"][0], f["w"][1], t, 1.1, 2.6, 5.6, mullions=0)
            B.rect(f["w"][0], f["w"][1], t, 0.95, 0.5, 1.3, mullions=0)
    # north half-basement entry: concrete tunnel projection (text + p.1)
    B.box("trim", 1.6, 3.1, 10.6, 11.55, 0, 1.75)
    B.c = (-0.65, 7.3)
    B.door([3.1, 11.55], [1.6, 11.55], 0.5, w=0.95, h0=0.05, h1=1.55,
           transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Bozeman Carnegie Library", GERS, B,
        [0.52, 0.24, 0.17, 1], [0.30, 0.31, 0.33, 1], [0.15, 0.18, 0.21, 1],
        EAVE, 12.7,
        "Manual bespoke from nomination Description + Photos pp.1,3 viewed. "
        "Red brick, light quoins, ashlar base, 4-column Roman Doric portico "
        "with pediment east, Greek-cross massing with west half-octagon "
        "apse and central square hip-roofed tower, sculpted inside the "
        "simplified Overture rectangle (footprint mismatch flagged); eave "
        "7.0m Overture, tower top 12.2m, chimney 11.95m. No generator, "
        "no photo textures.",
        texture="brick")
