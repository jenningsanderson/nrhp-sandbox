#!/usr/bin/env python3
"""MANUAL bespoke model: Sacajawea Hotel, Three Forks (80002418).

Read nomination Section 7 (.cache-nrhp-text/80002418.txt) + viewed Photos
PDF pp.1,3,5,7,9 exterior (Main St elevation, looking south, E. Ash St
elevation, rear, original hotel/north wing) and pp.11,13,15 lobby
interiors, captions pp.2,4,6,8,10,12,14,16. NOT generic; no photo
textures.
Evidence: 1910 combination forming a "U" shaped plan: 2-1/2 story main
lobby building, northeast apartment wing (front half of moved 1882
Madison House), southeast private-dining/kitchen wing (back half) with
south dining wing; "gable roofed buildings and lapped wood siding with
a wrap-around porch veranda"; double-hung sash throughout, "palladian
windows on the gable ends of the main building"; veranda "supported by
groups of paired doric columns spaced approximately fourteen feet
apart", paneled base pedestals, centralized entrance with gabled
pediment, partially screened; "three dormers on either side of the
main building roof" (photo p.1: wide shed dormers, paired lights,
gambrel-profile main roof, HOTEL roof sign); south wing "simple gable
ended two story building" dining/kitchen/pantry; north wing "2-1/2
story, four gable ended roof building" (photo p.9: cross gable on north
face) with "similar pedimented portico over the front entry".
Orientation from captions + address points in Overture cache: Main St
west (photo p.1 looking east), Ash St south (p.5 looking north), north
wing entry north (p.9). Text compass for veranda ("east and north
sides") conflicts with captions; captions followed, veranda modeled on
west Main St front with end returns.
Footprint (Overture 2026-11-18.0, GERS c1b9c595-1dcb-43cb-9d2f-
fb5d148186c9, OSM w338548026): U plan 42.6 x 30.0 m, west spine,
north wing east to x=14.1, south wing east to x=13.9 with SE kitchen
to x=26.0, courtyard notch x[-2.5,14] y[1,8]. Main west wall inset
2.6 m for veranda within footprint outline (labeled); north portico
projects ~2 m beyond footprint north edge (labeled).
Heights: Overture height 7.39 m taken as main eave, gambrel ridge
10.59 m (manifest total); north wing eave 6.9/ridge 9.6, south wing
6.6/9.3, kitchen 5.2/7.6 from photos (estimates).
Palette: wall=white lapped siding, trim=cream columns/pediments,
accent=dark green-black window trim/belt, roof=dark shingle/glass.
Plan coords x=east, y=north, footprint centroid origin.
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'c1b9c595-1dcb-43cb-9d2f-fb5d148186c9','version':2,
  'outline':[[-111.5516838,45.8954677],[-111.552077,45.8954704],[-111.5520816,45.8952027],[-111.5515322,45.895199],[-111.5515312,45.895266],[-111.551688,45.8952671],[-111.5516872,45.8953293],[-111.5518996,45.8953307],[-111.5518987,45.8953943],[-111.5516849,45.8953928],[-111.5516838,45.8954677]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "80002418", "c1b9c595-1dcb-43cb-9d2f-fb5d148186c9"
EAVE, RIDGE = 7.39, 10.59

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
    def walls(x0, x1, y0, y1, h, mat="wall", h0=0.0):
        B.ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h, mat, h0, 0.0)
        B.ref = None
    def win(a, b, t, w, h0, h1, ref):
        """Sash window: dark trim surround (photo) + dark glass + muntin."""
        B.ref = ref
        B.poly(a, b, t, w + 0.22, [(-.5, h0 - .08), (.5, h0 - .08),
                                   (.5, h1 + .08), (-.5, h1 + .08)], "accent", 0.055)
        B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "roof", 0.075)
        B.poly(a, b, t, w, [(-.5, (h0 + h1) / 2 - .04), (.5, (h0 + h1) / 2 - .04),
                             (.5, (h0 + h1) / 2 + .04), (-.5, (h0 + h1) / 2 + .04)],
               "accent", 0.09)
        B.ref = None
    def belt(a, b, h, ref):
        B.ref = ref
        B.strip(a, b, h - 0.09, h + 0.09, "accent", 0.07)
        B.ref = None

    # ---------- main lobby building (west spine) ----------
    MX0, MX1, MY0, MY1 = -14.0, -2.54, -13.1, 16.49   # west wall inset for veranda
    walls(MX0, MX1, MY0, MY1, EAVE)
    # gambrel roof, ridge N-S: lower steep + upper shallow slopes, gable ends
    def gambrel(x0, x1, y0, y1, eave, mid_h, ridge_h, inset):
        cx = (x0 + x1) / 2
        for s, xe in [(-1, x0 - 0.35), (1, x1 + 0.35)]:
            xm = cx + s * ((x1 - x0) / 2 - inset)
            B.roof_quad("roof", ([xe, y0 - 0.3], eave), ([xe, y1 + 0.3], eave),
                        ([xm, y1 + 0.3], mid_h), ([xm, y0 - 0.3], mid_h))
            B.roof_quad("roof", ([xm, y0 - 0.3], mid_h), ([xm, y1 + 0.3], mid_h),
                        ([cx, y1 + 0.3], ridge_h), ([cx, y0 - 0.3], ridge_h))
        for y in (y0, y1):   # gable triangles
            g.triangle("wall", [x0, eave, -y], [x1, eave, -y], [cx, ridge_h, -y])
            # gambrel cheek triangles
            for s, xe in [(-1, x0), (1, x1)]:
                xm = cx + s * ((x1 - x0) / 2 - inset)
                g.triangle("wall", [xe, eave, -y], [xm, mid_h, -y], [cx, ridge_h, -y])
    gambrel(MX0, MX1, MY0, MY1, EAVE, 9.25, RIDGE, inset=1.55)
    # Palladian windows on gable ends (arched center + rectangular sides)
    for y, ref in [(MY1, [-8, 0]), (MY0, [-8, 0])]:
        a, b = [MX0, y], [MX1, y]
        B.ref = ref
        B.arch(a, b, 0.5, 1.15, 7.75, 9.85, mat="roof")
        B.poly(a, b, 0.5, 1.45, [(-.5, 7.62), (.5, 7.62), (.5, 7.78), (-.5, 7.78)],
               "accent", 0.09)
        B.ref = None
        win(a, b, 0.33, 0.85, 7.75, 9.25, ref)
        win(a, b, 0.67, 0.85, 7.75, 9.25, ref)
        # gable-end floors (south photo p.5: 3 upper; tall/small/tall ground)
        for t in (0.22, 0.5, 0.78):
            win(a, b, t, 1.0, 4.55, 6.55, ref)
        win(a, b, 0.2, 1.05, 1.35, 3.55, ref)
        win(a, b, 0.42, 0.7, 1.9, 2.9, ref)
        win(a, b, 0.62, 0.7, 1.9, 2.9, ref)
        win(a, b, 0.82, 1.05, 1.35, 3.55, ref)
        belt(a, b, 4.25, ref)
    # wide shed dormers, three per slope (text + p.1), paired lights
    for side, xf in [(-1, MX0 - 0.45), (1, MX1 + 0.45)]:
        for yc in (-8.2, 0.6, 9.2):
            x_back = xf - side * 2.7
            B.box("wall", min(xf, x_back), max(xf, x_back), yc - 1.65, yc + 1.65,
                  7.55, 9.05)
            B.roof_quad("roof", ([xf + side * 0.35, yc - 1.85], 9.0),
                        ([xf + side * 0.35, yc + 1.85], 9.0),
                        ([x_back, yc + 1.85], 9.55), ([x_back, yc - 1.85], 9.55))
            a, b = [xf, yc - 1.65], [xf, yc + 1.65]
            win(a, b, 0.32, 1.05, 7.8, 8.9, [-8.3, yc])
            win(a, b, 0.68, 1.05, 7.8, 8.9, [-8.3, yc])
    # HOTEL roof sign (p.1), blank panel on west slope
    B.box("accent", -12.7, -12.5, -0.6, 1.9, 10.55, 11.55)
    B.box("trim", -12.78, -12.72, -0.45, 1.75, 10.7, 11.4)
    B.box("accent", -12.68, -12.52, -0.3, -0.14, 9.6, 10.6)
    B.box("accent", -12.68, -12.52, 1.4, 1.56, 9.6, 10.6)
    # west facade fenestration: 11 upper openings (p.1), ground behind veranda
    a, b = [MX0, MY0], [MX0, MY1]   # t: 0 south -> 1 north
    for i, t in enumerate([0.09, 0.17, 0.25, 0.33, 0.455, 0.525, 0.61, 0.72, 0.80, 0.875, 0.94]):
        win(a, b, t, 0.72 if i in (1, 9) else 1.0, 4.85, 6.7, [-8, 1.7])
    belt(a, b, 4.55, [-8, 1.7])
    for t in (0.12, 0.25, 0.38, 0.66, 0.79, 0.92):
        win(a, b, t, 1.1, 1.5, 3.7, [-8, 1.7])
    B.ref = [-8, 1.7]
    B.door(a, b, 0.495, w=1.7, h0=0.95, h1=3.55, double=True, transom=True)
    B.ref = None
    # east (courtyard) facade windows
    a, b = [MX1, MY1], [MX1, MY0]
    for t in (0.18, 0.38, 0.58, 0.78):
        win(a, b, t, 1.0, 4.85, 6.7, [-8, 1.7])
        win(a, b, t, 1.0, 1.5, 3.7, [-8, 1.7])

    # ---------- veranda (west front + end returns) ----------
    VX = -16.64
    B.box("trim", VX, MX0, MY0 + 0.4, MY1 - 0.4, 0.72, 0.95)          # deck
    B.box("accent", VX, VX + 0.25, MY0 + 0.4, MY1 - 0.4, 0.0, 0.72)   # lattice base
    B.roof_quad("roof", ([VX - 0.3, MY0 + 0.1], 4.05), ([VX - 0.3, MY1 - 0.1], 4.05),
                ([MX0 + 0.2, MY1 - 0.1], 4.75), ([MX0 + 0.2, MY0 + 0.1], 4.75))
    # paired Doric columns ~14 ft apart on paneled pedestals
    yc = MY0 + 1.6
    while yc < MY1 - 1.0:
        for s in (-0.34, 0.34):
            B.column(VX + 0.42, yc + s, 1.25, 4.05, r=0.17, mat="trim")
        B.box("trim", VX + 0.08, VX + 0.78, yc - 0.62, yc + 0.62, 0.95, 1.25)
        yc += 4.27
    # screened section, south portion (text: partially screened)
    B.box("trim", VX + 0.3, VX + 0.4, MY0 + 2.0, MY0 + 8.0, 1.25, 3.6)
    # central pedimented entry + steps
    B.ref = [-8, 1.7]
    a, b = [VX - 0.3, MY0], [VX - 0.3, MY1]
    tc = (1.7 - MY0) / (MY1 - MY0)
    B.poly(a, b, tc, 4.6, [(-.5, 4.08), (.5, 4.08), (0, 5.25)], "trim", 0.05)
    B.poly(a, b, tc, 4.6, [(-.5, 3.88), (.5, 3.88), (.5, 4.1), (-.5, 4.1)], "trim", 0.06)
    B.steps(a, b, tc, w=3.2, top=0.95, n=4)
    B.ref = None
    # end returns (short, both ends p.1)
    for y in (MY0 + 0.4, MY1 - 0.4):
        B.box("trim", VX, MX1 + 2.2, min(y, y + (2.6 if y < 0 else -2.6)),
              max(y, y + (2.6 if y < 0 else -2.6)), 0.72, 0.95)

    # ---------- north wing (apartment, cross-gabled) ----------
    NX0, NX1, NY0, NY1, NE, NR = MX1, 14.09, 7.91, 16.19, 6.9, 9.6
    walls(NX0, NX1, NY0, NY1, NE)
    B.gable(NX0, NX1, NY0, NY1, NE, NR, axis="x", over=0.35, gable_mat="wall")
    # cross gable on north face, center x=5.8 (p.9)
    for s in (-1, 1):
        B.roof_quad("roof", ([5.8 + s * 3.4, NY1 + 0.3], NE), ([5.8 + s * 3.4, 10.5], NE),
                    ([5.8, 10.5], NR - 0.15), ([5.8, NY1 + 0.3], NR - 0.15))
    g.triangle("wall", [2.4, NE, -NY1], [9.2, NE, -NY1], [5.8, NR - 0.15, -NY1])
    a, b = [NX0, NY1], [NX1, NY1]
    win(a, b, (5.8 - NX0) / (NX1 - NX0), 0.95, 7.35, 8.9, [5.8, 12])
    for x in (-0.5, 2.8, 8.8, 12.2):
        win(a, b, (x - NX0) / (NX1 - NX0), 1.0, 4.35, 6.25, [5.8, 12])
    for x in (-0.5, 2.8, 9.6, 12.2):
        win(a, b, (x - NX0) / (NX1 - NX0), 1.0, 1.35, 3.45, [5.8, 12])
    belt(a, b, 4.05, [5.8, 12])
    # pedimented portico over north entry (projects beyond footprint)
    B.box("trim", 3.9, 7.7, NY1, NY1 + 2.1, 0.72, 0.95)
    for x in (4.25, 7.35):
        B.column(x, NY1 + 1.75, 0.95, 3.7, r=0.16, mat="trim")
    B.gable(3.75, 7.85, NY1 - 0.2, NY1 + 2.25, 3.7, 4.75, axis="y", over=0.15,
            gable_mat="trim")
    B.ref = [5.8, 12]
    B.door(a, b, (5.8 - NX0) / (NX1 - NX0), w=1.25, h0=0.95, h1=3.35, transom=True)
    B.steps([3.9, NY1 + 2.1], [7.7, NY1 + 2.1], 0.5, w=2.2, top=0.95, n=4)
    B.ref = None
    # east gable + south courtyard faces
    a, b = [NX1, NY0], [NX1, NY1]
    for t in (0.32, 0.68):
        win(a, b, t, 0.95, 4.35, 6.25, [5.8, 12])
        win(a, b, t, 0.95, 1.35, 3.45, [5.8, 12])
    win(a, b, 0.5, 0.85, 7.3, 8.6, [5.8, 12])
    a, b = [NX1, NY0], [NX0, NY0]
    for t in (0.2, 0.45, 0.7, 0.9):
        win(a, b, t, 1.0, 4.35, 6.25, [5.8, 12])
        win(a, b, t, 1.0, 1.35, 3.45, [5.8, 12])
    B.chimney(11.5, 12.05, 8.2, 10.05, w=0.65)

    # ---------- south dining wing + SE kitchen ----------
    SX0, SX1, SY0, SY1, SE_, SR = MX1, 13.92, -13.51, 0.89, 6.6, 9.3
    walls(SX0, SX1, SY0, SY1, SE_)
    B.gable(SX0, SX1, SY0, SY1, SE_, SR, axis="x", over=0.35, gable_mat="wall")
    a, b = [SX0, SY0], [SX1, SY0]     # south face: tall windows both floors p.5
    for x in (-0.5, 2.6, 5.7, 8.8, 11.9):
        win(a, b, (x - SX0) / (SX1 - SX0), 1.0, 4.15, 6.05, [5.7, -6.3])
        win(a, b, (x - SX0) / (SX1 - SX0), 1.0, 1.25, 3.35, [5.7, -6.3])
    belt(a, b, 3.85, [5.7, -6.3])
    a, b = [SX1, SY1], [SX0, SY1]     # north courtyard face
    for t in (0.18, 0.42, 0.66, 0.88):
        win(a, b, t, 1.0, 4.15, 6.05, [5.7, -6.3])
        win(a, b, t, 1.0, 1.25, 3.35, [5.7, -6.3])
    a, b = [SX1, -5.98], [SX1, SY1]   # east wall north part (pantry step)
    win(a, b, 0.5, 0.95, 4.15, 6.0, [5.7, -6.3])
    win(a, b, 0.5, 0.95, 1.25, 3.3, [5.7, -6.3])
    # kitchen SE block, lower
    KX0, KX1, KY0, KY1, KE, KR = 13.85, 26.0, -13.51, -5.98, 5.2, 7.6
    walls(KX0, KX1, KY0, KY1, KE)
    B.gable(KX0, KX1, KY0, KY1, KE, KR, axis="x", over=0.3, gable_mat="wall")
    a, b = [KX0, KY0], [KX1, KY0]
    for x in (16.5, 20.0, 23.5):
        win(a, b, (x - KX0) / (KX1 - KX0), 1.0, 1.3, 3.3, [19.9, -9.7])
        win(a, b, (x - KX0) / (KX1 - KX0), 0.9, 3.9, 4.9, [19.9, -9.7])
    a, b = [KX1, KY0], [KX1, KY1]
    for t in (0.35, 0.68):
        win(a, b, t, 0.95, 1.3, 3.3, [19.9, -9.7])
    win(a, b, 0.5, 0.8, 5.6, 6.8, [19.9, -9.7])
    a, b = [KX1, KY1], [KX0, KY1]
    for t in (0.3, 0.65):
        win(a, b, t, 0.95, 1.3, 3.3, [19.9, -9.7])
    B.chimney(21.5, -9.75, 6.4, 8.15, w=0.65)
    return B

if __name__ == "__main__":
    write_model(REF, "Sacajawea Hotel", GERS, build(),
                [0.90, 0.88, 0.82, 1],    # white lapped siding (photos)
                [0.34, 0.32, 0.30, 1],    # dark shingle / glass
                [0.20, 0.24, 0.22, 1],    # dark trim (photos)
                EAVE, RIDGE,
                "Manual model from nomination Section 7 + Photos pp.1,3,5,7,9; "
                "main eave 7.39m Overture height, gambrel ridge 10.59m, "
                "north/south wing and kitchen heights from photos. Veranda "
                "west Main St front per captions (text compass conflicts); "
                "main west wall inset for veranda within footprint, north "
                "portico projects beyond footprint edge.",
                texture="clapboard")
