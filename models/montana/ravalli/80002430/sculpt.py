#!/usr/bin/env python3
"""MANUAL bespoke: Brooks Hotel (80002430), Corvallis, 1894 Queen Anne.
Read S7 + Photos pp.1,3,5 (captions: NW corner view; SE view showing 1917
addition; NE view; remaining pages interiors).
Evidence: 2.5-story wood Queen Anne, white+yellow paint, irregular massing,
protruding gables W/N/S, circular+polygonal turrets, projecting upper bays,
balustrades, two A-roofed porches; high sandstone foundation; curvilinear
bargeboards/finials on steeply pitched shingled roof; front (north) gable
second-story projecting bay; south half-hexagonal 2-story bay with tent
roof, upper open porch w/ turned columns+spindle ornament; L-shaped gabled
porch at NW entrance corner, conical tower above porch at corner, small
balustrade + balcony over porch, band of small 9/1 stained-glass windows
encircling tower attic; white pine clapboard alternated with scalloped
shingling; stained glass outlining upper windows; 1917 large back (east)
porch with two bedrooms above (photos pp.3,5: plain east gable wing,
screened porch below, brick chimney).
Footprint: Overture/OSM 16.6x11.1m, SE notch; tower+porch occupy NW
corner inside footprint, main block inset W/N, east wing+screened porch
fill NE protrusion, south hex bay flush with south footprint edge.
Heights by photo proportion: eave 7.1m, main ridge 10.6m, tower cone apex
13.6m + finial 14.1m; Overture ML 5.33m is a mean, rejected as eave.
Plan x=east, y=north. Trim material = yellow paint accents.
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
 {'gersId':'50974928-6cfd-46f8-9219-887d5f323802','version':2,
  'outline':[[-114.113173,46.3127371],[-114.1131714,46.3128038],[-114.1133041,46.3128053],[-114.1133042,46.3128016],[-114.1133846,46.3128026],[-114.113387,46.312707],[-114.113218,46.312705],[-114.1132172,46.3127376],[-114.113173,46.3127371]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002430", "50974928-6cfd-46f8-9219-887d5f323802"
EAVE, RIDGE, TOTAL = 7.1, 10.6, 14.1
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block x[-5.6,5.1] y[-4.9,3.3]
    X0, X1, Y0, Y1 = -5.6, 5.1, -4.9, 3.3
    faces = {"west": ([X0, Y1], [X0, Y0]), "south": ([X0, Y0], [X1, Y0]),
             "east": ([X1, Y0], [X1, Y1]), "north": ([X1, Y1], [X0, Y1])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.07)        # sandstone foundation
        B.strip(seg[0], seg[1], 3.72, 4.18, "trim", 0.06)    # scalloped shingle band
        B.strip(seg[0], seg[1], 6.82, EAVE, "trim", 0.12)    # eave frieze
    # main steep gable, ridge E-W at y=-0.8; gable triangles W/E
    RY = -0.8
    B.roof_quad("roof", ([X0 - 0.4, Y0 - 0.4], EAVE - 0.1), ([X1 + 0.4, Y0 - 0.4], EAVE - 0.1),
                ([X1 + 0.4, RY], RIDGE), ([X0 - 0.4, RY], RIDGE))
    B.roof_quad("roof", ([X1 + 0.4, Y1 + 0.4], EAVE - 0.1), ([X0 - 0.4, Y1 + 0.4], EAVE - 0.1),
                ([X0 - 0.4, RY], RIDGE), ([X1 + 0.4, RY], RIDGE))
    for x in (X0, X1):
        g.triangle("wall", P([x, Y0], EAVE), P([x, Y1], EAVE), P([x, RY], RIDGE))
    # north projecting bay + cross gable (front gable, photo right)
    BX0, BX1, BY = 0.8, 4.4, 4.35
    for seg in [([BX0, Y1], [BX0, BY]), ([BX0, BY], [BX1, BY]), ([BX1, BY], [BX1, Y1])]:
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.07)
        B.strip(seg[0], seg[1], 3.72, 4.18, "trim", 0.06)
    B.roof_quad("roof", ([BX1 + 0.35, -0.6], EAVE - 0.1), ([BX1 + 0.35, BY + 0.4], EAVE - 0.1),
                ([2.6, BY + 0.4], 10.25), ([2.6, -0.6], 10.25))
    B.roof_quad("roof", ([BX0 - 0.35, BY + 0.4], EAVE - 0.1), ([BX0 - 0.35, -0.6], EAVE - 0.1),
                ([2.6, -0.6], 10.25), ([2.6, BY + 0.4], 10.25))
    g.triangle("wall", P([BX0, BY], EAVE), P([BX1, BY], EAVE), P([2.6, BY], 10.25))
    bay_n = ([BX0, BY], [BX1, BY])
    B.rect(bay_n[0], bay_n[1], 0.5, 1.9, 4.55, 6.55, mullions=1)   # upper paired, stained outline
    B.rect(bay_n[0], bay_n[1], 0.5, 1.9, 1.25, 3.35, mullions=1)
    B.disc(bay_n[0], bay_n[1], 0.5, 0.55, 8.35, "accent", 0.08, ring=True)
    # NW conical tower above porch corner
    TX, TY, TR = -5.6, 3.3, 1.78
    g.cylinder("wall", [TX, 0.9, -TY], TR, EAVE - 0.9, segments=18)
    g.cylinder("trim", [TX, 3.72, -TY], TR + 0.05, 0.46, segments=18)   # shingle band
    g.cylinder("wall", [TX, EAVE, -TY], 1.62, 1.55, segments=18)        # attic drum
    for i in range(10):                                                   # 9/1 stained band
        ang = 2 * math.pi * i / 10
        cx, cy = TX + 1.66 * math.cos(ang), TY + 1.66 * math.sin(ang)
        g.box("accent", [cx, 7.95, -cy], [0.62, 1.05, 0.1], yaw=-ang + math.pi / 2)
    g.cylinder("trim", [TX, 8.65, -TY], 1.98, 0.34, segments=18)         # dentil cornice ring
    g.cone("roof", [TX, 8.95, -TY], 2.08, 4.65, segments=18)             # conical roof
    g.cylinder("accent", [TX, 13.55, -TY], 0.045, 0.55, segments=6)     # finial
    for angd in (90, 135, 180, 225):                                      # tower windows W/N
        ang = math.radians(angd)
        cx, cy = TX + (TR + 0.04) * math.cos(ang), TY + (TR + 0.04) * math.sin(ang)
        g.box("accent", [cx, 5.55, -cy], [0.58, 1.75, 0.1], yaw=-ang + math.pi / 2)
        g.box("accent", [cx, 2.3, -cy], [0.58, 1.9, 0.1], yaw=-ang + math.pi / 2)
    # L-shaped NW porch: deck, lattice skirt, columns, balustrade, A-roof + arch
    B.box("trim", -7.85, 0.6, 3.3, 5.25, 0.72, 0.92)                     # north deck
    B.box("trim", -7.85, -5.6, -0.6, 3.3, 0.72, 0.92)                    # west deck
    B.box("trim", -7.85, 0.6, 5.05, 5.25, 0.05, 0.72)                  # lattice skirt N
    B.box("trim", -7.85, -7.65, -0.6, 3.3, 0.05, 0.72)                 # lattice skirt W
    for x in (-7.6, -5.9, -4.2, -2.5, -0.8, 0.4):
        B.column(x, 5.05, 0.92, 3.55, r=0.1)
    for y in (-0.4, 1.1, 2.6):
        B.column(-7.65, y, 0.92, 3.55, r=0.1)
    B.box("trim", -7.85, 0.6, 5.12, 5.22, 1.78, 1.9)                     # rails
    B.box("trim", -7.82, -7.72, -0.6, 3.3, 1.78, 1.9)
    for x in [i * 0.42 - 7.6 for i in range(20)]:                         # balusters N
        B.box("trim", x, x + 0.07, 5.13, 5.2, 0.95, 1.78)
    # porch roof: sloped slab N + W, cross gable over north porch w/ arch opening
    B.roof_quad("roof", ([-8.05, 5.45], 3.55), ([0.85, 5.45], 3.55),
                ([0.85, 3.15], 4.55), ([-8.05, 3.15], 4.55))
    B.roof_quad("roof", ([-8.05, -0.85], 3.55), ([-8.05, 3.3], 3.55),
                ([-5.45, 3.3], 4.55), ([-5.45, -0.85], 4.55))
    # cross gable + round arch on WEST porch face (photo p.1 right face), stairs at its south end
    g.triangle("trim", P([-7.9, -0.25], 3.55), P([-7.9, 2.95], 3.55), P([-7.9, 1.35], 5.05))
    B.roof_quad("roof", ([-8.1, -0.4], 3.5), ([-8.1, 1.35], 5.1),
                ([-5.5, 1.35], 5.1), ([-5.5, -0.4], 3.5))
    B.roof_quad("roof", ([-5.5, 3.1], 3.5), ([-5.5, 1.35], 5.1),
                ([-8.1, 1.35], 5.1), ([-8.1, 3.1], 3.5))
    porch_w = ([-7.85, 3.3], [-7.85, -0.6])
    B.arch(porch_w[0], porch_w[1], (3.3 - 1.35) / 3.9, 1.85, 1.9, 3.5, mat="accent")
    B.steps(porch_w[0], porch_w[1], (3.3 + 0.15) / 3.9, w=1.7, top=0.92, n=5)
    # entrance door under porch (north wall) + small balcony over porch
    north = faces["north"]
    B.door(north[0], north[1], (X1 + 3.4) / (X1 - X0), w=1.25, h0=0.92, h1=3.3, double=True)
    B.box("trim", -4.3, -2.5, 3.3, 4.35, 4.42, 4.56)                     # balcony floor
    B.box("trim", -4.3, -2.5, 4.22, 4.35, 5.28, 5.4)
    for x in (-4.25, -3.85, -3.45, -3.05, -2.65):
        B.column(x, 4.28, 4.56, 5.3, r=0.045)
    B.door(north[0], north[1], (X1 + 3.4) / (X1 - X0), w=1.1, h0=4.56, h1=6.6, transom=False)
    # west facade: paired upper, ground window+door, attic gable window
    west = faces["west"]
    def atw(y): return (Y1 - y) / (Y1 - Y0)
    B.rect(west[0], west[1], atw(-0.8), 1.85, 4.55, 6.55, mullions=1)
    B.rect(west[0], west[1], atw(-3.4), 1.1, 4.55, 6.5, mullions=0)
    B.rect(west[0], west[1], atw(1.9), 1.1, 4.55, 6.5, mullions=0)
    B.rect(west[0], west[1], atw(-3.4), 1.15, 1.25, 3.35, mullions=0)
    B.door(west[0], west[1], atw(-1.6), w=1.1, h0=0.92, h1=3.3, transom=False)
    B.rect(west[0], west[1], atw(-0.8), 0.75, 8.3, 9.55, mullions=0)
    # north facade windows west/east of bay
    def atn(x): return (X1 - x) / (X1 - X0)
    B.rect(north[0], north[1], atn(-1.2), 1.05, 4.55, 6.5, mullions=0)
    B.rect(north[0], north[1], atn(-1.2), 1.05, 1.25, 3.35, mullions=0)
    # south half-hex bay: ground enclosed, upper open porch, tent roof
    HX, HY = 0.4, Y0
    hexpts = [[HX - 1.9, HY], [HX - 1.35, HY - 0.85], [HX + 1.35, HY - 0.85], [HX + 1.9, HY]]
    for i in range(3):
        B.wall(hexpts[i], hexpts[i + 1], 3.72, "wall")
        B.strip(hexpts[i], hexpts[i + 1], 0, 0.9, "trim", 0.07)
        seg = (hexpts[i], hexpts[i + 1])
        B.rect(seg[0], seg[1], 0.5, 1.05, 1.3, 3.3, mullions=0)
        B.column(hexpts[i][0], hexpts[i][1], 3.72, 6.35, r=0.09)
    B.column(hexpts[3][0], hexpts[3][1], 3.72, 6.35, r=0.09)
    for i in range(3):                                                    # upper porch rails
        a, bb = hexpts[i], hexpts[i + 1]
        B.strip(a, bb, 4.55, 4.68, "trim", 0.02)
        B.strip(a, bb, 3.78, 3.9, "trim", 0.02)
    for i in range(3):                                                    # tent roof facets
        a, bb = hexpts[i], hexpts[i + 1]
        g.triangle("roof", P([a[0] * 1.06 - HX * 0.06, a[1] - 0.12], 6.45),
                   P([bb[0] * 1.06 - HX * 0.06, bb[1] - 0.12], 6.45), P([HX, HY + 0.3], 8.35))
    south = faces["south"]
    def ats(x): return (x - X0) / (X1 - X0)
    for x in (-4.2, -2.6, 3.4, 4.6):
        B.rect(south[0], south[1], ats(x), 1.05, 4.55, 6.5, mullions=0)
    for x in (-4.2, 3.9):
        B.rect(south[0], south[1], ats(x), 1.05, 1.25, 3.35, mullions=0)
    B.door(south[0], south[1], ats(HX), w=1.15, h0=3.72, h1=6.3, transom=False)  # to upper porch
    # east 1917 wing: plain gable, bedrooms above screened porch
    EX1, EY0, EY1, EE = 7.3, -2.1, 4.9, 6.6
    for seg in [([X1, EY1], [EX1, EY1]), ([EX1, EY1], [EX1, EY0]), ([EX1, EY0], [X1, EY0])]:
        B.wall(seg[0], seg[1], EE, "wall")
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.07)
    B.roof_quad("roof", ([X1 - 0.2, EY0 - 0.35], EE - 0.1), ([EX1 + 0.4, EY0 - 0.35], EE - 0.1),
                ([EX1 + 0.4, 1.4], 9.35), ([X1 - 0.2, 1.4], 9.35))
    B.roof_quad("roof", ([EX1 + 0.4, EY1 + 0.35], EE - 0.1), ([X1 - 0.2, EY1 + 0.35], EE - 0.1),
                ([X1 - 0.2, 1.4], 9.35), ([EX1 + 0.4, 1.4], 9.35))
    g.triangle("wall", P([EX1, EY0], EE), P([EX1, EY1], EE), P([EX1, 1.4], 9.35))
    east_w = ([EX1, EY1], [EX1, EY0])
    B.rect(east_w[0], east_w[1], 0.5, 0.95, 4.7, 6.35, mullions=0)       # bedroom window
    wing_n = ([X1, EY1], [EX1, EY1]); wing_s = ([EX1, EY0], [X1, EY0])
    B.rect(wing_n[0], wing_n[1], 0.55, 1.0, 4.6, 6.3, mullions=0)
    B.rect(wing_s[0], wing_s[1], 0.45, 1.0, 4.6, 6.3, mullions=0)
    B.rect(wing_s[0], wing_s[1], 0.45, 1.0, 1.3, 3.2, mullions=0)
    # screened porch east of wing (photos pp.3,5)
    B.box("trim", EX1, 8.65, EY0 + 0.35, EY1 - 0.35, 0.75, 0.92)
    for seg in [([8.65, EY1 - 0.35], [8.65, EY0 + 0.35]),
                ([8.65, EY0 + 0.35], [EX1, EY0 + 0.35]),
                ([EX1, EY1 - 0.35], [8.65, EY1 - 0.35])]:
        B.wall(seg[0], seg[1], 3.35, "accent", h0=1.75)                   # screens
        B.strip(seg[0], seg[1], 0.92, 1.75, "wall", 0.03)                 # knee wall
    for yy in (-1.2, 0.4, 2.0, 3.6):                                     # screen mullions
        B.box("trim", 8.62, 8.7, yy, yy + 0.09, 1.75, 3.35)
    B.box("trim", 8.62, 8.7, EY0 + 0.35, EY1 - 0.35, 2.5, 2.59)
    B.hip(EX1 - 0.15, 8.85, EY0 + 0.15, EY1 - 0.15, 3.35, 4.25, 1.1, mat="roof", over=0.12)
    B.door(east_w[0], east_w[1], 0.72, w=1.0, h0=0.92, h1=3.2, transom=False)
    # brick chimney (photos pp.3,5) near main/wing junction
    B.box("trim", 3.95, 4.75, 2.35, 3.15, 8.6, 11.25)
    B.box("trim", 3.88, 4.82, 2.28, 3.22, 11.25, 11.45)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Brooks Hotel", GERS, B,
        [0.92, 0.90, 0.85, 1], [0.23, 0.22, 0.22, 1], [0.18, 0.22, 0.28, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Queen Anne white/yellow clapboard+shingle bands, NW conical tower 14.1m w/ stained attic band, L porch w/ arch+balustrade+lattice, north projecting bay cross-gable, south half-hex bay tent roof+upper porch, east 1917 gable wing+screened porch, eave 7.1m/ridge 10.6m by photo proportion (Overture ML 5.33m mean). No generator, no photo textures.",
        texture="clapboard")
