#!/usr/bin/env python3
"""MANUAL bespoke: Kerr House (94000899), Kalispell, 136 Fifth Ave W, 1900.
Read S7 + Photos pp.1,3,5,7,9 (p.9 = contributing rear garage, NOT modeled;
matched building is the house, garage flagged). Evidence: transitional
Colonial Revival brick residence, cross-gabled, integrated full-width front
porch Tuscan columns on brick piers to ground, single/paired/triple 1/1
wooden double-hung windows, decorative shingle gable ends, angled-brick row
over first-floor relieving arches, engaged rear porch original, random
native rock foundation, wide-eaved wood-shingle roof.
Photos: front (west) steep shingled gable, triple window, small triangular
vent in peak, brick ground floor, paired window left/north, door right/south,
4 Tuscan columns, slatted porch skirt; south side long brick wall 2 narrow
windows, cross-gable near rear w/ single window; rear (east) shingled gable
paired window, engaged porch w/ panelled rail, small brick window left.
Footprint 18.0x11.2m rotated 11deg: u=east(depth), v=north(width); front
west short edge (Fifth Ave W frontage). Porches inside footprint ends.
Heights: eave 4.3, peak 8.4 (manifest total 8.41; ML 5.84 read as neither
eave nor peak for 1.5-story steep gable, flagged)."""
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
 {'gersId':'44556bbd-9f5d-41d2-b32e-b503a93ce15a','version':2,
  'outline':[[-114.3207063,48.1947728],[-114.3204671,48.1948025],[-114.3204947,48.1949022],[-114.3207339,48.1948735],[-114.3207063,48.1947728]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000899", "44556bbd-9f5d-41d2-b32e-b503a93ce15a"
A = math.radians(11); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, TOP = 4.3, 8.4
U0, U1, V0, V1 = -6.8, 7.0, -5.6, 5.6   # main block; porches u[-9,-6.8] & [7,9]
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"front": S(U0, V1, U0, V0), "south": S(U0, V0, U1, V0),
             "rear": S(U1, V0, U1, V1), "north": S(U1, V1, U0, V1)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.07)       # native rock foundation
        B.strip(seg[0], seg[1], 3.95, 4.3, "trim", 0.13)     # wide eave/frieze
    def at_u(u): return (u-U0)/(U1-U0)
    def at_v(v): return (v-V0)/(V1-V0)
    # front ground: paired window north(left in photo), door south(right)
    f = faces["front"]
    B.rect(f[0], f[1], 1-at_v(2.6), 1.7, 1.05, 3.0, mullions=1)
    B.door(f[0], f[1], 1-at_v(-2.4), w=1.15, h0=0.55, h1=2.95, transom=True)
    # angled-brick relieving arch row over front window
    for i in range(9):
        B.rect(f[0], f[1], 1-at_v(2.6)+(i-4)*0.022, 0.14, 3.08, 3.32, mat="wall", trim=False, mullions=0)
    # south side (p.5): two narrow windows + cross-gable bay window
    s = faces["south"]
    for u in (-3.5, 0.5):
        B.rect(s[0], s[1], at_u(u), 0.95, 1.15, 2.95, mullions=0)
    B.rect(s[0], s[1], at_u(4.6), 1.05, 1.1, 3.0, mullions=0)
    # north side inferred mirror-ish
    n = faces["north"]
    for u in (-3.0, 1.0, 4.6):
        B.rect(n[0], n[1], 1-at_u(u), 0.95, 1.15, 2.95, mullions=0)
    # rear ground (p.7): small window north, door+window under rear porch
    r = faces["rear"]
    B.rect(r[0], r[1], at_v(3.9), 0.8, 1.5, 2.6, mullions=0)
    B.door(r[0], r[1], at_v(-1.8), w=1.1, h0=0.55, h1=2.9, transom=False)
    B.rect(r[0], r[1], at_v(0.6), 1.0, 1.15, 2.9, mullions=0)
    # ---- main roof: ridge along u, shingled gable ends front/rear ----
    def gable_roof(u0, u1, v0, v1, eave, top, axis):
        if axis == "u":
            cv = (v0+v1)/2
            B.roof_quad("roof", (T(u0-0.45, v0-0.45), eave), (T(u1+0.45, v0-0.45), eave),
                        (T(u1+0.45, cv), top), (T(u0-0.45, cv), top))
            B.roof_quad("roof", (T(u1+0.45, v1+0.45), eave), (T(u0-0.45, v1+0.45), eave),
                        (T(u0-0.45, cv), top), (T(u1+0.45, cv), top))
            for u in (u0, u1):
                g.triangle("accent", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, cv), top))
        else:
            cu = (u0+u1)/2
            B.roof_quad("roof", (T(u1+0.4, v0-0.4), eave), (T(u1+0.4, v1+0.4), eave),
                        (T(cu, v1+0.4), top), (T(cu, v0-0.4), top))
            B.roof_quad("roof", (T(u0-0.4, v1+0.4), eave), (T(u0-0.4, v0-0.4), eave),
                        (T(cu, v0-0.4), top), (T(cu, v1+0.4), top))
            for v in (v0-0.42, v1+0.42):
                g.triangle("accent", P(T(u0, v), eave), P(T(u1, v), eave), P(T(cu, v), top))
    # front gable extends over front porch (integrated): u from -9
    gable_roof(-9.0, U1, V0, V1, EAVE, TOP, "u")
    # cross gable near rear, ridge along v, slightly lower
    gable_roof(2.2, 7.0, V0, V1, EAVE, 7.9, "v")
    # gable windows: front triple + triangular vent; rear pair; cross ends single
    fseg = S(-9.02, V1, -9.02, V0)
    for v in (-1.55, 0, 1.55):
        B.rect(fseg[0], fseg[1], 1-at_v(v), 1.25, 5.15, 7.0, mullions=0)
    B.poly(fseg[0], fseg[1], 0.5, 1.1, [(-.5, 7.45), (.5, 7.45), (0, 8.05)], "accent", 0.08)
    B.poly(fseg[0], fseg[1], 0.5, 1.35, [(-.5, 7.38), (.5, 7.38), (0, 8.14)], "trim", 0.055)
    rseg = S(U1+0.02, V0, U1+0.02, V1)
    for v in (-0.85, 0.85):
        B.rect(rseg[0], rseg[1], at_v(v), 1.25, 5.15, 7.0, mullions=0)
    for vv, flip in [(V0-0.48, False), (V1+0.48, True)]:
        seg = S(2.2, vv, 7.0, vv)
        B.rect(seg[0], seg[1], 0.5, 1.05, 5.2, 6.9, mullions=0)
    # decorative shingle band under front gable windows
    B.strip(fseg[0], fseg[1], 4.45, 5.05, "roof", 0.04)
    # ---- front porch: Tuscan columns on brick piers, slatted skirt ----
    def porch(u_edge, v_from, v_to, rear=False):
        seg = S(u_edge, v_from, u_edge, v_to); a, bb = seg
        B.strip(a, bb, 3.72, 4.3, "trim", 0.05)          # porch frieze under gable
        B.strip(a, bb, 0.45, 0.62, "trim", 0.03)         # deck edge
        if rear:  # panelled rail (p.7)
            B.strip(a, bb, 0.62, 1.45, "trim", 0.02)
            for i in range(6):
                B.rect(a, bb, (i+0.5)/6, 1.15, 0.78, 1.32, mat="trim", trim=False, mullions=0)
        else:     # slatted skirt below deck
            for i in range(36):
                B.rect(a, bb, (i+0.5)/36, 0.09, 0.02, 0.45, mat="trim", trim=False, mullions=0)
        for t in (0.03, 0.36, 0.64, 0.97):
            px = a[0]+(bb[0]-a[0])*t; py = a[1]+(bb[1]-a[1])*t
            yaw = math.atan2(-EU[1], EU[0])
            g.box("wall", [px, 0.45, -py], [0.55, 0.9, 0.55], yaw=yaw)   # brick pier
            B.column(px, py, 0.9, 3.72, r=0.16)                            # Tuscan column
    porch(-9.0, V1, V0)
    porch(9.0, V0, V1, rear=True)
    # porch decks + rear porch shed roof
    def slab(u0, v0, u1, v1, h, mat="trim"):
        a, bb, cc, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad(mat, P(a, h), P(bb, h), P(cc, h), P(d, h), u=3, v=2, normal=[0, 1, 0])
    slab(-9.1, V0, U0, V1, 0.62); slab(U1, V0, 9.1, V1, 0.62)
    B.roof_quad("roof", (T(U1, V0-0.3), 4.15), (T(U1, V1+0.3), 4.15),
                (T(9.35, V1+0.3), 3.55), (T(9.35, V0-0.3), 3.55))
    B.steps(*S(-9.0, -3.3, -9.0, -1.5), 0.5, w=1.9, top=0.62, n=3)
    B.steps(*S(9.0, 2.2, 9.0, 4.0), 0.5, w=1.8, top=0.62, n=3)
    # brick chimney near ridge, front-of-centre (photos)
    yaw = math.atan2(-EU[1], EU[0]); c = T(-1.5, 0.9)
    g.box("wall", [c[0], 8.35, -c[1]], [0.85, 1.9, 0.85], yaw=yaw)
    g.box("wall", [c[0], 9.22, -c[1]], [1.05, 0.22, 1.05], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Kerr House", GERS, B,
      [0.50, 0.29, 0.23, 1], [0.32, 0.28, 0.25, 1], [0.23, 0.20, 0.18, 1], EAVE, TOP,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Brick 1.5-story cross-gabled, shingled gable ends, front triple window+triangular vent, integrated front porch Tuscan columns on brick piers, engaged rear porch, rock foundation. Contributing rear garage (p.9) not modeled, flagged. Eave 4.3/peak 8.4 by photo+manifest total. No generator, no photo textures.",
      texture="brick")
