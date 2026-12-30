#!/usr/bin/env python3
"""MANUAL bespoke model: Hospital (Apartments), Fort Peck (86002054).

Read nomination Section 7 (.cache-nrhp-text/86002054.txt, old form
Section 7 = Description) and viewed Photos PDF pp.1,3,5 + captions
pp.2,4,6 (cache-first, no NPS fetch). NOT the generic generator; no
photo textures.
Text evidence (sparse): "built in the Swiss Chalet style. It is a
one-story building with a hip roof. There is an ell to the rear and a
projecting entry porch. The structure has composition roofing, a wood
frame with horizontal wood siding, and a timbered porch. The building
is painted" [sentence truncated in OCR]; original burned, present built
on original foundation, 1934, Johnson Drake & Piper.
PHOTO/TEXT MISMATCH FLAGGED: photos pp.1,3,5 show GABLE roofs (main
long gable, gabled projecting screened/timbered porch, gabled ell),
wide Swiss-chalet eaves, horizontal siding, rows of windows with small
shed awnings, brick chimney on main ridge, tall boiler stack by the
rear ell (p.5). Model follows photos over the text's "hip roof".
Captions: p.1 looking northwest (SW facade + porch, ell beyond), p.3
looking southeast (NW gable end + SW facade, six awning windows,
porch), p.5 looking southeast (NE facade door/windows, lower ell +
tall stack).
Footprint: Overture GERS cd615143-2b6b-4cc7-9cea-7480693b348d (OSM
w206644726), complex 28-point polygon. In local frame u=NE, v=NW it
decomposes cleanly: main block u[-8.4,5.5] x v[-21.6,23.7] (13.9 x
45.3 m), SW projecting porch u[-11.5,-7.3] x v[-4.0,3.1], NE ell
u[5.5,16.4] x v[0.9,7.6], NE bays u[5.5,9.4] x v[-17.5,-12.8] and
u[5.5,8.7] x v[15.8,19.3], SE end projection u[-6.0,3.0] x
v[-25.8,-21.6], NW end projection u[-2.9,2.4] x v[23.3,26.9]. No
footprint mismatch; zone functions for bays/end projections inferred
from photos (labeled). Heights: eave 3.55 m, main ridge 7.15 m by
photo ratio; Overture height 5.08 m is a mean, manifest total 8.28 m
not adopted for ridge (boiler stack 11 m is tallest). Paint color
unknown from B/W photos: deep brown-green siding labeled inference.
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
 {'gersId':'cd615143-2b6b-4cc7-9cea-7480693b348d','version':2,
  'outline':[[-106.4447041,48.0079277],[-106.4446804,48.0079433],[-106.4447226,48.007972],[-106.4446862,48.007996],[-106.4447308,48.0080263],[-106.444768,48.0080018],[-106.4448985,48.0080906],[-106.4447948,48.0081588],[-106.4448568,48.008201],[-106.4449612,48.0081324],[-106.4450393,48.0081855],[-106.4450093,48.0082052],[-106.4450418,48.0082273],[-106.4450736,48.0082064],[-106.4451147,48.0082343],[-106.445144,48.008215],[-106.4451734,48.0082349],[-106.4452241,48.0082016],[-106.4451899,48.0081783],[-106.4452306,48.0081515],[-106.4450392,48.0080215],[-106.4450793,48.007995],[-106.4450121,48.0079494],[-106.4449826,48.0079688],[-106.4448168,48.0078561],[-106.4447928,48.0078719],[-106.4447545,48.0078459],[-106.4446678,48.007903],[-106.4447041,48.0079277]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86002054", "cd615143-2b6b-4cc7-9cea-7480693b348d"
EAVE, RIDGE = 3.55, 7.15

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
            if (mid[0] - self.ref[0]) * n[0] + (mid[1] - self.ref[1]) * n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts); g = B.g
    s2 = math.sqrt(2)
    def F(u, v): return [(u - v) / s2, (u + v) / s2]  # u NE, v NW -> x east, y north
    def beam(u0, v0, u1, v1, h0, h1, mat="trim", thick=0.12):
        a, b = F(u0, v0), F(u1, v1)
        yaw = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        g.box(mat, [(a[0] + b[0]) / 2, (h0 + h1) / 2, -(a[1] + b[1]) / 2],
              [math.hypot(b[0] - a[0], b[1] - a[1]), h1 - h0, thick], yaw=yaw)
    def post(u, v, h0, h1, s=0.16, mat="accent"):
        p = F(u, v); g.box(mat, [p[0], (h0 + h1) / 2, -p[1]], [s, h1 - h0, s])
    def rect_walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        B.ref = F((u0 + u1) / 2, (v0 + v1) / 2)
        for a, b in [((u0, v0), (u1, v0)), ((u1, v0), (u1, v1)),
                     ((u1, v1), (u0, v1)), ((u0, v1), (u0, v0))]:
            B.wall(F(*a), F(*b), h, mat, h0, 0.0)
        B.ref = None
    def gable(u0, u1, v0, v1, eave, ridge, axis, over=0.65):
        # axis 'v': ridge along v (main block); axis 'u': ridge along u
        if axis == "v":
            um = (u0 + u1) / 2
            for uu in (u0 - over, u1 + over):
                B.roof_quad("roof", (F(uu, v0 - over), eave), (F(uu, v1 + over), eave),
                            (F(um, v1 + over), ridge), (F(um, v0 - over), ridge))
            for vv in (v0, v1):
                g.triangle("wall", P(F(u0, vv), eave), P(F(u1, vv), eave), P(F(um, vv), ridge))
        else:
            vm = (v0 + v1) / 2
            for vv in (v0 - over, v1 + over):
                B.roof_quad("roof", (F(u0 - over, vv), eave), (F(u1 + over, vv), eave),
                            (F(u1 + over, vm), ridge), (F(u0 - over, vm), ridge))
            for uu in (u0, u1):
                g.triangle("wall", P(F(uu, v0), eave), P(F(uu, v1), eave), P(F(uu, vm), ridge))

    # zones (footprint decomposition, see docstring)
    rect_walls(-8.4, 5.5, -21.6, 23.7, 0.5, "trim")          # foundation
    rect_walls(-8.4, 5.5, -21.6, 23.7, EAVE, "wall", 0.5)    # main block
    gable(-8.4, 5.5, -21.6, 23.7, EAVE, RIDGE, "v")
    rect_walls(5.5, 16.37, 0.92, 7.62, 3.3, "wall", 0.0)     # NE ell
    gable(5.5, 16.37, 0.92, 7.62, 3.3, 5.65, "u")
    rect_walls(5.5, 9.35, -17.53, -12.81, 3.3, "wall", 0.0)  # NE bay S
    gable(5.5, 9.35, -17.53, -12.81, 3.3, 4.75, "u", 0.45)
    rect_walls(5.5, 8.69, 15.84, 19.32, 3.3, "wall", 0.0)    # NE bay N
    gable(5.5, 8.69, 15.84, 19.32, 3.3, 4.55, "u", 0.45)
    rect_walls(-6.0, 3.03, -25.77, -21.6, 3.05, "wall", 0.0) # SE end projection
    gable(-6.0, 3.03, -25.77, -21.6, 3.05, 5.0, "v", 0.5)
    rect_walls(-2.94, 2.35, 23.3, 26.87, 3.05, "wall", 0.0)  # NW end projection
    gable(-2.94, 2.35, 23.3, 26.87, 3.05, 4.85, "v", 0.5)
    for uu in (-9.05, 6.15):  # eave fascia boards
        beam(uu, -22.2, uu, 24.3, EAVE - 0.3, EAVE - 0.02, "trim", 0.1)
    # exposed rafter tails under main eaves (Swiss chalet, photos)
    for uu in (-9.0, 6.1):
        for i in range(23):
            beam(uu - 0.3, -20.5 + i * 1.95, uu + 0.3, -20.5 + i * 1.95,
                 EAVE - 0.28, EAVE - 0.12, "accent", 0.11)

    def awning_window(face_pts, t, w=1.05, h0=1.35, h1=2.75, ref=None):
        B.ref = ref
        B.rect(face_pts[0], face_pts[1], t, w, h0, h1)
        B.ref = None
    def awnings(u_face, v_list, side):
        # small shed awnings projecting from a u=const facade
        for v in v_list:
            B.roof_quad("roof", (F(u_face + side * 0.62, v - 0.72), 2.82),
                        (F(u_face + side * 0.62, v + 0.72), 2.82),
                        (F(u_face, v + 0.72), 3.12), (F(u_face, v - 0.72), 3.12))
    # SW facade (u=-8.4 SE part, u=-7.26 NW part approximated on main wall):
    # awning windows SE of porch (photo p.1: 4-5) and NW (photo p.3: 6)
    SW = (F(-8.4, -21.6), F(-8.4, 23.7)); B.ref = F(-1.45, 1.0)
    sw_v = [-18.5, -15.3, -12.1, -8.9, -5.7, 6.2, 9.2, 12.2, 15.2, 18.2, 21.2]
    for v in sw_v:
        if -4.2 < v < 3.3:
            continue
        B.rect(*SW, (v + 21.6) / 45.3, 1.05, 1.35, 2.75)
    B.ref = None
    awnings(-8.4, [v for v in sw_v if not -4.2 < v < 3.3], -1)
    # NE facade windows + door with steps (photo p.5)
    NE = (F(5.5, 23.7), F(5.5, -21.6)); B.ref = F(-1.45, 1.0)
    ne_v = [-20.0, -10.5, -7.8, -2.2, 10.5, 13.2, 21.3]
    for v in ne_v:
        B.rect(*NE, (23.7 - v) / 45.3, 1.15, 1.3, 2.8)
    B.door(*NE, (23.7 + 4.9) / 45.3, w=1.05, h0=0.55, h1=2.7, transom=False)
    B.ref = None
    awnings(5.5, ne_v, 1)
    for i in range(3):
        beam(6.05 + i * 0.34, -5.75, 6.05 + i * 0.34, -4.05, 0.0, 0.5 - i * 0.16, "trim", 0.36)
    # ell + bay windows
    B.ref = F(10.9, 4.27)
    B.rect(F(16.37, 0.92), F(16.37, 7.62), 0.5, 1.3, 1.3, 2.8, mullions=1)
    B.rect(F(5.5, 0.92), F(16.37, 0.92), 0.45, 1.15, 1.3, 2.8)
    B.rect(F(16.37, 7.62), F(5.5, 7.62), 0.45, 1.15, 1.3, 2.8)
    B.ref = F(7.4, -15.17)
    B.rect(F(9.35, -17.53), F(9.35, -12.81), 0.5, 1.3, 1.3, 2.8, mullions=1)
    B.ref = F(7.1, 17.58)
    B.rect(F(8.69, 15.84), F(8.69, 19.32), 0.5, 1.15, 1.3, 2.8)
    # end projections: door SE, window NW + attic vents in main gables
    B.ref = F(-1.5, -23.7)
    B.door(F(-6.0, -25.77), F(3.03, -25.77), 0.55, w=1.05, h0=0.4, h1=2.55, transom=False)
    B.rect(F(-6.0, -25.77), F(3.03, -25.77), 0.22, 1.1, 1.3, 2.7)
    B.ref = F(-0.3, 25.1)
    B.rect(F(2.35, 26.87), F(-2.94, 26.87), 0.5, 1.2, 1.3, 2.7, mullions=1)
    B.ref = F(-1.45, 1.0)
    B.rect(F(-8.4, -21.6), F(5.5, -21.6), 0.5, 0.8, 4.6, 5.7)   # SE attic
    B.rect(F(5.5, 23.7), F(-8.4, 23.7), 0.5, 0.8, 4.6, 5.7)     # NW attic
    B.ref = None

    # projecting timbered/screened entry porch SW (photos pp.1,3)
    rect_walls(-11.47, -7.26, -4.01, 3.1, 0.95, "wall", 0.0)  # solid lower siding
    gable(-11.47, -7.26, -4.01, 3.1, 2.95, 4.65, "u", 0.55)
    for v in (-3.85, -1.4, 1.05, 2.95):  # timber posts SW face
        post(-11.35, v, 0.95, 2.95, 0.17)
    for u in (-10.2, -8.9):  # posts on SE/NW screened sides
        post(u, -3.9, 0.95, 2.95, 0.17); post(u, 3.0, 0.95, 2.95, 0.17)
    B.ref = F(-9.35, -0.45)
    # screens (accent panels) SW + sides, door in SW gable end
    B.poly(F(-11.47, -4.01), F(-11.47, 3.1), 0.22, 2.6,
           [(-.5, 1.0), (.5, 1.0), (.5, 2.9), (-.5, 2.9)], "accent", 0.04)
    B.poly(F(-11.47, -4.01), F(-11.47, 3.1), 0.82, 2.2,
           [(-.5, 1.0), (.5, 1.0), (.5, 2.9), (-.5, 2.9)], "accent", 0.04)
    B.door(F(-11.47, -4.01), F(-11.47, 3.1), 0.53, w=1.0, h0=0.35, h1=2.6, transom=False)
    B.poly(F(-11.47, -4.01), F(-7.26, -4.01), 0.5, 3.6,
           [(-.5, 1.0), (.5, 1.0), (.5, 2.9), (-.5, 2.9)], "accent", 0.04)
    B.poly(F(-7.26, 3.1), F(-11.47, 3.1), 0.5, 3.6,
           [(-.5, 1.0), (.5, 1.0), (.5, 2.9), (-.5, 2.9)], "accent", 0.04)
    B.ref = None
    beam(-11.47, -4.01, -11.47, 3.1, 0.9, 1.02, "accent", 0.14)  # porch rail cap
    for i in range(3):  # porch steps
        beam(-11.85 - i * 0.34, -1.25, -11.85 - i * 0.34, 0.35, 0.0, 0.42 - i * 0.14, "trim", 0.36)
    # chimneys: brick on main ridge (photos) + tall boiler stack by ell (p.5)
    p = F(-1.45, -1.0)
    g.box("roof", [p[0], (6.2 + 8.05) / 2, -p[1]], [0.95, 1.85, 0.95])
    g.box("trim", [p[0], 8.02, -p[1]], [1.12, 0.14, 1.12])
    p = F(14.6, 9.6)
    g.box("roof", [p[0], 5.5, -p[1]], [1.25, 11.0, 1.25])
    g.box("trim", [p[0], 10.92, -p[1]], [1.45, 0.18, 1.45])
    return B

def main():
    B = build()
    result = write_model(REF, "Hospital", GERS, B,
        wall=[0.53, 0.49, 0.41, 1], roof=[0.46, 0.42, 0.37, 1],
        accent=[0.24, 0.27, 0.25, 1], eave=EAVE, total=11.0,
        note="Manual model from nomination Section 7 + Photos pp.1,3,5; Swiss Chalet 1-story horizontal siding, timbered screened entry porch, NE ell; PHOTOS SHOW GABLE ROOFS vs text 'hip roof' (flagged, photos followed); eave 3.55m/ridge 7.15m photo ratio, boiler stack 11.0m.",
        texture="clapboard")
    print(result)

if __name__ == "__main__":
    main()
