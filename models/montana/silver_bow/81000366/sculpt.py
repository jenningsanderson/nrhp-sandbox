#!/usr/bin/env python3
"""MANUAL bespoke model: Silver Bow County Poor Farm Hospital (81000366).

Read Section 7 + Photos PDF pp.1-6 (photos odd, captions even).
Evidence: "2-1/2 story brick structure on an elevated base... rectangular
building sitting parallel to Continental Drive on the east side of the
street... built in three main sections: the central (original) section and
virtually identical additions built onto the north and south ends. The
central section, built in 1902, is brick bearing wall construction on a
granite base. The red brick is layed up in American bond and features terra
cotta string courses in rope and egg and dart designs. The symmetric front
facade features a brick arched entry porch to the first floor, which is
original, and a glass enclosed porch above, which was built in the late
1930's. The rear, or east, facade has a wood porch which was built by the
Works Progress Administration... Window openings have granite sills and
brick jack arch heads. The wood shingled roof is a multi-ridge hipped roof
with gables over the front and rear entries. Each gable end has a set of
windows in the Palladian motif. The roof is punctured by corbelled brick
chimneys and hipped dormers." "north wing has a small brick arched entry
porch on its north side... south wing has a wood frame garage and glass
enclosed porch on its south side... shortly after World War II."
"Tubular fire escapes were added on both the east and west sides at the
south end. A passenger/freight elevator was installed... An elevator tower
sits on the roof."
Photos: p.3 west facade (5-arch brick porch, glass porch above ~9 lights,
central gable Palladian, wide hipped 3-light dormers, stone basement,
string courses, tall north chimney, elevator tower, tubular slide chute
descending south wing); p.1 west oblique; p.5 SE corner (south glass
porch over garage, east wood porch, chimneys, slide).
FOOTPRINT: GERS 56.6 (N-S) x 15.25 m (E-W), front west; ~1 deg axis
ignored, modeled axis-aligned. Local x=east, y=north.
No generator, no photo textures.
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
from manual_lib import Builder, footprint, P, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'9e5c2815-4edf-43c4-a63b-afc4915f2d91','version':2,
  'outline':[[-112.4864411,45.9846178],[-112.4866382,45.9846155],[-112.4866255,45.9841039],[-112.4864284,45.9841063],[-112.4864411,45.9846178]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "81000366", "9e5c2815-4edf-43c4-a63b-afc4915f2d91"
EAVE, RIDGE = 8.6, 11.7
HX, HY = 7.62, 28.3

def build():
    pts, _ = footprint(GERS)
    B = Builder([[-HX, -HY], [HX, -HY], [HX, HY], [-HX, HY]]); g = B.g
    west = ([-HX, HY], [-HX, -HY]); east = ([HX, -HY], [HX, HY])
    north = ([HX, HY], [-HX, HY]); south = ([-HX, -HY], [HX, -HY])
    for a, b in (west, east, north, south):
        B.wall(a, b, 1.6, "trim")                    # granite/concrete base
        B.strip(a, b, 1.6, 1.82, "trim", 0.14)       # watertable
        B.wall(a, b, EAVE, "wall", 1.82)
        B.strip(a, b, 5.05, 5.28, "trim", 0.1)       # terra-cotta string course
        B.strip(a, b, EAVE - 0.35, EAVE, "trim", 0.18)  # eaves course
    # section joints (center 1902 vs wings) as shallow pilaster strips W+E
    for a, b in (west, east):
        for y in (-9.5, 9.5):
            t = (HY - y) / (2 * HY) if a is west[0] else (y + HY) / (2 * HY)
            B.poly(a, b, t, 0.55, [(-.5, 1.82), (.5, 1.82), (.5, EAVE), (-.5, EAVE)], "wall", 0.09)
    # multi-ridge hipped main roof, ridge N-S
    B.hip(-HX, HX, -HY, HY, EAVE, RIDGE, inset=5.6, over=0.42)

    def cross_gable(sgn):
        # gable over front (west, sgn=-1) / rear (east) entry
        xf, xb = sgn * (HX + 1.55), sgn * 1.5
        for ys in (-6.6, 6.6):  # roof slopes
            g.quad("roof", P([xf, ys], EAVE), P([xb, ys], EAVE),
                   P([xb, 0], 11.95), P([xf, 0], 11.95), u=3, v=2)
        g.triangle("wall", P([xf, -6.6], EAVE), P([xf, 6.6], EAVE), P([xf, 0], 11.95))
        a, b = [xf, 6.6], [xf, -6.6]
        if sgn > 0: a, b = b, a
        # Palladian motif: arched center + sidelights
        B.arch(a, b, 0.5, 1.15, 9.15, 11.05)
        B.rect(a, b, 0.5 - 1.25 / 13.2, 0.75, 9.15, 10.55)
        B.rect(a, b, 0.5 + 1.25 / 13.2, 0.75, 9.15, 10.55)
    cross_gable(-1); cross_gable(1)

    def dormer(sgn, yc, wide=3.6):
        xf, xb = sgn * (HX + 0.15), sgn * (HX - 2.3)
        B.box("wall", min(xf, xb), max(xf, xb), yc - wide / 2, yc + wide / 2, 8.3, 10.25)
        # hipped cap
        g.quad("roof", P([xf, yc - wide / 2 - 0.25], 10.25), P([xf, yc + wide / 2 + 0.25], 10.25),
               P([xb, yc + wide / 4], 11.0), P([xb, yc - wide / 4], 11.0), u=2, v=1)
        for ys in (yc - wide / 2 - 0.25, yc + wide / 2 + 0.25):
            g.triangle("roof", P([xf, ys], 10.25), P([xb, yc + (wide / 2) * (1 if ys > yc else -1)], 10.25),
                       P([xb, yc + (wide / 4) * (1 if ys > yc else -1)], 11.0))
        a, b = [xf, yc + wide / 2], [xf, yc - wide / 2]
        if sgn > 0: a, b = b, a
        for t in (0.22, 0.5, 0.78): B.rect(a, b, t, 0.8, 8.7, 9.85)
    for yc in (-21.5, -14.0, 14.0, 21.5):
        dormer(-1, yc); dormer(1, yc)
    dormer(-1, -26.2, 2.2); dormer(-1, 26.2, 2.2)

    # corbelled brick chimneys + elevator tower (p.3/p.5)
    for (cx, cy, top) in ((0, 24.5, 13.6), (-1.5, 8.0, 12.9), (1.0, -12.0, 12.9), (0, -23.5, 13.2)):
        B.box("wall", cx - 0.55, cx + 0.55, cy - 0.55, cy + 0.55, RIDGE - 1.2, top)
        B.box("trim", cx - 0.72, cx + 0.72, cy - 0.72, cy + 0.72, top - 0.35, top - 0.12)
    B.box("wall", -1.7, 1.7, -1.7, 1.7, 10.9, 13.15)       # elevator tower
    B.hip(-1.7, 1.7, -1.7, 1.7, 13.15, 13.85, inset=1.15, over=0.3)

    # west arched entry porch (5 arches) + glass porch above (p.3)
    px = -HX - 1.85
    B.box("wall", px, -HX, -5.6, 5.6, 1.6, 4.95)
    a, b = [px, 5.6], [px, -5.6]
    for i in range(5):
        B.arch(a, b, 0.12 + i * 0.19, 1.55, 1.95, 4.55)
    B.door(a, b, 0.5, w=1.5, h0=1.6, h1=4.1, double=True, transom=False)
    B.box("trim", px - 0.15, -HX, -5.85, 5.85, 4.95, 5.22)  # porch deck band
    B.box("accent", px + 0.12, -HX, -5.35, 5.35, 5.22, 7.45)  # glass enclosed porch
    a, b = [px + 0.12, 5.35], [px + 0.12, -5.35]
    for i in range(10):
        B.poly(a, b, 0.05 + i * 0.1, 0.09, [(-.5, 5.22), (.5, 5.22), (.5, 7.45), (-.5, 7.45)], "trim", 0.05)
    B.box("roof", px - 0.3, -HX + 0.4, -5.95, 5.95, 7.45, 7.82)
    B.steps([px, 2.0], [px, -2.0], 0.5, w=3.2, top=1.6, n=6)

    # east WPA wood porch (text; p.5 glimpse)
    B.box("trim", HX, HX + 1.7, -5.0, 5.0, 1.45, 1.7)
    B.box("roof", HX - 0.2, HX + 1.95, -5.3, 5.3, 4.75, 5.05)
    for y in (-4.8, -2.4, 0, 2.4, 4.8):
        B.column(HX + 1.55, y, 1.7, 4.75, r=0.11)
    B.door(east[0], east[1], 0.5, w=1.5, h0=1.6, h1=4.15, double=True, transom=False)

    # wing fenestration W+E: tall 1/1, granite sills/jack arches; basement lights
    for a, b, is_west in ((west[0], west[1], True), (east[0], east[1], False)):
        for y in (-25.8, -22.2, -18.6, -15.0, -11.4, 11.4, 15.0, 18.6, 22.2, 25.8):
            t = (HY - y) / (2 * HY) if is_west else (y + HY) / (2 * HY)
            for h0, h1 in ((2.35, 4.75), (5.85, 8.05)):
                B.rect(a, b, t, 1.05, h0, h1, mullions=1)
            B.rect(a, b, t, 0.95, 0.45, 1.35)
        for y in (-7.6, 7.6):  # center-section flanking windows
            t = (HY - y) / (2 * HY) if is_west else (y + HY) / (2 * HY)
            B.rect(a, b, t, 1.05, 5.85, 8.05, mullions=1)
            B.rect(a, b, t, 0.95, 0.45, 1.35)
    # end elevations
    for a, b in (north, south):
        for t in (0.24, 0.5, 0.76):
            B.rect(a, b, t, 1.05, 2.35, 4.75, mullions=1)
            B.rect(a, b, t, 1.05, 5.85, 8.05, mullions=1)
            B.rect(a, b, t, 0.95, 0.45, 1.35)
    # north small brick arched entry porch
    B.box("wall", -1.5, 1.5, HY, HY + 1.35, 1.6, 4.35)
    B.arch([-1.5, HY + 1.35], [1.5, HY + 1.35], 0.5, 1.35, 1.7, 3.95)
    B.box("roof", -1.75, 1.75, HY - 0.2, HY + 1.6, 4.35, 4.68)
    B.steps([-1.6, HY + 1.35], [1.6, HY + 1.35], 0.5, w=2.2, top=1.6, n=5)
    # south wood-frame garage + glass porch (p.5)
    B.box("trim", -3.4, 3.4, -HY - 2.6, -HY, 0.0, 2.5)
    B.box("accent", -3.15, 3.15, -HY - 2.45, -HY, 2.5, 4.55)
    a, b = [-3.15, -HY - 2.45], [3.15, -HY - 2.45]
    for i in range(7):
        B.poly(a, b, 0.07 + i * 0.145, 0.09, [(-.5, 2.5), (.5, 2.5), (.5, 4.55), (-.5, 4.55)], "trim", 0.05)
    B.box("roof", -3.7, 3.7, -HY - 2.9, -HY + 0.3, 4.55, 4.9)
    B.poly(a, b, 0.5, 3.4, [(-.5, 0.05), (.5, 0.05), (.5, 2.3), (-.5, 2.3)], "accent", 0.06)

    # tubular fire-escape slides, south end W+E (p.3/p.5): segmented tube
    for sgn in (-1, 1):
        for i in range(22):
            f = i / 21
            x = sgn * (HX + 0.7 + 2.6 * f); y = -15.5 - 7.5 * f; h = 9.3 - 8.6 * f
            B.box("trim", x - 0.36, x + 0.36, y - 0.36, y + 0.36, h - 0.36, h + 0.36)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Silver Bow County Poor Farm Hospital", GERS, B,
                [0.53, 0.28, 0.22, 1], [0.27, 0.26, 0.25, 1], [0.15, 0.18, 0.21, 1],
                EAVE, 13.85,
                "Manual bespoke from Section 7 + Photos pp.1,3,5 viewed. GERS footprint 56.6x15.25m N-S, front "
                "west (approx 1deg axis ignored). Center 1902 + virtually identical N/S wings, red brick American "
                "bond on granite base, terra-cotta string courses, 5-arch brick entry porch + late-1930s glass "
                "porch above, central cross-gables W+E with Palladian windows, multi-ridge hipped roof, wide "
                "hipped dormers, corbelled chimneys, roof elevator tower, east WPA wood porch, north arched entry "
                "porch, south garage+glass porch, tubular fire-escape slides both sides south end. Eave 8.6/ridge "
                "11.7m by photo (Overture ML 6.96 is below eave). No generic generator, no photo textures.",
                texture="brick")
