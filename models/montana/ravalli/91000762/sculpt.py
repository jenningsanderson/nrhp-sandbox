#!/usr/bin/env python3
"""MANUAL bespoke: Stevensville Feed Mill (91000762), 1918 + ca.1930 + ca.1946 elevator.
Read Section 7 + Photos pp.1,3 (captions 2,4) viewed.
Evidence: group of wood-frame/metal grain buildings, 407 Main St. Two
front-facing single-story wood-frame gable-roofed buildings present stepped
parapet false fronts EAST to Main St, galvanized corrugated iron roofs,
wooden weatherboard siding (white in photos). Original (north, NE corner):
false front east, large plate-glass metal-framed storefront wrapping NE
corner, single-light door, painted sign panels on parapet (modeled blank /
checkerboard, NO lettering), north gable roofline extends over outdoor
concrete walkway/loading ramp. Second building ca.1930, 19ft south of
original, higher stepped parapet, single entrance door east, single upper
window centred in parapet, large fixed windows removed (blank front in
photo p.3). Flat-roofed connecting addition between them (retail, storefront
glazing east). Frame grain elevator at WEST end: reaches 28ft and 36ft,
mechanical elevator high point ~50ft above ground, largest silo protrudes
through mill roof, two free-standing silos north, six small round metal
bins on high platform south of elevator, exposed round metal ducts.
Non-contributing ca.1973 boiler room + 1985 equipment storage (SW) NOT
modeled.
FOOTPRINT: Overture polygon 36.8x30.4m is the whole complex incl.
non-contributing parts; modeled contributing complex within its extremes
(east front x=16.15, north y=13.45, south y=-16.95, west x=-20.63), flagged.
Heights from text: elevator 28/36/50ft = 8.53/10.97/15.24m override
manifest total8.19. Eave4.4/parapets by photo proportion.
Local: u east, v north (plan metres, footprint centroid origin, axis-aligned).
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
 {'gersId':'a98d4f48-9b7e-4db4-a764-b2a1e587e8e9','version':2,
  'outline':[[-114.094351,46.5080242],[-114.094351,46.5079164],[-114.0941767,46.5079164],[-114.0941767,46.5078629],[-114.0939487,46.5078628],[-114.0939486,46.5081379],[-114.0944287,46.508138],[-114.0944288,46.5080242],[-114.094351,46.5080242]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000762", "a98d4f48-9b7e-4db4-a764-b2a1e587e8e9"
def T(u, v): return [u, v]
def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE = 4.4

def build():
    pts, b = footprint(GERS)
    main = Builder(pts); G = main.g
    def blk(u0, u1, v0, v1):
        B = Builder([T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]); B.g = G
        faces = {"v0": seg(u0, v0, u1, v0), "v1": seg(u1, v1, u0, v1),
                 "u0": seg(u0, v1, u0, v0), "u1": seg(u1, v0, u1, v1)}
        return B, faces
    def box(u0, u1, v0, v1, h0, h1, mat="wall"):
        B, f = blk(u0, u1, v0, v1)
        for s in f.values(): B.wall(s[0], s[1], h1, mat, h0, 0)
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        G.quad(mat, P(a, h1), P(bb, h1), P(c, h1), P(d, h1), u=2, v=2, normal=[0, 1, 0])
        return B, f
    def gable_ew(u0, u1, v0, v1, eave, ridge, mat="roof"):
        vm = (v0 + v1) / 2
        G.quad(mat, P(T(u0, v0), eave), P(T(u1, v0), eave), P(T(u1, vm), ridge), P(T(u0, vm), ridge), u=8, v=3)
        G.quad(mat, P(T(u1, v1), eave), P(T(u0, v1), eave), P(T(u0, vm), ridge), P(T(u1, vm), ridge), u=8, v=3)
        for u in (u0, u1):
            G.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))
    def false_front(u_face, v0, v1, parapet_h, step_h):
        # stepped parapet panel at east face u_face, spanning v0..v1
        vm = (v0 + v1) / 2
        box(u_face-0.35, u_face, v0, v0+2.2, EAVE, step_h, "wall")
        box(u_face-0.35, u_face, v1-2.2, v1, EAVE, step_h, "wall")
        box(u_face-0.35, u_face, v0+2.2, v1-2.2, EAVE, parapet_h, "wall")
        box(u_face-0.5, u_face+0.12, v0+2.1, v1-2.1, parapet_h, parapet_h+0.18, "trim")
        box(u_face-0.5, u_face+0.12, v0-0.1, v0+2.3, step_h, step_h+0.15, "trim")
        box(u_face-0.5, u_face+0.12, v1-2.3, v1+0.1, step_h, step_h+0.15, "trim")
    def checker(B, s, t, w=1.5, h0=2.9, h1=4.3):
        # Purina checkerboard sign panel, no lettering: dark panel + light squares
        B.poly(s[0], s[1], t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.09)
        n, L = B.outward(s[0], s[1])
        for r in range(3):
            for c in range(3):
                if (r + c) % 2: continue
                tt = t + ((c-1) * w/3) / L
                B.poly(s[0], s[1], tt, w/3-0.04,
                       [(-.5, h0+r*(h1-h0)/3+0.02), (.5, h0+r*(h1-h0)/3+0.02),
                        (.5, h0+(r+1)*(h1-h0)/3-0.02), (-.5, h0+(r+1)*(h1-h0)/3-0.02)],
                       "trim", 0.115)
    def sign_panel(B, s, t, w, h0, h1):
        B.poly(s[0], s[1], t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.1)
        B.poly(s[0], s[1], t, w-0.3, [(-.5, h0+0.12), (.5, h0+0.12),
                                      (.5, h1-0.12), (-.5, h1-0.12)], "trim", 0.12)
    # --- original north building: u -14..16.15, v 0.88..13.45
    Bn, fn = blk(-14, 16.15, 0.88, 13.45)
    for name, s in fn.items():
        Bn.wall(s[0], s[1], EAVE, "wall", 0, 0)
        Bn.strip(s[0], s[1], 0, 0.35, "trim", 0.05)
    gable_ew(-14.3, 15.8, 0.55, 13.78, EAVE, 7.1)
    false_front(16.15, 0.88, 13.45, 7.7, 6.3)
    e = fn["u1"]  # east front, v0->v1 (south to north)
    # plate-glass storefront wrapping corner + door (photo p.1)
    for t in (0.30, 0.52, 0.74):
        Bn.rect(e[0], e[1], t, 2.3, 0.55, 3.15, mullions=1)
    Bn.door(e[0], e[1], 0.90, w=1.05, h0=0.2, h1=2.7, double=False, transom=False)
    checker(Bn, e, 0.16); checker(Bn, e, 0.62, h0=3.35, h1=4.6)
    sign_panel(Bn, e, 0.5, 5.2, 6.55, 7.35)   # parapet sign, blank
    # north elevation: storefront wrap at east end, door, checker, loading canopy
    n = fn["v1"]  # u1->u0 (east to west)
    for t in (0.07, 0.16):
        Bn.rect(n[0], n[1], t, 2.2, 0.55, 3.15, mullions=1)
    Bn.door(n[0], n[1], 0.42, w=1.05, h0=0.2, h1=2.7, double=False, transom=False)
    checker(Bn, n, 0.30)
    # roofline extends over walkway/loading ramp along north (text)
    G.quad("roof", P(T(-8, 15.1), 3.55), P(T(15.8, 15.1), 3.55),
           P(T(15.8, 13.45), EAVE+0.15), P(T(-8, 13.45), EAVE+0.15), u=8, v=1)
    for u in range(-7, 16, 4):
        p = T(u, 14.9); Bn.column(p[0], p[1], 0, 3.55, r=0.07, square=True)
    box(-8, 15.8, 13.45, 15.0, 0, 0.28, "trim")  # concrete walkway/ramp
    # --- ca.1930 south building: u -14.68..16.15, v -16.95..-4.91 (19ft gap)
    Bs, fs = blk(-14.68, 16.15, -16.95, -4.91)
    for name, s in fs.items():
        Bs.wall(s[0], s[1], EAVE, "wall", 0, 0)
        Bs.strip(s[0], s[1], 0, 0.35, "trim", 0.05)
    gable_ew(-14.98, 15.8, -17.28, -4.58, EAVE, 7.1)
    false_front(16.15, -16.95, -4.91, 8.3, 6.7)  # higher stepped parapet (text)
    e = fs["u1"]
    Bs.door(e[0], e[1], 0.38, w=1.1, h0=0.2, h1=2.75, double=False, transom=False)
    Bs.rect(e[0], e[1], 0.5, 1.15, 5.6, 6.9, mullions=0)  # single upper window in parapet
    checker(Bs, e, 0.72); checker(Bs, e, 0.14, h0=3.2, h1=4.45)
    sign_panel(Bs, e, 0.5, 4.6, 7.15, 7.95)
    # covered-over side windows: blank weatherboard panels south side (text)
    s = fs["v0"]
    for t in (0.25, 0.45, 0.65):
        Bs.poly(s[0], s[1], t, 1.1, [(-.5, 1.8), (.5, 1.8), (.5, 3.2), (-.5, 3.2)], "trim", 0.06)
    # --- flat-roofed connecting addition in the 19ft gap, east portion
    Bc, fc = blk(2.0, 16.15, -4.91, 0.88)
    for name, s in fc.items():
        if name == "u0": continue
        Bc.wall(s[0], s[1], 4.65, "wall", 0, 0)
    box(1.8, 16.3, -5.1, 1.07, 4.65, 4.9, "roof")  # flat roof slab
    e = fc["u1"]
    for t in (0.22, 0.5, 0.78):  # storefront glazing east (photos)
        Bc.rect(e[0], e[1], t, 1.35, 0.5, 3.3, mullions=0)
    sign_panel(Bc, e, 0.5, 3.4, 3.7, 4.45)
    # --- frame grain elevator, west end: 28ft/36ft stages, mech. to 50ft
    Be, fe = blk(-20.63, -14.2, 2.2, 11.6)
    for name, s in fe.items():
        Be.wall(s[0], s[1], 8.53, "wall", 0, 0)  # 28ft
    gable_ew(-20.9, -13.9, 1.9, 11.9, 8.53, 10.97)  # 36ft gable top
    # upper headhouse block
    box(-19.6, -15.6, 4.6, 9.2, 8.53, 10.4, "wall")
    # mechanical elevator leg rising above peak to ~50ft (15.24m)
    box(-18.3, -17.2, 6.35, 7.45, 10.4, 15.24, "wall")
    box(-18.45, -17.05, 6.2, 7.6, 15.24, 15.5, "roof")
    # three galvanized silos north: two free-standing, largest through roof
    for (u, v, r, h) in [(-19.2, 13.9, 1.65, 9.6), (-15.9, 13.9, 1.65, 9.6),
                         (-12.6, 10.8, 1.85, 10.6)]:
        G.cylinder("roof", [u, 0, -v], r, h, segments=18)
        G.cone("accent", [u, h, -v], r+0.12, 1.15, segments=18)
    # six small round bins on high platform south of elevator
    box(-20.4, -14.6, -3.6, 0.6, 3.9, 4.15, "accent")  # platform
    for i in range(6):
        u = -19.7 + (i % 3) * 2.15; v = -2.7 + (i // 3) * 2.3
        G.cylinder("roof", [u, 4.15, -v], 0.92, 3.1, segments=14)
        G.cone("accent", [u, 7.25, -v], 1.0, 0.65, segments=14)
    for u in (-20.2, -17.5, -14.8):
        for v in (-3.4, 0.4):
            p = T(u, v); Be.column(p[0], p[1], 0, 3.9, r=0.09, square=True)
    return main

if __name__ == "__main__":
    B = build()
    write_model(REF, "Stevensville Feed Mill", GERS, B,
        [0.92, 0.91, 0.87, 1], [0.62, 0.63, 0.64, 1], [0.18, 0.19, 0.20, 1],
        EAVE, 15.5,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Contributing complex: "
        "two white weatherboard false-front gable buildings east to Main St "
        "(stepped parapets, blank/checkerboard sign panels, no lettering, "
        "plate-glass storefronts), flat-roof connector in 19ft gap, frame "
        "grain elevator west 28/36ft with mechanical leg to 50ft (15.24m, "
        "text), 3 silos, 6 bins on platform, north loading canopy. "
        "Non-contributing boiler/storage omitted; footprint is whole "
        "complex, flagged. No generator, no photo textures.",
        texture="clapboard")
