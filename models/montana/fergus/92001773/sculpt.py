#!/usr/bin/env python3
"""MANUAL bespoke: House at 324 W. Corcoran (92001773), Lewistown, 1903.
Read nomination text (Sec.7) + Photos PDF pp.1,3 (captions pp.2,4),
cache-first. NOT the generic generator.
Evidence: square cubic two-story stone residence, steeply sloped pyramidal
roof, single hipped dormer centered on street (SE) slope with pair of small
square windows, brick chimney through right (NE) roof slope, concrete
masonry chimney near peak of back slope, exaggerated finial, narrow flat
fascia/boxed soffit, asphalt interlocking shingles; SW attached enclosed
exterior stairway addition with metal roof following stair slope and
diamond-pattern wood lattice walls; one-story hip-roofed entrance porch
approx two-thirds width of two-story mass on SE elevation, original wood
shingles, square wooden posts forming two bays, narrow frieze band matching
balustrade; uncoursed stone masonry various sizes; wood 1/1 double-hung
singly placed except cottage window centered first floor entry elevation;
street elevation two widely spaced second-floor windows, entry below left,
single window below right, square window between; cut stone sills/lintels;
small stone one-story rear extension, hipped wood-shingle roof, decorative
corner porch. Photos: SE front p.1 (porch, dormer, finial, picket fence not
modeled), NE elevation p.3 (side windows, chimney, rear extension).
Footprint (OSM via Overture, u=NE 45deg / v=NW 45deg): L-shape; decomposed
as main cube u[-4.6,5.35] v[-5.0,4.93], SE porch strip v[-7.54,-5.0] over
SW two-thirds, SW stair strip u[-6.0,-4.6], NW rear extension
u[-1.95,5.32] v[4.93,8.63]. Decomposition is interpretation (flagged).
HEIGHT FLAG: Overture ML height 3.38m is impossible for two stories +
pyramidal roof; eave 6.3m / pyramid 10.4m / finial 11.3m by photo proportion.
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
 {'gersId':'0d44b003-8ec4-4ebf-a9af-73d6f37d4587','version':2,
  'outline':[[-109.431737,47.068318],[-109.431774,47.068292],[-109.431657,47.068213],[-109.431552,47.068285],[-109.431703,47.068388],[-109.431771,47.068342],[-109.431737,47.068318]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "92001773", "0d44b003-8ec4-4ebf-a9af-73d6f37d4587"
TH = math.radians(45)
EU = (math.cos(TH), math.sin(TH)); EV = (-math.sin(TH), math.cos(TH))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
EAVE, TOP = 6.3, 10.4

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts); g = B.g
    def center(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def uvbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=-TH)
    def walls(u0, u1, v0, v1, h, mat="wall"):
        center((u0 + u1) / 2, (v0 + v1) / 2)
        for s in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                  seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(s[0], s[1], h, mat)
    def hip_roof(u0, u1, v0, v1, eave, top, inset, mat="roof", over=0.35):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1 - u0) >= (v1 - v0):
            rv = (v0 + v1) / 2; ru0, ru1 = u0 + inset, u1 - inset
            B.roof_quad(mat, (T(u0, v0), eave), (T(u1, v0), eave), (T(ru1, rv), top), (T(ru0, rv), top))
            B.roof_quad(mat, (T(u1, v1), eave), (T(u0, v1), eave), (T(ru0, rv), top), (T(ru1, rv), top))
            g.triangle(mat, P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(ru1, rv), top))
            g.triangle(mat, P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(ru0, rv), top))
        else:
            ru = (u0 + u1) / 2; rv0, rv1 = v0 + inset, v1 - inset
            B.roof_quad(mat, (T(u1, v0), eave), (T(u1, v1), eave), (T(ru, rv1), top), (T(ru, rv0), top))
            B.roof_quad(mat, (T(u0, v1), eave), (T(u0, v0), eave), (T(ru, rv0), top), (T(ru, rv1), top))
            g.triangle(mat, P(T(u0, v1), eave), P(T(u1, v1), eave), P(T(ru, rv1), top))
            g.triangle(mat, P(T(u1, v0), eave), P(T(u0, v0), eave), P(T(ru, rv0), top))

    # ---- main stone cube + pyramidal roof + finial ----
    walls(-4.6, 5.35, -5.0, 4.93, EAVE)
    center(0.37, 0)
    # boxed soffit / narrow fascia band
    for s in [seg(-4.6, -5.0, 5.35, -5.0), seg(5.35, -5.0, 5.35, 4.93),
              seg(5.35, 4.93, -4.6, 4.93), seg(-4.6, 4.93, -4.6, -5.0)]:
        B.strip(s[0], s[1], EAVE - 0.3, EAVE, "trim", 0.22)
        B.strip(s[0], s[1], 0, 0.45, "trim", 0.07)
    apex = (0.37, 0.0)
    corners = [(-5.05, -5.45), (5.8, -5.45), (5.8, 5.38), (-5.05, 5.38)]
    for k in range(4):
        a, b = corners[k], corners[(k + 1) % 4]
        g.triangle("roof", P(T(*a), EAVE), P(T(*b), EAVE), P(T(*apex), TOP))
    # exaggerated finial: stacked ball + spike
    c = T(*apex)
    g.cylinder("trim", [c[0], TOP - 0.1, -c[1]], 0.16, 0.35, segments=10)
    g.cylinder("accent", [c[0], TOP + 0.2, -c[1]], 0.20, 0.4, segments=10, radius_top=0.05)
    g.cylinder("accent", [c[0], TOP + 0.55, -c[1]], 0.045, 0.45, segments=8, radius_top=0.0)
    # hipped dormer centered on SE slope, pair of small square windows
    center(0.37, 0)
    df = seg(-1.05, -4.55, 1.8, -4.55)
    B.wall(df[0], df[1], 8.55, "wall", 6.85, 0.02)
    for t in (0.32, 0.68):
        B.rect(df[0], df[1], t, 0.65, 7.25, 8.25, mullions=0)
    for uu in (-1.05, 1.8):
        g.triangle("wall", P(T(uu, -4.55), 6.85), P(T(uu, -2.8), 8.9), P(T(uu, -4.55), 8.55))
    hip_roof(-1.05, 1.8, -4.55, -2.8, 8.55, 9.2, 0.85, over=0.18)
    # brick chimney NE slope + concrete chimney near peak, back slope
    uvbox("wall", 3.45, 4.25, 0.45, 1.25, 7.2, 10.25)
    uvbox("trim", 3.35, 4.35, 0.35, 1.35, 10.12, 10.3)
    uvbox("trim", -1.15, -0.45, 1.55, 2.25, 8.6, 10.35)

    # street (SE) elevation: 2 upper widely spaced, door left, cottage window
    se = seg(-4.6, -5.0, 5.35, -5.0)
    def tse(u): return (u + 4.6) / 9.95
    for u in (-2.8, 3.2):
        B.rect(se[0], se[1], tse(u), 1.0, 4.25, 5.95, mullions=0)
    B.door(se[0], se[1], tse(-2.8), w=1.1, h0=0.4, h1=2.85)
    B.rect(se[0], se[1], tse(0.2), 1.35, 1.35, 2.65, mullions=1)   # cottage window
    B.rect(se[0], se[1], tse(3.2), 1.0, 1.15, 3.05, mullions=0)
    # NE elevation (p.3)
    ne = seg(5.35, -5.0, 5.35, 4.93)
    for v in (-2.6, 1.6):
        t = (v + 5.0) / 9.93
        B.rect(ne[0], ne[1], t, 1.0, 4.25, 5.95, mullions=0)
        B.rect(ne[0], ne[1], t, 1.0, 1.15, 3.05, mullions=0)
    # SW elevation (partly behind stair addition)
    sw = seg(-4.6, 4.93, -4.6, -5.0)
    for v in (3.4, -3.4):
        t = (4.93 - v) / 9.93
        B.rect(sw[0], sw[1], t, 1.0, 4.25, 5.95, mullions=0)
    B.rect(sw[0], sw[1], (4.93 + 3.4) / 9.93, 1.0, 1.15, 3.05, mullions=0)
    # NW rear elevation upper windows (above rear extension)
    nw = seg(5.35, 4.93, -4.6, 4.93)
    for u in (2.6, -2.6):
        B.rect(nw[0], nw[1], (5.35 - u) / 9.95, 1.0, 4.25, 5.95, mullions=0)

    # ---- SE entrance porch, two-thirds width, two bays, square posts ----
    center(-1.3, -6.3)
    for u in (-4.35, -1.3, 1.75):
        p = T(u, -7.3)
        B.column(p[0], p[1], 0.4, 3.05, r=0.13, mat="trim", square=True)
    uvbox("trim", -4.6, 2.0, -7.54, -5.0, 0.0, 0.4)                # porch floor
    hip_roof(-4.6, 2.0, -7.54, -5.0, 3.25, 4.25, 1.15, over=0.28)  # wood-shingle hip
    pf = seg(-4.6, -7.54, 2.0, -7.54)
    B.strip(pf[0], pf[1], 2.82, 3.08, "trim", 0.10)                 # frieze band
    for i in range(26):                                             # spindle frieze
        B.rect(pf[0], pf[1], (i + 0.5) / 26, 0.07, 2.55, 2.82,
               mat="trim", trim=False, mullions=0)
    for (u0, u1) in [(-4.35, -1.55), (-1.05, 1.75)]:                # balustrade
        uvbox("trim", u0, u1, -7.38, -7.24, 0.95, 1.08)
        for i in range(9):
            u = u0 + (u1 - u0) * (i + 0.5) / 9
            uvbox("trim", u - 0.035, u + 0.035, -7.36, -7.26, 0.4, 0.95)
    B.steps(se[0], se[1], tse(-2.8), w=1.8, top=0.4, n=2)

    # ---- SW enclosed exterior stair addition, lattice walls, sloped roof ----
    center(-5.3, -1.0)
    # side wall (SW face) as lattice panel: frame + grid strips
    lat = seg(-6.0, 2.2, -6.0, -4.6)
    B.wall(lat[0], lat[1], 2.6, "trim", 0.0, 0.0)
    for i in range(13):
        B.rect(lat[0], lat[1], (i + 0.5) / 13, 0.09, 0.25, 2.45,
               mat="accent", trim=False, mullions=0)
    for h in (0.8, 1.5, 2.2):
        B.strip(lat[0], lat[1], h, h + 0.09, "accent", 0.06)
    # sloped metal roof following stair stringer down toward street (SE)
    B.roof_quad("roof", (T(-6.15, -4.75), 1.35), (T(-4.45, -4.75), 1.35),
                (T(-4.45, 2.35), 4.35), (T(-6.15, 2.35), 4.35))
    g.triangle("trim", P(T(-6.0, 2.2), 2.6), P(T(-4.6, 2.2), 2.6), P(T(-4.6, 2.2), 4.3))
    sf = seg(-6.0, -4.6, -4.6, -4.6)
    B.door(sf[0], sf[1], 0.5, w=0.95, h0=0.1, h1=2.2, transom=False)

    # ---- NW one-story stone rear extension, hip roof, corner porch ----
    walls(-1.95, 5.32, 4.93, 8.63, 3.15)
    hip_roof(-1.95, 5.32, 4.93, 8.63, 3.32, 4.35, 1.5, over=0.3)
    center(1.7, 6.8)
    ext_ne = seg(5.32, 4.93, 5.32, 8.63)
    B.rect(ext_ne[0], ext_ne[1], 0.45, 1.0, 1.05, 2.65, mullions=0)
    ext_nw = seg(5.32, 8.63, -1.95, 8.63)
    for t in (0.3, 0.68):
        B.rect(ext_nw[0], ext_nw[1], t, 1.0, 1.05, 2.65, mullions=0)
    # corner porch at NW corner: posts + frieze under extension eave
    for (u, v) in [(-1.75, 8.45), (-0.2, 8.45)]:
        p = T(u, v)
        B.column(p[0], p[1], 0.3, 3.0, r=0.11, mat="trim", square=True)
    B.strip(ext_nw[0], ext_nw[1], 2.78, 3.02, "trim", 0.12)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "House at 324 W. Corcoran", GERS, B,
                [0.72, 0.64, 0.52, 1], [0.30, 0.29, 0.28, 1], [0.18, 0.20, 0.22, 1],
                EAVE, TOP,
                "Manual bespoke from nomination Sec.7 + Photos pp.1,3 viewed. Two-story "
                "uncoursed-stone cube, steep pyramidal asphalt roof with exaggerated "
                "finial, centered hipped SE dormer with paired square windows, brick "
                "NE-slope + concrete back-slope chimneys, two-thirds-width SE hip-roof "
                "porch on square posts with spindle frieze/balustrade, cottage window, "
                "SW lattice enclosed stair addition, NW one-story stone rear extension "
                "with corner porch. Eave 6.3m/pyramid 10.4m by photo proportion; "
                "Overture ML 3.38m rejected (flagged). No generator, no photo textures.",
                texture="stone")
