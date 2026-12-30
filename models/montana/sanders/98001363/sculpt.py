#!/usr/bin/env python3
"""MANUAL bespoke: Symes Hotel, Hot Springs (98001363).
Read S7 + Photos pp.1,3,5,7,9,11,13,15,17,19,21 (photo captions in S7
Section 10: 1-2 view NW, 3 view NE, 4-5 view SW, 6 men's bath interior,
7 boiler/laundry NW, 8 boiler+coal NE, 9 garage/workshop NW, 10 garage NE,
11 tourist cabins NW).
Evidence: 1930 one-story Mission Style hotel, symmetrical facade, centre
and end cross-wings, central wing slightly higher, Spanish curvilinear
parapets hiding gable ends, quatrefoil glazing in round openings below
parapets, stucco walls, multi-paned sash, multi-colored hexagonal roof
tiles, double-bay porte-cochere with massive square columns + decorative
brackets. By c.1931 two-story rear wing behind central cross-wing with
multi-stepped parapet to low gable; east cross-wing apartment + screened
porch. By 1940 second story over central+west wings, solarium with
multi-paned windows atop porte-cochere, another two-story north addition
almost doubling rear wing. By 1945 concrete T-beam carport in front of
porte-cochere with sunbathing roof, lobby expanded into one porte bay with
picture windows, east wing front moved out to cross-gable plane, neon
'Symes Hotel' sign on east side of central wing (blank panel modeled, no
lettering), smaller signs on porte-cochere. Windows mostly 1/1 double-hung,
some pairs, small bathroom units, multipane first floor + solarium. Porches
on built-up wood posts run almost length of north/south sides of rear
additions (photos pp.7,9). Contributing boiler/laundry, coal shed,
garage/workshop, 6-bay garage, six tourist cabins are separate buildings.
FOOTPRINT: Overture/OSM polygon (x -23.9..26.3, y -35.3..37.9) is hotel
main E-W bar + long north rear wing + long narrow south protrusion. South
protrusion (22m) modeled as porte-cochere + solarium near facade and low
open carport canopy beyond (1945 T-beam carport), NOT solid wing - its
length in polygon is suspect/merged, flagged. Separate contributing
buildings not in polygon, not modeled. Principal facade south (photos
pp.1,3; porte-cochere, curvilinear parapet east wing).
Heights: Overture eave 4.79/total 7.99; 2-story central/west/rear parapet
7.4m, east 1-story wing 4.4m, sign top 8.8m by photo proportion.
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
 {'gersId':'6a21d400-2a3a-4336-ad30-b8a2f4d6dbda','version':2,
  'outline':[[-114.6719982,47.6106895],[-114.672149,47.6106882],[-114.6721426,47.6103343],[-114.6722613,47.6103333],[-114.6722619,47.6103644],[-114.672385,47.6103634],[-114.6723825,47.6102207],[-114.6721324,47.6102227],[-114.6721289,47.6100273],[-114.6720371,47.6100281],[-114.6720394,47.6101599],[-114.6720406,47.6102287],[-114.6717169,47.6102313],[-114.6717187,47.6103336],[-114.6717885,47.610333],[-114.6717889,47.6103556],[-114.671992,47.6103539],[-114.6719982,47.6106895]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "98001363", "6a21d400-2a3a-4336-ad30-b8a2f4d6dbda"
def T(u, v): return [u, v]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def center(u0, u1, v0, v1): B.c = ((u0+u1)/2, (v0+v1)/2)
    def block(u0, u1, v0, v1, eave, ridge=None, axis="u"):
        center(u0, u1, v0, v1)
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], eave, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)
            B.strip(seg[0], seg[1], eave-0.24, eave, "trim", 0.1)
        if ridge is None:
            a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
            g.quad("roof", P(a, eave-0.4), P(bb, eave-0.4), P(c, eave-0.4), P(d, eave-0.4), u=5, v=3, normal=[0, 1, 0]); return
        # shallow gable behind parapet, inset so parapet hides ends (S7)
        if axis == "u":
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0+0.4, v0+0.5), eave-0.35), (T(u1-0.4, v0+0.5), eave-0.35), (T(u1-0.4, vm), ridge), (T(u0+0.4, vm), ridge))
            B.roof_quad("roof", (T(u1-0.4, v1-0.5), eave-0.35), (T(u0+0.4, v1-0.5), eave-0.35), (T(u0+0.4, vm), ridge), (T(u1-0.4, vm), ridge))
        else:
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u1-0.5, v0+0.4), eave-0.35), (T(u1-0.5, v1-0.4), eave-0.35), (T(um, v1-0.4), ridge), (T(um, v0+0.4), ridge))
            B.roof_quad("roof", (T(u0+0.5, v1-0.4), eave-0.35), (T(u0+0.5, v0+0.4), eave-0.35), (T(um, v0+0.4), ridge), (T(um, v1-0.4), ridge))
    def parapet_curve(u0, u1, v, base, peak, seg_dir=1):
        """Curvilinear/stepped Mission parapet along south face v, approximated
        by stepped wall strips (photo pp.1,3,7 east wing)."""
        center(u0, u1, v-2, v+2)
        n = 13
        for i in range(n):
            t = (i+0.5)/n; h = base + (peak-base) * (1 - (2*t-1)**2) ** 0.7
            a = T(u0+(u1-u0)*i/n, v); bb = T(u0+(u1-u0)*(i+1)/n, v)
            B.wall(a, bb, h, "wall", base-0.15, 0.09)
            B.strip(a, bb, h-0.14, h, "trim", 0.13)
    def stepped_parapet(seg, base, peak):
        n = 7
        for i in range(n):
            t = abs((i+0.5)/n*2-1); h = peak - (peak-base)*t
            a = [seg[0][0]+(seg[1][0]-seg[0][0])*i/n, seg[0][1]+(seg[1][1]-seg[0][1])*i/n]
            bb = [seg[0][0]+(seg[1][0]-seg[0][0])*(i+1)/n, seg[0][1]+(seg[1][1]-seg[0][1])*(i+1)/n]
            B.wall(a, bb, h, "wall", base-0.15, 0.09)

    # main bar: west 2-story, central 2-story slightly higher, east 1-story
    block(-23.8, -5.0, -13.8, 1.8, 7.0, 7.45, "u")
    block(-5.0, 5.6, -13.8, 1.0, 7.4, 7.8, "v")
    block(5.6, 26.2, -12.9, -1.5, 4.4, 4.85, "u")
    block(-6.0, 5.5, 1.0, 37.8, 7.0, 7.45, "v")   # north rear additions
    # curvilinear parapets: east wing front cross-gable + west/central stepped
    parapet_curve(13.5, 26.2, -12.9, 4.4, 6.1)
    parapet_curve(5.6, 13.5, -12.9, 4.4, 5.3)
    center(5.6, 26.2, -12.9, -1.5)
    seg = S(5.6, -12.9, 26.2, -12.9)
    B.disc(seg[0], seg[1], 0.69, 1.15, 4.95, mat="accent", off=0.17, ring=True)  # quatrefoil round opening
    B.rect(seg[0], seg[1], 0.69, 0.1, 4.45, 5.25, mat="trim", trim=False, mullions=0)
    B.rect(seg[0], seg[1], 0.69, 0.85, 4.8, 4.9, mat="trim", trim=False, mullions=0)
    center(-23.8, -5.0, -13.8, 1.8)
    stepped_parapet(S(-23.8, -13.8, -5.0, -13.8), 7.0, 7.85)
    center(-5.0, 5.6, -13.8, 1.0)
    stepped_parapet(S(-5.0, -13.8, 5.6, -13.8), 7.4, 8.35)
    seg = S(-5.0, -13.8, 5.6, -13.8)
    B.disc(seg[0], seg[1], 0.5, 0.8, 7.75, mat="accent", off=0.17, ring=True)
    center(-6.0, 5.5, 1.0, 37.8)
    stepped_parapet(S(5.5, 37.8, -6.0, 37.8), 7.0, 7.8)
    # south facade fenestration
    center(-23.8, -5.0, -13.8, 1.8)
    seg = S(-23.8, -13.8, -5.0, -13.8)
    for t in (0.12, 0.3, 0.48, 0.66, 0.84):
        B.rect(seg[0], seg[1], t, 1.5, 4.5, 6.3, mullions=1)       # 2nd floor pairs
        B.rect(seg[0], seg[1], t, 1.3, 1.1, 3.2, mullions=1)
    for t in (0.21, 0.57, 0.93):  # small bathroom windows
        B.rect(seg[0], seg[1], t, 0.55, 5.2, 6.2, mullions=0)
    B.door(seg[0], seg[1], 0.39, w=1.1, h0=0.15, h1=2.7, transom=False)
    center(-5.0, 5.6, -13.8, 1.0)
    seg = S(-5.0, -13.8, 5.6, -13.8)
    for t in (0.18, 0.5, 0.82):
        B.rect(seg[0], seg[1], t, 1.6, 4.7, 6.6, mullions=2)
    B.rect(seg[0], seg[1], 0.22, 2.6, 0.9, 3.4, mullions=2)  # lobby picture window
    B.door(seg[0], seg[1], 0.58, w=1.5, h0=0.15, h1=2.9, double=True, transom=True)
    B.rect(seg[0], seg[1], 0.85, 1.8, 0.9, 3.4, mullions=1)
    center(5.6, 26.2, -12.9, -1.5)
    seg = S(5.6, -12.9, 26.2, -12.9)
    for t in (0.14, 0.34, 0.54, 0.86):
        B.rect(seg[0], seg[1], t, 1.7, 1.1, 3.3, mullions=2)
    B.door(seg[0], seg[1], 0.7, w=1.1, h0=0.15, h1=2.7, transom=False)
    seg = S(26.2, -12.9, 26.2, -1.5)  # east end screened porch (photo p.3 right)
    B.rect(seg[0], seg[1], 0.5, 3.4, 0.7, 3.4, mullions=3)
    # west end + north rear wing sides with porches (photos pp.5,7,9)
    center(-23.8, -5.0, -13.8, 1.8)
    seg = S(-23.8, 1.8, -23.8, -13.8)
    for t in (0.3, 0.55, 0.8):
        B.rect(seg[0], seg[1], t, 1.2, 4.5, 6.3, mullions=1)
        B.rect(seg[0], seg[1], t, 1.2, 1.1, 3.2, mullions=1)
    center(-6.0, 5.5, 1.0, 37.8)
    for seg, sgn in [(S(5.5, 2.0, 5.5, 36.8), 1), (S(-6.0, 36.8, -6.0, 2.0), -1)]:
        for i in range(9):
            t = (i+0.5)/9
            B.rect(seg[0], seg[1], t, 1.25, 4.5, 6.3, mullions=1)
            if i % 2 == 0:
                B.door(seg[0], seg[1], t, w=1.0, h0=0.15, h1=2.6, transom=False)
            else:
                B.rect(seg[0], seg[1], t, 1.25, 1.1, 3.1, mullions=1)
        # porch: posts + flat canopy along side
        x = seg[0][0] + sgn*1.7
        for i in range(10):
            y = 3.2 + i*3.55
            B.column(x, y, 0, 3.15, r=0.11, mat="trim", square=True)
        a, bb = T(min(seg[0][0], x)-0.15, 2.2), T(max(seg[0][0], x)+0.15, 2.2)
        c, d = T(max(seg[0][0], x)+0.15, 37.2), T(min(seg[0][0], x)-0.15, 37.2)
        g.quad("roof", P(a, 3.3), P(bb, 3.3), P(c, 3.3), P(d, 3.3), u=1, v=8, normal=[0, 1, 0])
        g.quad("trim", P(a, 3.05), P(bb, 3.05), P(bb, 3.3), P(a, 3.3), u=1, v=1)
    seg = S(5.5, 37.8, -6.0, 37.8)
    for t in (0.25, 0.5, 0.75):
        B.rect(seg[0], seg[1], t, 1.3, 4.5, 6.3, mullions=1)
        B.rect(seg[0], seg[1], t, 1.3, 1.1, 3.2, mullions=1)
    # porte-cochere: double bay, massive square columns, brackets, solarium above
    for cx in (-4.4, -1.3, 1.9):
        B.column(cx, -19.2, 0, 3.6, r=0.42, mat="wall", square=True)
        g.box("trim", [cx, 3.75, 19.2], [1.15, 0.3, 1.15])
    a, bb, c, d = T(-5.2, -20.0), T(2.7, -20.0), T(2.7, -13.6), T(-5.2, -13.6)
    g.quad("roof", P(a, 3.95), P(bb, 3.95), P(c, 3.95), P(d, 3.95), u=3, v=2, normal=[0, 1, 0])
    center(-5.2, 2.7, -20.0, -13.6)
    seg = S(-5.2, -20.0, 2.7, -20.0)
    B.strip(seg[0], seg[1], 3.35, 3.95, "wall", 0.05)
    for t in (0.28, 0.72):  # blank sign panels on porte (no lettering)
        B.rect(seg[0], seg[1], t, 1.7, 3.45, 3.85, mat="accent", trim=False, mullions=0)
    # solarium atop porte-cochere: glazed multi-pane box
    block(-4.6, 2.1, -19.4, -14.2, 6.15, None)
    center(-4.6, 2.1, -19.4, -14.2)
    for seg in [S(-4.6, -19.4, 2.1, -19.4), S(2.1, -19.4, 2.1, -14.2), S(-4.6, -14.2, -4.6, -19.4)]:
        B.rect(seg[0], seg[1], 0.5, 4.6 if seg[0][1] == seg[1][1] else 3.4, 4.35, 5.9, mullions=4)
    # long low carport canopy south (1945 T-beam; polygon protrusion, flagged)
    for cx in (-4.3, 1.8):
        for cy in (-34.6, -29.5, -24.4):
            B.column(cx, cy, 0, 3.0, r=0.2, mat="trim", square=True)
    a, bb, c, d = T(-5.0, -35.3), T(2.5, -35.3), T(2.5, -20.0), T(-5.0, -20.0)
    g.quad("roof", P(a, 3.25), P(bb, 3.25), P(c, 3.25), P(d, 3.25), u=2, v=5, normal=[0, 1, 0])
    center(-5.0, 2.5, -35.3, -20.0)
    seg = S(-5.0, -35.3, 2.5, -35.3); B.strip(seg[0], seg[1], 2.75, 3.25, "wall", 0.05)
    # blank roof sign board on central/east (neon sign, no lettering)
    g.box("accent", [3.4, 8.35, 11.5], [5.2, 0.8, 0.16])
    for cx in (1.2, 5.6):
        g.box("trim", [cx, 7.9, 11.5], [0.14, 0.9, 0.14])
    # chimneys (photos)
    for (cx, cy, h) in [(-14.0, -4.0, 8.6), (0.5, 20.0, 8.4), (16.0, -6.0, 6.2)]:
        g.box("wall", [cx, h-0.7, -cy], [0.7, 1.6, 0.7])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Symes Hotel", GERS, B,
        [0.88, 0.82, 0.72, 1], [0.56, 0.43, 0.35, 1], [0.22, 0.34, 0.36, 1], 7.4, 8.8,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15,17,19,21 viewed. Mission stucco, curvilinear/stepped parapets hiding gables, quatrefoil round window, 2-story central/west + north rear wing with side porches, 1-story east wing, double-bay porte-cochere with massive columns + solarium, long carport canopy, blank sign board (no lettering). Parapet 7.4m/sign 8.8m photo proportion (Overture total 7.99m rooted). South polygon protrusion modeled open carport, flagged; separate contributing buildings not modeled. No generator, no photo textures.",
        texture="ashlar")
