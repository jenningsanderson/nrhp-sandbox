#!/usr/bin/env python3
"""MANUAL bespoke: Bozeman Armory (87001800), 1940-41, Fred F. Willson.
Read nomination + Photos p.1 (caption p.2: 24 W. Mendenhall, looking SW,
Apr 1987 -- camera NE, north facade + west side).
Evidence: detached two-story reinforced cast-concrete Art Deco block,
128x108 ft, symmetrical facade, central entrance flanked by massive
concrete piers, cylindrical light fixtures, vertical 9-light metal sash
at daylight basement, 12-light double casements + 12-light transoms on
first/second levels, chevrons/decorative facade elements, north section
flat roof, south half BARREL VAULT over drill room/gymnasium.
Footprint (OSM via Overture): 40.0 x 36.4 m rectangle -- matches 128 ft
(39.0 m) width; depth 36.4 vs 108 ft (32.9) somewhat deep, used as traced.
HEIGHT OVERRIDE: Overture height 29.5 m is impossible for 2 stories +
basement (photo: parapet ~3x car height); 29.5 ft = 9.0 m suggests a
feet/metres mix-up. Modeled parapet 9.3 m, central bay 10.6 m, barrel
vault crown 10.45 m by photo proportion + text. Flagged.
Plan: x east, y north; north facade y=+18.2 (Mendenhall), vault south.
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
 {'gersId':'a88127c3-7951-4e90-bdd4-3801c7a0b8bc','version':1,
  'outline':[[-111.0382997,45.6798801],[-111.0377867,45.6798804],[-111.0377871,45.6802102],[-111.0380362,45.6802101],[-111.0383001,45.6802099],[-111.0382997,45.6798801]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001800", "a88127c3-7951-4e90-bdd4-3801c7a0b8bc"
X0, X1, Y0, Y1 = -20.0, 20.0, -18.2, 18.2
PARAPET, CENTRE, SPRING, CROWN = 9.3, 10.6, 6.9, 10.45

def vault_z(y):  # barrel profile over south half y in [Y0, 0]
    t = (y - Y0) / (0 - Y0)
    return SPRING + (CROWN - SPRING) * (math.sin(math.pi * t) ** 0.85)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0, 0)
    north = ([X0, Y1], [X1, Y1]); south = ([X1, Y0], [X0, Y0])
    west = ([X0, Y1], [X0, Y0]); east = ([X1, Y0], [X1, Y1])
    # walls: north/west/east to parapet on north half; south to springing.
    # Side walls built in two runs so vault end profile can sit on south run.
    B.wall(north[0], north[1], PARAPET, "wall", 0, 0)
    B.wall(south[0], south[1], SPRING, "wall", 0, 0)
    for seg in (west, east):
        a, bb = seg
        mid_a = [a[0], 0]; mid_b = [bb[0], 0]
        # north run (y 0..Y1) to parapet, south run to springing
        if seg is west:
            B.wall(a, [X0, 0], PARAPET, "wall", 0, 0)
            B.wall([X0, 0], bb, SPRING, "wall", 0, 0)
        else:
            B.wall(a, [X1, 0], SPRING, "wall", 0, 0)
            B.wall([X1, 0], bb, PARAPET, "wall", 0, 0)
    for seg in (north, south, west, east):      # base course
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
    # flat roof, north half, behind parapet
    g.quad("roof", P([X0, 0], 9.0), P([X1, 0], 9.0), P([X1, Y1], 9.0),
           P([X0, Y1], 9.0), u=8, v=4, normal=[0, 1, 0])
    B.strip(north[0], north[1], 8.85, PARAPET, "wall", 0.14)   # parapet cap
    # barrel vault roof, segmented, + arched end infill E/W
    N = 14
    for i in range(N):
        ya = Y0 + (0 - Y0) * i / N; yb = Y0 + (0 - Y0) * (i + 1) / N
        g.quad("roof", P([X0 - 0.15, ya], vault_z(ya)), P([X1 + 0.15, ya], vault_z(ya)),
               P([X1 + 0.15, yb], vault_z(yb)), P([X0 - 0.15, yb], vault_z(yb)),
               u=10, v=1)
    for x in (X0, X1):
        for i in range(N):
            ya = Y0 + (0 - Y0) * i / N; yb = Y0 + (0 - Y0) * (i + 1) / N
            g.triangle("wall", P([x, -9.1], SPRING), P([x, ya], vault_z(ya)),
                       P([x, yb], vault_z(yb)))
    # --- north facade: 9 bays (4 + centre + 4), piers, chevrons
    bays = [-16, -12, -8, -4, 4, 8, 12, 16]
    def nt(x): return (x - X0) / (X1 - X0)
    for x in range(-18, 19, 4):                  # vertical pier strips
        if x == 0: continue
        B.rect(north[0], north[1], nt(x), 0.55, 0.5, 8.85, mat="wall",
               trim=False, mullions=0)
    for x in bays:
        B.rect(north[0], north[1], nt(x), 1.7, 5.55, 8.15, mullions=1)  # 2nd
        B.rect(north[0], north[1], nt(x), 1.7, 2.05, 4.65, mullions=1)  # 1st
        B.rect(north[0], north[1], nt(x), 1.45, 0.62, 1.35, mullions=2) # bsmt
        # chevron panel between floors: two slanted trim bars forming a V
        for sgn in (-1, 1):
            B.poly(north[0], north[1], nt(x + sgn * 0.34), 0.95,
                   [(-.5, 4.82), (.5, 5.32 if sgn < 0 else 4.82),
                    (.5, 5.02 if sgn < 0 else 5.02), (-.5, 5.32 if sgn > 0 else 4.82)],
                   "accent", 0.09)
    # central entrance bay: projecting, taller, stepped parapet, medallions
    B.c = (0, Y1 - 1)
    cf = ([-2.3, Y1 + 0.55], [2.3, Y1 + 0.55])
    B.wall(cf[0], cf[1], CENTRE, "wall", 0, 0)
    B.wall([-2.3, Y1], [-2.3, Y1 + 0.55], CENTRE, "wall", 0, 0)
    B.wall([2.3, Y1 + 0.55], [2.3, Y1], CENTRE, "wall", 0, 0)
    B.strip(cf[0], cf[1], CENTRE - 0.35, CENTRE, "wall", 0.16)
    for x in (-1.45, 1.45):                      # massive piers
        B.rect(cf[0], cf[1], (x + 2.3) / 4.6, 0.8, 0.5, 9.6, mat="wall",
               trim=False, mullions=0)
        B.disc(cf[0], cf[1], (x + 2.3) / 4.6, 0.62, 9.0, "accent", 0.1, ring=True)
    B.rect(cf[0], cf[1], 0.5, 1.5, 5.6, 8.3, mullions=1)       # centre window
    B.door(cf[0], cf[1], 0.5, w=1.9, h0=1.15, h1=3.6, double=True, transom=True)
    B.steps(cf[0], cf[1], 0.5, w=3.6, top=1.15, n=5)
    # canopy slab + cylindrical light fixtures flanking door
    g.box("accent", [0, 4.55, -(Y1 + 1.15)], [3.4, 0.14, 1.3])
    for x in (-1.45, 1.45):
        g.cylinder("trim", [x, 3.9, -(Y1 + 0.78)], 0.13, 0.85, segments=10)
    B.c = (0, 0)
    # --- west/east sides: north-section bays (photo shows 2-3 on west),
    # tall drill-hall windows on south section (inferred, labeled)
    for seg, sgn in ((west, -1), (east, 1)):
        a, bb = seg
        def st(y, a=a, bb=bb): return (y - a[1]) / (bb[1] - a[1])
        for y in (13.5, 8.5, 3.5):
            B.rect(a, bb, st(y), 1.6, 5.55, 8.15, mullions=1)
            B.rect(a, bb, st(y), 1.6, 2.05, 4.65, mullions=1)
            B.rect(a, bb, st(y), 1.35, 0.62, 1.35, mullions=2)
        for y in (-4.5, -9.1, -13.7):
            B.rect(a, bb, st(y), 1.9, 1.9, 6.3, mullions=1)   # drill hall
    # --- south wall: tall drill-hall windows + doors (unseen, inferred)
    for x in (-15, -10, -5, 5, 10, 15):
        B.rect(south[0], south[1], (X1 - x) / 40, 2.0, 1.9, 6.3, mullions=1)
    B.door(south[0], south[1], 0.5, w=2.2, h0=0.1, h1=3.2, double=True,
           transom=False)
    B.strip(south[0], south[1], SPRING - 0.3, SPRING, "wall", 0.14)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Bozeman Armory", GERS, B,
        [0.66, 0.62, 0.55, 1], [0.38, 0.37, 0.35, 1], [0.17, 0.20, 0.23, 1],
        PARAPET, CENTRE,
        "Manual bespoke from nomination + Photo p.1 viewed (looking SW). "
        "Cast-concrete Art Deco, 9-bay north facade, massive entrance piers, "
        "chevron panels, flat roof north, barrel vault south over drill "
        "hall (crown 10.45m). HEIGHT OVERRIDE: Overture 29.5m rejected as "
        "impossible for 2 stories+basement (29.5ft=9.0m); parapet 9.3m by "
        "photo proportion. No generator, no photo textures.",
        texture="ashlar")
