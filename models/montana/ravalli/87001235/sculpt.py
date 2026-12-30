#!/usr/bin/env python3
"""MANUAL bespoke: Riverside / Daly House (87001235), Hamilton, 1910, A.J. Gibson.
Read nomination text + Photos pp.1,3,5,7,9,11,13 viewed (captions even pp.;
interiors/grounds pp.15-44 not modeled). Photo-synthesis 'unusable' was
p.1 gate only; mansion is pp.3-13.
Evidence: "two and one-half stories with an L-shaped plan. The main rectangle
measures 97' X 47' with a 42' X 49' wing to the west. The verandas extend
the house to 122' X 68'"; "one-story, mansard-roofed addition to the south
dates to 1913"; "buff-colored Hebron brick"; "roof is hipped and covered
with slate-simulated, asbestos shingles"; "wide cornice with a frieze,
dentils, and scroll-like modillions"; "main (east) facade... four-columned,
two story portico. The pediment encloses a half-circle lunette. Four gabled
dormers with round-arch windows... five windows to each side of the entry on
each floor and a pair of windows over the entrance"; "double mahogany
entrance doors flanked by sidelights and a transom"; "open veranda with
balustrade crosses the entire front... brick skirting"; "front veranda wraps
around both sides, terminating on the north with a porte-cochere and on the
south with an enclosed sunporch"; "covered porch and open veranda fit into
the ell of the west side"; "service entrance at the northwest corner is a
simple arcaded porch" (photo p.13 arcade).
FOOTPRINT FLAG (MAJOR): Overture polygon is 11.0x8.0m - a small outbuilding,
not the 29.6x14.3m main rectangle. Wrong join. Model is the mansion at
nomination dimensions, east facade facing +x, centered on footprint
centroid; true position/orientation on estate unverified from footprint.
Heights: eave/cornice 8.7m (2 tall stories + basement), hip top 12.3m,
portico pediment 11.6m by photo proportion; Overture has no height.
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
 {'gersId':'99ae763b-eee3-4b84-9b6e-9d4e45e90f7a','version':1,
  'outline':[[-114.141286,46.2660556],[-114.1412655,46.2661024],[-114.1413883,46.2661281],[-114.1414088,46.2660814],[-114.141286,46.2660556]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001235", "99ae763b-eee3-4b84-9b6e-9d4e45e90f7a"
EAVE, TOP = 8.7, 12.3
# main rectangle x=east depth 14.3, y=north length 29.6
MX0, MX1, MY0, MY1 = -7.15, 7.15, -14.8, 14.8

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def qf(a, bb, t, w, h0, h1, mat, off=0.08):
        n, L = B.outward(a, bb); d = [(bb[0]-a[0])/L, (bb[1]-a[1])/L]
        cx = a[0]+(bb[0]-a[0])*t+n[0]*off; cy = a[1]+(bb[1]-a[1])*t+n[1]*off
        c1 = [cx-d[0]*w/2, cy-d[1]*w/2]; c2 = [cx+d[0]*w/2, cy+d[1]*w/2]
        g.quad(mat, P(c1,h0), P(c2,h0), P(c2,h1), P(c1,h1), normal=[n[0],0,-n[1]])
    def win(a, bb, t, w=1.05, h0=1.7, h1=3.9):
        qf(a, bb, t, w+0.2, h0-0.07, h1+0.07, "trim", 0.055)
        qf(a, bb, t, w, h0, h1, "accent", 0.08)
        qf(a, bb, t, w+0.26, h0-0.18, h0-0.05, "trim", 0.10)   # sandstone sill
    def block(x0, x1, y0, y1, h):
        faces = {"east": ([x1,y0],[x1,y1]), "north": ([x1,y1],[x0,y1]),
                 "west": ([x0,y1],[x0,y0]), "south": ([x0,y0],[x1,y0])}
        for a, bb in faces.values():
            B.wall(a, bb, h, "wall", 0, 0)
            B.strip(a, bb, 0, 0.85, "trim", 0.10)            # concrete basement
        return faces
    main = block(MX0, MX1, MY0, MY1, EAVE)
    wing = block(-17.0, MX0, -1.0, 13.5, EAVE - 0.5)         # west wing (42x49ft approx)
    for faces, h in ((main, EAVE), (wing, EAVE - 0.5)):
        for a, bb in faces.values():
            B.strip(a, bb, 4.55, 4.78, "trim", 0.09)         # floor band
            B.strip(a, bb, h-0.62, h-0.34, "trim", 0.16)     # frieze
            B.strip(a, bb, h-0.34, h, "trim", 0.34)          # modillion cornice
    # dentils under east cornice
    a, bb = main["east"]
    for i in range(44):
        qf(a, bb, (i+0.5)/44, 0.22, EAVE-0.88, EAVE-0.62, "trim", 0.20)
    # hipped roofs (main ridge N-S, wing ridge E-W) + roof-deck balustrade hint
    B.hip(MX0, MX1, MY0, MY1, EAVE, TOP, inset=5.2, over=0.45)
    B.hip(-17.0, MX0, -1.0, 13.5, EAVE-0.5, 11.4, inset=4.6, over=0.45)
    for x, y in ((-3, 11), (-3, -11), (-12, 9)):   # chimneys (photos)
        g.box("wall", [x, 11.6, -y], [0.95, 2.6, 0.95])
        g.box("trim", [x, 12.95, -y], [1.12, 0.16, 1.12])
    # ---- east facade fenestration: pair over entry + 5 each side, both floors
    a, bb = main["east"]
    def ty(y): return (y - MY0) / (MY1 - MY0)
    for sgn in (1, -1):
        for k in range(5):
            y = sgn * (4.9 + k * 2.35)
            win(a, bb, ty(y), 1.05, 1.7, 3.95)
            win(a, bb, ty(y), 1.05, 5.35, 7.55)
    win(a, bb, ty(-1.15), 1.0, 5.35, 7.55); win(a, bb, ty(1.15), 1.0, 5.35, 7.55)
    win(a, bb, ty(-2.6), 0.95, 1.7, 3.95); win(a, bb, ty(2.6), 0.95, 1.7, 3.95)
    # double mahogany doors + sidelights + transom, classical surround
    qf(a, bb, 0.5, 3.3, 0.8, 4.55, "trim", 0.10)
    qf(a, bb, 0.5, 1.9, 0.85, 3.75, "accent", 0.14)
    qf(a, bb, 0.5, 0.09, 0.85, 3.75, "trim", 0.17)
    for dy in (-1.32, 1.32):
        win(a, bb, ty(dy), 0.55, 1.15, 3.75)
    qf(a, bb, 0.5, 2.9, 3.85, 4.4, "accent", 0.14)           # leaded transom
    B.steps(a, bb, 0.5, w=4.2, top=0.85, n=4)
    # ---- four-column two-story portico + pediment with lunette
    for y in (-4.35, -1.55, 1.55, 4.35):
        B.column(11.15, y, 0.85, 8.55, r=0.34)
        g.box("trim", [11.15, 0.42, -y], [1.0, 0.85, 1.0])   # column pedestals
    g.box("trim", [9.35, 8.82, 0], [4.3, 0.55, 10.6])        # entablature
    g.triangle("trim", P([11.45,-5.3],9.1), P([11.45,5.3],9.1), P([11.45,0],11.6))
    B.roof_quad("roof", ([11.6,-5.5],9.05), ([7.0,-5.5],9.05), ([7.0,0],11.75), ([11.6,0],11.75))
    B.roof_quad("roof", ([7.0,5.5],9.05), ([11.6,5.5],9.05), ([11.6,0],11.75), ([7.0,0],11.75))
    # half-circle lunette in pediment
    B.arch([11.45,-5.3], [11.45,5.3], 0.5, 1.9, 9.25, 10.35, mat="accent")  # half-circle lunette
    # ---- veranda across front + wrapping sides, balustrade, brick skirting
    def veranda(x0, x1, y0, y1):
        # OPEN veranda/terrace (text + photo p.3): deck on brick skirting, no roof
        c = [(x0+x1)/2, (y0+y1)/2]
        g.box("trim", [c[0], 0.88, -c[1]], [x1-x0, 0.14, y1-y0])        # terrace deck
        g.box("wall", [c[0], 0.42, -c[1]], [x1-x0-0.15, 0.85, y1-y0-0.15])  # brick skirting
    veranda(MX1, 9.7, MY0, MY1)
    veranda(MX0, 9.7, MY1, MY1+2.6)                          # north wrap
    veranda(MX0, 9.7, MY0-2.6, MY0)                          # south wrap
    bal = ([9.55, -14.6], [9.55, 14.6])
    for i in range(56):                                      # balustrade east (skip portico)
        y = -14.4 + i * 0.52
        if abs(y) < 5.4: continue
        qf(bal[0], bal[1], (y + 14.6) / 29.2, 0.09, 0.95, 1.9, "trim", 0.02)
    g.box("trim", [9.55, 1.9, -9.9], [0.14, 0.1, 9.6])
    g.box("trim", [9.55, 1.9, 9.9], [0.14, 0.1, 9.6])
    # porte-cochere north end: flat roof on columns (text; photo p.3 right)
    g.box("trim", [6.0, 4.7, -(MY1+4.4)], [7.6, 0.3, 3.8])
    for x, y in ((2.6, MY1+5.9), (9.3, MY1+5.9), (2.6, MY1+2.9), (9.3, MY1+2.9)):
        B.column(x, y, 0, 4.55, r=0.16)
    # enclosed sunporch south end: glazed walls
    sun = block(0.5, 8.6, MY0-5.6, MY0-2.6, 3.9)
    a, bb = sun["east"]
    for i in range(4): win(a, bb, (i+0.5)/4, 0.95, 1.0, 3.3)
    a, bb = sun["south"]
    for i in range(5): win(a, bb, (i+0.5)/5, 1.05, 1.0, 3.3)
    g.box("roof", [4.55, 4.05, -(MY0-4.1)], [8.5, 0.28, 3.4])
    # 1913 one-story mansard addition south (west of sunporch)
    add = block(-6.5, 0.5, MY0-5.2, MY0, 3.1)
    B.mansard_rect(-6.5, 0.5, MY0-5.2, MY0, 3.1, 4.9, inset=1.5, bell=True)
    a, bb = add["south"]
    for i in range(3): win(a, bb, (i+0.5)/3, 0.95, 1.0, 2.75)
    # ---- dormers: 4 east (text), 2 south, 2 north, 3 wing west
    def dormer(x, y, facing):
        # facing: +x east, -x west, +y north, -y south; gabled, round-arch window
        if facing in ("east", "west"):
            s = 1 if facing == "east" else -1
            g.box("wall", [x, 9.55, -y], [1.7, 1.9, 1.55])
            B.gable(x-0.95, x+0.95, y-0.9, y+0.9, 10.45, 11.55, axis="x", over=0.12)
            seg = ([x+s*0.86, y-0.8], [x+s*0.86, y+0.8]) if s > 0 else ([x+s*0.86, y+0.8], [x+s*0.86, y-0.8])
            B.arch(seg[0], seg[1], 0.5, 0.82, 8.95, 10.35)
        else:
            s = 1 if facing == "north" else -1
            g.box("wall", [x, 9.55, -y], [1.55, 1.9, 1.7])
            B.gable(x-0.9, x+0.9, y-0.95, y+0.95, 10.45, 11.55, axis="y", over=0.12)
            seg = ([x-0.8, y+s*0.86], [x+0.8, y+s*0.86]) if s > 0 else ([x+0.8, y+s*0.86], [x-0.8, y+s*0.86])
            B.arch(seg[0], seg[1], 0.5, 0.82, 8.95, 10.35)
    for y in (-11.5, -7.6, 7.6, 11.5): dormer(5.6, y, "east")
    for x in (-3.6, 3.6):
        dormer(x, MY0+1.6, "south"); dormer(x, MY1-1.6, "north")
    for y in (2.5, 6.2, 9.9): dormer(-15.6, y, "west")
    # ---- other elevations (irregular per text; photos pp.5,7,9)
    for name, count in (("north", 4), ("south", 4)):
        a, bb = main[name]
        for i in range(count):
            t = (i+0.5)/count
            win(a, bb, t, 1.0, 1.7, 3.95); win(a, bb, t, 1.0, 5.35, 7.55)
    a, bb = main["west"]                                     # ell side, south portion
    for y in (-12.5, -9.5, -6.5, -3.5):
        win(a, bb, ty(y), 1.0, 1.7, 3.95); win(a, bb, ty(y), 1.0, 5.35, 7.55)
    # covered porch in west ell with deck above
    g.box("trim", [-9.3, 4.5, 7.6], [4.4, 0.22, 13.5])
    for y in (-13.5, -10.5, -7.5, -4.5, -1.8):
        B.column(-11.3, y, 0.85, 4.4, r=0.13)
    g.box("wall", [-9.3, 0.42, 7.6], [4.2, 0.85, 13.3])
    a, bb = wing["west"]
    for i in range(4):
        t = (i+0.5)/4
        win(a, bb, t, 1.0, 1.7, 3.95); win(a, bb, t, 1.0, 5.35, 7.4)
    a, bb = wing["north"]
    for i in range(3):
        t = (i+0.5)/3
        win(a, bb, t, 1.0, 1.7, 3.95); win(a, bb, t, 1.0, 5.35, 7.4)
    # NW arcaded service porch (text + photo p.13): 3 arches
    arc = ([-17.0, 15.9], [-10.5, 15.9])
    B.wall(arc[0], arc[1], 3.6, "wall", 0, 0)
    B.strip(arc[0], arc[1], 3.6, 3.85, "trim", 0.22)
    for i in range(3):
        B.arch(arc[0], arc[1], (i+0.5)/3, 1.35, 0.35, 3.25, mat="accent")
    g.box("roof", [-13.75, 3.95, -14.7], [7.0, 0.22, 2.8])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Riverside", GERS, B,
        [0.86, 0.77, 0.62, 1], [0.32, 0.33, 0.36, 1], [0.16, 0.20, 0.24, 1],
        EAVE, 13.03,
        "Manual bespoke from nomination text + Photos pp.3,5,7,9,11,13. "
        "Georgian Revival Daly House at nomination dimensions (main 97x47ft, "
        "west wing, verandas to ~122x68ft): buff Hebron brick, hipped slate "
        "roof, modillion cornice, 4-column 2-story east portico with lunette "
        "pediment, 5+pair+5 east bays both floors, 4 gabled east dormers, "
        "wrapping veranda with balustrade, north porte-cochere, south "
        "sunporch + 1913 mansard addition, west-ell porch, NW arcaded "
        "service porch. Eave 8.7m / roof 12.3m by photo proportion. "
        "FOOTPRINT MAJOR MISMATCH: Overture 11x8m polygon is a small "
        "outbuilding (wrong join); mansion centered on its centroid, east "
        "facade +x. No generator, no photo textures.", texture="brick")
