#!/usr/bin/env python3
"""MANUAL bespoke: Young--Almas House (80002421), Havre, 1914, Spanish Colonial.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8; interiors 9-20 viewed on sheet).
Evidence: one-story stucco, hipped red terra-cotta tile roof, U-plan courtyard
(roofed 1979), 45x59 ft overall, single elevated room NW corner with four band
windows N/S/W + stucco planters on paired brackets, floriated terra-cotta finial,
curvilinear parapet entry portico on two cement pillars (front facade WEST,
photo caption p.2), porch extends to SW corner, three-window bay left (north)
of porch, large picture window right (south), leaded-glass sidelights, south &
north sides 2 small + 5 large windows, squared 3-window bay north side, back
1 small + 2 large, basement small 4-pane windows, two chimneys.
FOOTPRINT FLAG: Overture polygon 24x18 m merges main house with the 1978
30x90 ft chapel addition (north, detached) and/or NE carriage house; text
overall is 13.7x18.0 m. Model = main house only, 13.7 deep (E-W) x 17.4 wide
(N-S) in the WEST portion of the polygon, front at x=-10; east part of the
polygon (chapel/carriage) left empty. Axis-aligned (polygon tilt ~5 deg ignored).
Heights: eave 4.0 m, main hip ridge 6.3, NW room pyramid 8.5 + finial 9.0
(photo proportion; Overture ML 4.31 m is eave-ish only)."""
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
 {'gersId':'f5c9cca0-e802-48e1-aac2-0b34e249c60f','version':2,
  'outline':[[-109.676862,48.549539],[-109.676843,48.549685],[-109.677161,48.549703],[-109.677169,48.549642],[-109.677111,48.549639],[-109.677122,48.549554],[-109.676862,48.549539]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002421", "f5c9cca0-e802-48e1-aac2-0b34e249c60f"
EAVE = 4.0

def box_walls(B, x0, x1, y0, y1, h, mat="wall", h0=0.0):
    B.c = ((x0 + x1) / 2, (y0 + y1) / 2)
    for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                 ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
        B.wall(a, b, h, mat, h0, 0)
    return {"s": ([x0, y0], [x1, y0]), "e": ([x1, y0], [x1, y1]),
            "n": ([x1, y1], [x0, y1]), "w": ([x0, y1], [x0, y0])}

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # U-plan arms: south arm, north arm, west front block, roofed courtyard east
    south = box_walls(B, -10, 3.7, -8.7, -2.8, EAVE)
    north = box_walls(B, -8.7, 3.7, 2.8, 8.7, EAVE)
    front = box_walls(B, -10, -5.0, -2.8, 0.1, EAVE)
    # courtyard east wall + low fiberglass roof (1979, reversible) over court
    B.c = (0, 0); B.wall([3.7, -2.8], [3.7, 2.8], 3.4, "wall", 0, 0)
    g.quad("trim", P([-5, -2.8], 3.45), P([3.7, -2.8], 3.45),
           P([3.7, 2.8], 3.45), P([-5, 2.8], 3.45), u=4, v=3, normal=[0, 1, 0])
    # stucco base band + eave cornice strips on outer faces
    for faces, cx, cy in [(south, -3, -5.7), (north, -3, 5.7)]:
        B.c = (cx, cy)
        for seg in faces.values():
            B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)
            B.strip(seg[0], seg[1], EAVE - 0.28, EAVE, "trim", 0.12)
    # hipped red tile roofs over arms + front block
    B.hip(-10, 3.7, -8.7, -2.8, EAVE, 5.75, 3.1)
    B.hip(-4.5, 3.7, 2.8, 8.7, EAVE, 6.1, 2.6)   # north arm east of NW room
    B.hip(-10, -5.0, -2.8, 0.1, EAVE, 5.3, 1.8)
    # --- NW elevated room (second-story single room) ---
    tower = box_walls(B, -9.6, -4.2, 3.4, 8.7, 6.7, h0=3.9)
    B.c = (-6.9, 6.0)
    for seg in tower.values():
        B.strip(seg[0], seg[1], 6.42, 6.7, "trim", 0.12)
    B.hip(-9.6, -4.2, 3.4, 8.7, 6.7, 8.5, 2.65)  # near-pyramidal tile roof
    # floriated finial: small cross-like stack at peak
    B.box("roof", -7.05, -6.75, 5.9, 6.2, 8.45, 8.95)
    B.box("roof", -7.2, -6.6, 5.98, 6.12, 8.72, 8.86)
    # band windows: four each on west, north, south of NW room + planters west
    B.c = (-6.9, 6.0)
    for t in (0.16, 0.39, 0.62, 0.85):
        B.rect(tower["w"][0], tower["w"][1], t, 0.85, 5.15, 6.25, mullions=0)
        B.rect(tower["n"][0], tower["n"][1], t, 0.85, 5.15, 6.25, mullions=0)
        B.rect(tower["s"][0], tower["s"][1], t, 0.85, 5.15, 6.25, mullions=0)
    for y in (4.3, 6.05, 7.8):  # three stucco planters on paired brackets, west
        B.box("wall", -10.25, -9.55, y - 0.55, y + 0.55, 4.62, 5.05)
        B.box("trim", -10.3, -9.5, y - 0.6, y + 0.6, 5.0, 5.12)
        B.box("trim", -9.95, -9.6, y - 0.42, y - 0.28, 4.25, 4.62)
        B.box("trim", -9.95, -9.6, y + 0.28, y + 0.42, 4.25, 4.62)
    # --- front (west) facade ---
    # three-window bay protruding north of porch
    bay = box_walls(B, -11.15, -10, 4.9, 8.3, 3.55)
    B.c = (-10.5, 6.6)
    B.strip(bay["w"][0], bay["w"][1], 3.3, 3.62, "trim", 0.14)
    for t in (0.2, 0.5, 0.8):
        B.rect(bay["w"][0], bay["w"][1], t, 0.8, 1.15, 2.75, mullions=0)
    B.rect(bay["s"][0], bay["s"][1], 0.5, 0.7, 1.15, 2.75, mullions=0)
    B.rect(bay["w"][0], bay["w"][1], 0.5, 0.65, 0.25, 0.85, mullions=0)  # basement
    # entry portico: recessed wall, cement pillars, curvilinear parapet
    B.c = (-8, 2.4)
    B.wall([-8.7, 0.1], [-8.7, 4.7], 3.7, "wall", 0, 0)
    for y in (0.55, 4.25):
        B.column(-10.35, y, 0.55, 3.35, r=0.30, mat="wall", square=True)
        B.box("wall", -10.85, -9.85, y - 0.5, y + 0.5, 0, 0.6)  # pillar base / cheek
    # portico roof slab + curved parapet outline (stepped curve, stucco)
    g.quad("roof", P([-10.7, 0.0], 3.55), P([-8.6, 0.0], 3.55),
           P([-8.6, 4.8], 3.55), P([-10.7, 4.8], 3.55), u=2, v=3, normal=[0, 1, 0])
    B.c = (-8, 2.4)
    a, bb = [-10.65, 0.0], [-10.65, 4.8]
    outline = [(-0.5, 3.45), (0.5, 3.45), (0.5, 4.05), (0.34, 4.42),
               (0.16, 4.68), (0.0, 4.78), (-0.16, 4.68), (-0.34, 4.42), (-0.5, 4.05)]
    B.poly(a, bb, 0.5, 4.8, outline, "wall", 0.02)
    B.strip(a, bb, 3.32, 3.5, "trim", 0.10)
    # front door with leaded sidelights, raised steps
    B.c = (-8, 2.4)
    seg = ([-8.7, 0.1], [-8.7, 4.7])
    B.door(seg[0], seg[1], 0.5, w=1.5, h0=0.75, h1=3.0, double=True, transom=True)
    for t in (0.28, 0.72):
        B.rect(seg[0], seg[1], t, 0.45, 0.85, 3.0, mullions=0)
    B.steps([-10.6, 0.1], [-10.6, 4.7], 0.5, w=2.6, top=0.72, n=4)
    # porch extends south to SW corner: low stucco cheek wall + pillars
    B.c = (-8, -4)
    B.wall([-10.55, -8.6], [-10.55, 0.1], 1.05, "wall", 0, 0)
    for y in (-8.3, -4.2, -0.2):
        B.box("wall", -10.85, -10.25, y - 0.3, y + 0.3, 0, 1.25)
    # large picture window south of porch + smaller window
    B.c = (-3, -5.7)
    B.rect(south["w"][0], south["w"][1], 0.42, 2.7, 1.25, 2.95, mullions=2)
    B.rect(south["w"][0], south["w"][1], 0.85, 0.9, 1.2, 2.8, mullions=0)
    # --- south & north sides: 5 large + 2 small each ---
    B.c = (-3, -5.7)
    for i, t in enumerate((0.14, 0.3, 0.46, 0.62, 0.78)):
        B.rect(south["s"][0], south["s"][1], t, 1.05, 1.15, 2.85, mullions=0)
    for t in (0.06, 0.92):
        B.rect(south["s"][0], south["s"][1], t, 0.7, 1.7, 2.7, mullions=0)
        B.rect(south["s"][0], south["s"][1], t, 0.6, 0.2, 0.75, mullions=0)
    B.c = (-3, 5.7)
    for t in (0.55, 0.68, 0.81, 0.92):
        B.rect(north["n"][0], north["n"][1], t, 1.05, 1.15, 2.85, mullions=0)
    B.rect(north["n"][0], north["n"][1], 0.45, 0.7, 1.7, 2.7, mullions=0)
    # squared three-window bay on north side
    nbay = box_walls(B, -3.2, -0.2, 8.7, 9.45, 3.5)
    B.c = (-1.7, 9.0)
    for t in (0.2, 0.5, 0.8):
        B.rect(nbay["n"][0], nbay["n"][1], t, 0.75, 1.15, 2.75, mullions=0)
    B.hip(-3.2, -0.2, 8.55, 9.45, 3.5, 4.15, 1.2)
    # back (east): 2 large + 1 small across arm ends / court wall
    B.c = (-3, -5.7); B.rect(south["e"][0], south["e"][1], 0.5, 1.05, 1.15, 2.85, mullions=0)
    B.c = (-3, 5.7); B.rect(north["e"][0], north["e"][1], 0.5, 1.05, 1.15, 2.85, mullions=0)
    B.c = (0, 0); B.rect([3.7, -2.8], [3.7, 2.8], 0.5, 0.7, 1.6, 2.6, mullions=0)
    # two stucco chimneys (photo p.3 large south chimney)
    B.chimney(0.5, -6.2, 5.2, 7.3, w=0.95, mat="wall")
    B.chimney(2.2, 6.4, 5.0, 7.0, w=0.8, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Young--Almas House", GERS, B,
                [0.82, 0.74, 0.62, 1], [0.62, 0.30, 0.20, 1], [0.16, 0.20, 0.22, 1],
                EAVE, 9.0,
                "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Stucco Spanish Colonial, "
                "red terra-cotta hip roofs, NW elevated room w/ planters+finial 9.0m, curvilinear "
                "portico west front, 3-window bay, picture window, U-courtyard roofed. Footprint "
                "merges chapel/carriage - main house only in west portion (flagged). No generator, "
                "no photo textures.", texture="stucco")
