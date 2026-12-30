#!/usr/bin/env python3
"""MANUAL bespoke: Acme Building (05001279), Billings, 1911-12, Western Commercial.
Read S7 + continuation pp.1-2 + Photos pp.1,3,5,7,11,13,15,17,19 (captions even
pp.; interiors/rest on sheet). Evidence: rectangular 3-story commercial, 50 ft
wide x 140 ft deep, basement, roof gently slopes front-to-back, 4 skylights,
large PV solar array (not visible from street), common red brick sides/rear,
primary WEST elevation brown/gold brick + cast stone, retail storefronts
flanking centered main entrance w/ ornate cast stone surround, wood 1-light
door + 4-light sidelights + transoms, smaller upper-floor entrance off-center
south, prismatic glass south storefront, cast stone sill capping 1st floor w/
brackets, 2nd/3rd identical: six evenly spaced 1-over-1 windows, cast stone
sills, raised brick pilasters w/ cast stone caps/bases divide into 3 bays
(outer half central width), patterned brick panels between stories, bracketed
metal cornice, stepped brick parapet bearing ACME (blank panel modeled, no
lettering), side light wells recessed central upper stories w/ 7 pairs windows
per story + single at ends, diamond metal siding in wells, rear east painted
brick, arched brick heads (4 courses), asymmetrical openings, fire-escape
landings kept as balconies (stairs removed), rear doors/windows.
Footprint: polygon long axis 41.7 m / facade edge 15.9 m vs text 42.7 x 15.2 m
- good fit; NW step + small north notch in polygon = light-well/party-wall
geometry, modeled as rectangle w/ recessed well panels (flagged).
Heights: manifest 6.5 m area-default rejected (3 tall stories): ground 4.6,
upper floors to cornice 11.6, parapet peak 12.9 by photo proportion.
Local u along west facade north->south, v east depth."""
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
 {'gersId':'a9430b02-c8d3-4e37-97e5-a7098ff91627','version':1,
  'outline':[[-108.5059585,45.7826619],[-108.5060741,45.7826061],[-108.5059573,45.7824884],[-108.5059517,45.7824889],[-108.5055072,45.7827018],[-108.5054991,45.7827057],[-108.505613,45.7828204],[-108.5056984,45.7827792],[-108.5057163,45.7827972],[-108.5059708,45.7826743],[-108.5059585,45.7826619]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "05001279", "a9430b02-c8d3-4e37-97e5-a7098ff91627"
EU = (0.572, -0.820); EV = (0.820, 0.572)     # u south along facade, v east
ORG = (-17.5, -12.37)                          # facade centre (pts[1]-pts[2] mid)
CORNICE, PEAK = 11.6, 12.9
def T(u, v): return [ORG[0] + u * EU[0] + v * EV[0], ORG[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U, V = 7.9, 41.7
    ctr = T(0, V / 2); B.c = (ctr[0], ctr[1])
    faces = {"w": S(-U, 0, U, 0), "s": S(U, 0, U, V),
             "e": S(U, V, -U, V), "n": S(-U, V, -U, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], CORNICE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
    # low-slope roof (front high to back), parapet strips sides/rear
    g.quad("roof", P(T(-U, 0), 11.45), P(T(U, 0), 11.45),
           P(T(U, V), 11.05), P(T(-U, V), 11.05), u=4, v=10, normal=[0, 1, 0])
    for name in ("s", "e", "n"):
        seg = faces[name]
        B.strip(seg[0], seg[1], CORNICE - 0.15, CORNICE + 0.25, "wall", 0.08)
        B.strip(seg[0], seg[1], CORNICE + 0.25, CORNICE + 0.38, "trim", 0.12)
    yaw = math.atan2(-EU[1], EU[0])
    def rbox(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=yaw)
    # 4 skylights + PV solar array (roof, text evidence)
    for v in (9, 17, 25, 33):
        rbox(-4.5, v, 1.8, 2.6, 11.3, 11.95, "accent")
        rbox(-4.5, v, 2.0, 2.8, 11.2, 11.38, "trim")
    for row in range(4):
        for col in range(3):
            rbox(1.5 + col * 2.6, 8 + row * 7.5, 2.3, 5.5, 11.45, 11.62, "accent")
    # --- west facade ---
    w = faces["w"]
    # bracketed cornice + dentils + stepped parapet w/ blank name panel
    for h0, h1, off in [(10.95, 11.2, 0.18), (11.2, 11.45, 0.34), (11.45, CORNICE, 0.24)]:
        B.strip(w[0], w[1], h0, h1, "trim", off)
    for i in range(30):
        B.rect(w[0], w[1], (i + 0.5) / 30, 0.22, 11.2, 11.45,
               mat="wall", trim=False, mullions=0)
    for u0, u1, h in [(-U, -3.4, 12.15), (-3.4, 3.4, PEAK), (3.4, U, 12.15)]:
        seg = S(u0, -0.1, u1, -0.1); B.wall(seg[0], seg[1], h, "wall", CORNICE - 0.1, 0)
        seg2 = S(u1, -0.1, u1, 0.55); B.wall(seg2[0], seg2[1], h, "wall", CORNICE - 0.1, 0)
        B.strip(seg[0], seg[1], h - 0.16, h, "trim", 0.1)
    B.rect(w[0], w[1], 0.5, 4.6, 12.02, 12.62, mat="trim", trim=False, mullions=0)
    # pilasters (3 bays, outer half central) w/ cast stone caps+bases, 2 upper floors
    for u in (-7.55, -3.95, 3.95, 7.55):
        t = (u + U) / (2 * U)
        B.rect(w[0], w[1], t, 0.72, 4.6, 10.95, mat="wall", trim=False, mullions=0)
        for h in (4.6, 7.75, 10.6):
            B.rect(w[0], w[1], t, 0.95, h, h + 0.35, mat="trim", trim=False, mullions=0)
    # six windows per upper floor + patterned panels between stories
    for h0, h1 in [(5.35, 7.55), (8.5, 10.7)]:
        for u in (-6.55, -5.15, -1.95, 1.95, 5.15, 6.55):
            B.rect(w[0], w[1], (u + U) / (2 * U), 1.05, h0, h1, mullions=0)
    for u in (-5.85, 0, 5.85):
        B.rect(w[0], w[1], (u + U) / (2 * U), 2.2, 7.62, 8.42,
               mat="wall", trim=True, mullions=2)
    # cast stone sill band capping first floor + brackets
    B.strip(w[0], w[1], 4.42, 4.68, "trim", 0.2)
    for i in range(12):
        B.rect(w[0], w[1], (i + 0.5) / 12, 0.3, 4.05, 4.42,
               mat="trim", trim=False, mullions=0)
    # storefronts flanking center entry; prism glass band south storefront
    for u in (-5.6, 5.6):
        t = (u + U) / (2 * U)
        B.rect(w[0], w[1], t, 3.9, 0.55, 3.35, mat="accent", trim=True, mullions=2)
        B.rect(w[0], w[1], t, 3.9, 3.45, 4.05, mat="trim" if u > 0 else "accent",
               trim=False, mullions=3)
        B.rect(w[0], w[1], t, 3.9, 0.12, 0.5, mat="trim", trim=False, mullions=0)
    # centered main entrance: surround, door, sidelights, transoms
    def frect(t, wd, h0, h1, mat, off):
        B.poly(w[0], w[1], t, wd, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], mat, off)
    frect(0.5, 3.1, 0.1, 4.35, "trim", 0.04)
    frect(0.5, 1.25, 0.15, 3.1, "accent", 0.09)
    for t in (0.425, 0.575):
        frect(t, 0.55, 0.3, 3.1, "accent", 0.09)
    frect(0.5, 2.5, 3.25, 4.15, "accent", 0.09)
    # upper-floor entrance off-center south
    B.door(w[0], w[1], (2.9 + U) / (2 * U), w=1.0, h0=0.15, h1=2.95, transom=True)
    # --- side light wells: recessed diamond-siding panels + window pairs ---
    for name in ("n", "s"):
        seg = faces[name]
        # well panel central (v 14..28), upper floors
        a, bb = (S(-U, 14, -U, 28) if name == "n" else S(U, 14, U, 28))
        B.wall(a, bb, 10.9, "wall", 4.6, 0.03)
        for h0, h1 in [(5.4, 7.5), (8.55, 10.65)]:
            for i in range(7):
                t = 0.09 + i * 0.137
                B.rect(seg[0], seg[1], t if name == "s" else 1 - t, 0.0, 0, 0,
                       mat="accent", trim=False, mullions=0) if False else None
                # place on well segment directly
                B.rect(a, bb, t, 0.95, h0, h1, mullions=0)
        # plain side windows front/rear sections, upper floors
        for h0, h1 in [(5.4, 7.5), (8.55, 10.65)]:
            for v in (5, 9.5, 32.5, 37.5):
                t = v / V if name == "s" else 1 - v / V
                B.rect(seg[0], seg[1], t, 1.0, h0, h1, mullions=0)
    # --- rear (east): arched openings, doors, balcony landings ---
    e = faces["e"]
    for h0, h1 in [(5.3, 7.6), (8.45, 10.75)]:
        for u in (-5.8, -4.2, 3.6, 5.2):
            B.arch(e[0], e[1], (U - u) / (2 * U), 1.05, h0, h1)
        B.arch(e[0], e[1], (U - 6.9) / (2 * U), 0.95, h0, h1 - 0.2)
        # centered transomed door to balcony landing
        B.door(e[0], e[1], 0.5, w=1.1, h0=h0 - 0.75, h1=h0 + 1.55, transom=True)
        rbox(0, V + 0.75, 3.4, 1.5, h0 - 0.95, h0 - 0.78, "accent")
        rbox(0, V + 1.45, 3.4, 0.09, h0 + 0.05, h0 + 0.14, "accent")
        for du in (-1.65, 1.65):
            rbox(du, V + 0.75, 0.09, 1.5, h0 - 0.78, h0 + 0.1, "accent")
    B.door(e[0], e[1], (U + 5.6) / (2 * U), w=1.05, h0=0.15, h1=2.9, transom=False)
    B.door(e[0], e[1], (U - 1.2) / (2 * U), w=1.8, h0=0.15, h1=3.0, double=True, transom=True)
    for u in (-4.6, 1.6):
        B.arch(e[0], e[1], (U - u) / (2 * U), 1.15, 0.7, 3.15)
    B.rect(e[0], e[1], (U - 2.9) / (2 * U), 1.0, 0.8, 2.9, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Acme Building", GERS, B,
                [0.52, 0.30, 0.24, 1], [0.40, 0.39, 0.38, 1], [0.15, 0.19, 0.23, 1],
                CORNICE, PEAK,
                "Manual bespoke from S7+Photos pp.1,3,15,19 viewed. 3-story red/brown brick "
                "50x140ft, west facade pilasters/6 windows per upper floor, storefronts+cast "
                "stone entry, bracketed cornice 11.6m, stepped parapet 12.9m blank name panel "
                "(manifest 6.5m rejected), side light wells, rear arched openings+balcony "
                "landings, skylights+PV array. No generator, no photo textures.", texture="brick")
