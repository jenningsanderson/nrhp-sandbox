#!/usr/bin/env python3
"""MANUAL bespoke: Kate Fratt Memorial Parochial School, Billings (100005389), 1918-19.
NPS Text+Photos PDFs both returned the 1965-byte not-digitized placeholder
PNG (fetched sequentially 2026-12-17); sculpted from Historic Montana entry
(blond 'iron spot' brick, Italian Renaissance Revival low-pitched hipped tile
roof, deep overhanging eaves, decorative concrete brackets, Collegiate
Gothic entrance with steep gable + concrete pinnacle, Link & Haire) and the
Wikimedia west-facade photo viewed: 3 stories, central projecting gabled
entrance bay (arched double door up steps, large multi-light window above,
blank carved name panel - lettering omitted, small attic window, pinnacle),
3 large windows each side per floor + narrow windows flanking centre,
stringcourses, stone base. 13-ft ceilings (condo rehab article) => eave
13.2m; Overture ML height 6.82m rejected as ~half the 3-story building.
Footprint Overture/OSM used: main block 25.6(u NE) x 25.5(v NW)m, west
principal facade u=-15.6 facing N 32nd St, rear east wing u 10..19.2,
v -7..6.6 (inferred same brick/eave, windows regular - unseen in photo).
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
 {'gersId':'1e6fdf63-89fb-43a9-b4d9-8b34d2e4c5eb','version':2,
  'outline':[[-108.5115238,45.781306],[-108.5115669,45.78135],[-108.5118337,45.7812229],[-108.5117421,45.7811294],[-108.5116482,45.7810335],[-108.5113764,45.7811629],[-108.5114188,45.7812062],[-108.5113199,45.7812533],[-108.51142,45.7813555],[-108.5115238,45.781306]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100005389", "1e6fdf63-89fb-43a9-b4d9-8b34d2e4c5eb"
EU = (math.cos(math.radians(34)), math.sin(math.radians(34)))
EV = (math.cos(math.radians(125)), math.sin(math.radians(125)))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V0, V1, EAVE = -15.6, 10.0, -12.7, 12.8, 13.2
FLOORS = [(1.3, 3.7), (5.7, 8.3), (9.7, 12.3)]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block + rear wing walls
    main = {"west": S(U0, V1, U0, V0), "south": S(U0, V0, U1, V0),
            "eastN": S(U1, 6.6, U1, V1), "eastS": S(U1, V0, U1, -7.0),
            "north": S(U1, V1, U0, V1)}
    wing = {"south": S(U1, -7.0, 19.2, -7.0), "east": S(19.2, -7.0, 19.2, 6.6),
            "north": S(19.2, 6.6, U1, 6.6)}
    for seg in list(main.values()) + list(wing.values()):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.08)        # stone base
        for h in (4.45, 8.85):
            B.strip(seg[0], seg[1], h, h+0.22, "trim", 0.09)  # stringcourses
        B.strip(seg[0], seg[1], EAVE-0.3, EAVE, "trim", 0.14)
        # decorative concrete eave brackets
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        for i in range(max(2, int(L/1.7))):
            B.poly(seg[0], seg[1], (i+0.5)/max(2, int(L/1.7)), 0.28,
                   [(-.5, EAVE-0.95), (.5, EAVE-0.95), (.5, EAVE-0.25), (-.5, EAVE-0.25)],
                   "trim", 0.22)
    def hip(u0, u1, v0, v1, eave, top, inset):
        # low-pitched hipped tile roof in local uv, deep overhang
        o = 0.85; u0, u1, v0, v1 = u0-o, u1+o, v0-o, v1+o
        cu, cv = (u0+u1)/2, (v0+v1)/2
        if (v1-v0) >= (u1-u0):
            r = [(cu, v0+inset), (cu, v1-inset)]
            quads = [((u0, v0), (u0, v1), r[1], r[0]), ((u1, v1), (u1, v0), r[0], r[1])]
            tris = [((u0, v1), (u1, v1), r[1]), ((u1, v0), (u0, v0), r[0])]
        else:
            r = [(u0+inset, cv), (u1-inset, cv)]
            quads = [((u0, v0), (u1, v0), r[1], r[0]), ((u1, v1), (u0, v1), r[0], r[1])]
            tris = [((u1, v0), (u1, v1), r[1]), ((u0, v1), (u0, v0), r[0])]
        for a, bb, c, d in quads:
            B.roof_quad("roof", (T(*a), eave), (T(*bb), eave), (T(*c), top), (T(*d), top))
        for a, bb, c in tris:
            g.triangle("roof", P(T(*a), eave), P(T(*bb), eave), P(T(*c), top))
    hip(U0, U1, V0, V1, EAVE, 15.35, 7.5)
    hip(U1, 19.2, -7.0, 6.6, EAVE, 15.4, 4.6)
    # WEST principal facade (photo): 3 large + narrow flankers, per floor
    w = main["west"]  # v V1 -> V0
    def tw(v): return (V1-v)/(V1-V0)
    for h0, h1 in FLOORS:
        for v in (-10.0, -7.6, -5.2, 5.2, 7.6, 10.0):
            B.rect(w[0], w[1], tw(v), 1.55, h0, h1, mullions=1)
        for v in (-3.6, 3.6):
            if h0 < 2:
                B.rect(w[0], w[1], tw(v), 0.7, 0.9, 3.4, mullions=0)
            else:
                B.rect(w[0], w[1], tw(v), 0.7, h0+0.3, h1-0.3, mullions=0)
    # central projecting Collegiate Gothic entrance bay
    cb = {"front": S(U0-0.85, 2.9, U0-0.85, -2.9),
          "sideN": S(U0, 2.9, U0-0.85, 2.9), "sideS": S(U0-0.85, -2.9, U0, -2.9)}
    for seg in cb.values():
        B.wall(seg[0], seg[1], 14.6, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.08)
    f = cb["front"]
    B.arch(f[0], f[1], 0.5, 2.0, 1.0, 4.6)                    # arched entrance
    B.door(f[0], f[1], 0.5, w=1.7, h0=1.0, h1=3.6, double=True, transom=False)
    B.steps(f[0], f[1], 0.5, w=3.0, top=1.0, n=5)
    B.rect(f[0], f[1], 0.5, 2.3, 6.2, 10.9, mullions=2)       # great window
    B.poly(f[0], f[1], 0.5, 3.4, [(-.5, 11.35), (.5, 11.35), (.5, 12.25), (-.5, 12.25)],
           "trim", 0.10)                                       # blank name panel
    B.rect(f[0], f[1], 0.5, 0.75, 13.5, 14.9, mullions=0)     # attic window
    # steep gable over bay + pinnacle; gable triangle on front face
    g.triangle("wall", P(T(U0-0.85, 2.9), 14.6), P(T(U0-0.85, -2.9), 14.6),
               P(T(U0-0.85, 0), 16.9))
    for sgn in (1, -1):
        B.roof_quad("roof", (T(U0-1.15, sgn*3.25), 14.55), (T(U0+3.4, sgn*3.25), 14.55),
                    (T(U0+3.4, 0), 17.0), (T(U0-1.15, 0), 17.0))
    c = T(U0-0.85, 0)
    g.box("trim", [c[0], 17.25, -c[1]], [0.42, 0.9, 0.42])    # concrete pinnacle
    g.cone("trim", [c[0], 17.7, -c[1]], 0.30, 0.65, segments=8)
    # side/rear windows (regular school fenestration, inferred)
    for name, seg, n in [("south", main["south"], 6), ("north", main["north"], 6),
                         ("ws", wing["south"], 3), ("wn", wing["north"], 3),
                         ("we", wing["east"], 4)]:
        for h0, h1 in FLOORS:
            for i in range(n):
                B.rect(seg[0], seg[1], (i+0.5)/n, 1.5, h0, h1, mullions=1)
    B.door(wing["east"][0], wing["east"][1], 0.5, w=1.4, h0=0.2, h1=3.0,
           double=True, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Kate Fratt Memorial Parochial School", GERS, B,
      [0.83, 0.69, 0.51, 1], [0.50, 0.42, 0.35, 1], [0.16, 0.20, 0.24, 1],
      EAVE, 18.35,
      "Manual bespoke. NPS text/photos PDFs not digitized (placeholder); from Historic Montana description + Wikimedia west-facade photo. Blond iron-spot brick, 3 stories, low-pitched hipped tile roof, deep bracketed eaves, central Collegiate Gothic gabled entrance bay with pinnacle and blank name panel. Eave 13.2m by 13-ft ceilings (Overture ML 6.82m rejected, flagged); total 18.35m pinnacle. Footprint main+rear wing as Overture. No generator, no photo textures.",
      texture="brick")
