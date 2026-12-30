#!/usr/bin/env python3
"""MANUAL bespoke model: I.O.O.F. Hall, Stevensville (91000747).

Read nomination Section 7 + continuation (.cache-nrhp-text/91000747.txt)
and viewed Photos PDF pp.1,3,5 + captions pp.2,4,6 (cache-first, no NPS
fetch). NOT the generic generator; no photo textures.
Evidence: "two-story, brick, rectangular (42'x100'), two-part commercial
block, with a built-up roof"; principal (east) facade narrow south stair
bay + wide north bay divided by full-height pilaster matching corners;
"high relief brick corbelling", raised parapet center with legend
"I.O.O.F.", "tiny sixteen brick pilasters (two in the south section, 14
in the north)"; five evenly-spaced 1-over-1 upper windows north section
+ matching south-bay window, flat brick arches, concrete sills,
horizontal end-brick bands below; south ground double glazed doors +
pair of transoms; north ground extra-tall garage door under split-shake
awning, row of four transoms + second awning, entrance near center,
large multi-light three-part window south of door; south wall upper four
1-over-1 segmental-arch windows (three west plywood-covered), ground
party wall; west rear two upper windows (north plywood), paneled door
extreme north opening to wooden fire escape diagonally to ground, ground
five-paneled door north of center, three windows (one north, two south),
three infilled segmental arches; north wall upper four windows (three
plywood), ground west half two fixed windows. Section 8: unusual
"turtleback" roof (photo p.5 shallow curve behind parapet).
Footprint: Overture GERS 800e1dea-854c-4bf8-9075-28e4b6bf9e77 (OSM
w1305122845), a 30.62 x 12.55 m rectangle = 100.5 x 41.2 ft, matching
text 42'x100' - no footprint mismatch (match itself provisional in
manifest, coordinator's call). Local frame: u = metres west from east
(Main St) facade, w = metres north from south wall. Heights: no Overture
height; parapet 9.4 m / raised center 10.0 m from two commercial stories
+ photo p.3 proportion (labeled inference). Palette: medium red brick,
concrete trim, dark glass/doors, asphalt roof; plywood covers in trim.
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
 {'gersId':'800e1dea-854c-4bf8-9075-28e4b6bf9e77','version':1,
  'outline':[[-114.0936644,46.5105687],[-114.0939232,46.5106021],[-114.0939536,46.5104905],[-114.0938182,46.5104731],[-114.0935607,46.5104399],[-114.0935303,46.5105514],[-114.0936644,46.5105687]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "91000747", "800e1dea-854c-4bf8-9075-28e4b6bf9e77"
PARAPET, RAISED, ROOF_TOP = 9.4, 10.0, 9.75
D, W = 30.62, 12.55  # depth west, width north (footprint = text dims)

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
    # frame: origin SE corner pts[4]; u west, w north
    o = pts[4]
    ux, uy = pts[3][0] - o[0], pts[3][1] - o[1]
    L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    wx, wy = -uy, ux  # north-ish (check: facade pts[5] is north of pts[4])
    if (pts[5][0] - o[0]) * wx + (pts[5][1] - o[1]) * wy < 0:
        wx, wy = -wx, -wy
    def F(u, w): return [o[0] + ux * u + wx * w, o[1] + uy * u + wy * w]
    C = F(D / 2, W / 2)
    def face(a, b):
        B.ref = C; return F(*a), F(*b)
    def walls(h, mat="wall", h0=0.0, off=0.0):
        B.ref = C
        for a, b in [((0, 0), (D, 0)), ((D, 0), (D, W)), ((D, W), (0, W)), ((0, W), (0, 0))]:
            B.wall(F(*a), F(*b), h, mat, h0, off)
        B.ref = None
    def strip_face(a, b, h0, h1, mat, off):
        B.ref = C; B.strip(F(*a), F(*b), h0, h1, mat, off); B.ref = None
    def beam(u0, w0, u1, w1, h0, h1, mat="trim", thick=0.14):
        # horizontal box between two plan points (fire escape / awning edge)
        a, b = F(u0, w0), F(u1, w1)
        cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        yaw = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        g.box(mat, [cx, (h0 + h1) / 2, -cy],
              [math.hypot(b[0] - a[0], b[1] - a[1]), h1 - h0, thick], yaw=yaw)

    # main brick block + concrete foundation band
    walls(0.45, "trim")
    walls(PARAPET, "wall", 0.45)
    # parapet cap + corbelled bands on east facade
    walls(PARAPET + 0.12, "wall", PARAPET - 0.35, 0.10)
    E = face((0, W), (0, 0))  # east facade, t: north->south
    def et(w): return (W - w) / W  # t along E for w metres north of south wall
    for h0, h1, off in [(8.55, 8.95, 0.14), (7.95, 8.25, 0.10), (4.55, 4.85, 0.10)]:
        strip_face((0, 0), (0, W), h0, h1, "wall", off)
    # raised parapet center (legend panel; lettering not modeled)
    strip_face((0, 3.4), (0, 9.2), PARAPET, RAISED, "wall", 0.06)
    strip_face((0, 3.4), (0, 9.2), RAISED - 0.14, RAISED, "trim", 0.12)
    B.ref = C
    B.poly(*E, et(6.3), 4.6, [(-.5, 9.52), (.5, 9.52), (.5, 9.88), (-.5, 9.88)], "wall", 0.13)
    # sixteen tiny parapet pilasters: 2 south section, 14 north
    for w in (0.9, 2.3):
        B.poly(*E, et(w), 0.22, [(-.5, 8.3), (.5, 8.3), (.5, 9.35), (-.5, 9.35)], "wall", 0.23)
    for i in range(14):
        w = 3.75 + i * (8.35 / 13)
        B.poly(*E, et(w), 0.22, [(-.5, 8.3), (.5, 8.3), (.5, 9.35), (-.5, 9.35)], "wall", 0.23)
    # full-height pilasters: corners + bay divider at w=3.2
    for w in (0.28, 3.2, W - 0.28):
        B.poly(*E, et(w), 0.55, [(-.5, 0.45), (.5, 0.45), (.5, 9.4), (-.5, 9.4)], "wall", 0.17)
    B.ref = None

    # east upper windows: 1 south bay + 5 north bay, flat arches/sills
    B.ref = C
    for w in [1.65] + [4.35 + i * 1.72 for i in range(5)]:
        B.rect(*E, et(w), 1.05, 5.7, 7.7)
        B.poly(*E, et(w), 1.25, [(-.5, 7.82), (.5, 7.82), (.5, 8.02), (-.5, 8.02)], "wall", 0.12)
    # south bay ground: double glazed doors + pair of transoms
    B.door(*E, et(1.65), w=1.7, h0=0.15, h1=2.75, double=True, transom=False)
    for dw in (-0.45, 0.45):
        B.rect(*E, et(1.65 + dw), 0.8, 2.95, 3.75)
    # north bay ground: three-part multi-light window, entrance, garage door
    B.rect(*E, et(4.55), 1.9, 0.85, 3.15, mullions=2)
    B.door(*E, et(6.6), w=1.05, h0=0.15, h1=2.6, transom=True)
    B.poly(*E, et(10.15), 3.1, [(-.5, 0.1), (.5, 0.1), (.5, 3.85), (-.5, 3.85)], "trim", 0.06)
    B.poly(*E, et(10.15), 2.85, [(-.5, 0.15), (.5, 0.15), (.5, 3.7), (-.5, 3.7)], "accent", 0.09)
    for i in range(4):  # horizontal garage-door panels
        B.poly(*E, et(10.15), 2.85, [(-.5, 0.85 + i * 0.72), (.5, 0.85 + i * 0.72),
                                     (.5, 0.93 + i * 0.72), (-.5, 0.93 + i * 0.72)], "trim", 0.11)
    for i in range(4):  # transom row south wall -> garage door
        B.rect(*E, et(4.1 + i * 1.05), 0.9, 3.45, 4.15)
    B.ref = None
    # split-shake awnings (sloped slabs on brackets): over garage + transoms
    for w0, w1, h in [(8.35, 12.0, 4.15), (3.5, 7.6, 3.35)]:
        a, b = F(-0.95, w0), F(-0.95, w1)
        c, d = F(0.05, w1), F(0.05, w0)
        B.roof_quad("roof", (a, h - 0.45), (b, h - 0.45), (c, h), (d, h))
        beam(-0.95, w0, -0.95, w1, h - 0.62, h - 0.42, "accent", 0.1)

    # south wall (w=0): upper 4 segmental windows, 3 west plywood; ground party
    S = face((0, 0), (D, 0)); B.ref = C
    for i, u in enumerate((6.5, 13.0, 19.5, 26.0)):
        mat = "accent" if i == 0 else "trim"  # plywood-covered west three
        B.arch(*S, u / D, 0.95, 5.55, 7.8, mat=mat)
    B.ref = None
    # north wall (w=W): upper 4 (3 plywood), ground west-half 2 fixed
    N = face((D, W), (0, W)); B.ref = C
    for i, u in enumerate((6.5, 13.0, 19.5, 26.0)):
        mat = "accent" if i == 0 else "trim"
        B.arch(*N, (D - u) / D, 0.95, 5.55, 7.8, mat=mat)
    for u in (21.5, 26.5):
        B.rect(*N, (D - u) / D, 0.95, 1.5, 2.9)
    B.ref = None
    # west rear (u=D): upper 2 + north door, ground door + 3 windows + infills
    R = face((D, 0), (D, W)); B.ref = C
    B.arch(*R, 3.4 / W, 0.95, 5.55, 7.8)
    B.arch(*R, 7.6 / W, 0.95, 5.55, 7.8, mat="trim")  # north plywood
    B.door(*R, 11.3 / W, w=0.95, h0=4.95, h1=7.15, transom=False)
    B.door(*R, 8.6 / W, w=0.95, h0=0.15, h1=2.5, transom=False)  # north of center
    for w in (10.6, 5.2, 2.4):
        B.arch(*R, w / W, 0.95, 1.35, 3.35)
    for w in (9.7, 6.6, 3.7):  # infilled historic openings, arch outline only
        B.poly(*R, w / W, 1.15, [(-.5, 0.5), (.5, 0.5), (.5, 3.1), (0, 3.55), (-.5, 3.1)], "wall", 0.05)
    B.ref = None
    # wooden fire escape: landing at upper north door, diagonal stair to ground
    beam(D + 0.95, 10.4, D + 0.95, 12.3, 4.82, 4.95, "accent", 0.9)
    for i in range(11):  # treads descending southward (photo p.5)
        w = 10.6 - i * 0.62; h = 4.75 - i * 0.44
        beam(D + 0.55, w, D + 1.35, w, h - 0.09, h, "accent", 0.55)
    for uu in (D + 0.55, D + 1.35):  # sloped stringers + handrail planes
        g.quad("accent", P(F(uu, 11.0), 4.55), P(F(uu, 4.0), 0.15),
               P(F(uu, 4.0), 0.45), P(F(uu, 11.0), 4.85))
        g.quad("accent", P(F(uu, 11.0), 5.75), P(F(uu, 4.0), 1.35),
               P(F(uu, 4.0), 1.47), P(F(uu, 11.0), 5.87))
    for i in range(7):  # balusters tread->handrail
        w = 10.6 - i * 1.05; h = 4.75 - i * 0.66
        p = F(D + 1.35, w)
        g.box("accent", [p[0], h + 0.5, -p[1]], [0.07, 1.0, 0.07])
    # turtleback built-up roof: shallow barrel across width, behind parapet
    seg = 7
    for i in range(seg):
        w0 = 0.35 + i * (W - 0.7) / seg; w1 = 0.35 + (i + 1) * (W - 0.7) / seg
        def rh(w): return 8.95 + (ROOF_TOP - 8.95) * (1 - ((w - W / 2) / (W / 2)) ** 2)
        B.roof_quad("roof", (F(0.35, w0), rh(w0)), (F(D - 0.35, w0), rh(w0)),
                    (F(D - 0.35, w1), rh(w1)), (F(0.35, w1), rh(w1)))
    return B

def main():
    B = build()
    result = write_model(REF, "IOOF Hall", GERS, B,
        wall=[0.63, 0.39, 0.29, 1], roof=[0.40, 0.36, 0.31, 1],
        accent=[0.16, 0.19, 0.23, 1], eave=PARAPET, total=RAISED,
        note="Manual model from nomination Section 7 + Photos pp.1,3,5; footprint 30.62x12.55m matches text 42'x100'; parapet 9.4m/raised center 10.0m by story heights + photo ratio (no Overture height); turtleback roof behind parapet.",
        texture="brick")
    print(result)

if __name__ == "__main__":
    main()
