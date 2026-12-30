#!/usr/bin/env python3
"""MANUAL bespoke: May, Louis, House (91000754), Stevensville, 1912 Craftsman.
Read Section 7 + Photos pp.1,3 (captions 2,4: p.1 'west elevation',
p.3 'west and south elevations').
Evidence: rectangular 2.5-story Craftsman, front-facing gable with Oriental
pagoda-like curved roof line dominant, wood-shake roof+dormers, upper story
wood-shingle siding, first story weatherboard, daylight basement on ashlar-
faced concrete block, two symmetrical gabled dormers with curved roof lines
on undecorated brackets, bay window in each dormer (10-over-1 centre,
6-over-1 sides, shingle below sill), third gable marking porch entrance,
inset front porch on three battered square columns on solid apron + engaged
corner columns, entrance offset with sidelights, three-part cottage window
(4/10/4-over-1) beside door, side elevations with bays (original + later),
panelled side door, basement windows, gable-peak casements, south elevation
three upper 6-over-1 + horizontal lower window + bay near rear, brackets
supporting roof lines (5-6 per side). Garage at rear not modeled.
Photo p.1 straight-on west front: twin dormer bays flank central pagoda
gable peak, porch roof band across, entrance left under small gable,
weatherboard apron right. P.3 SW oblique: south wall upper windows + bay.
ORIENTATION: footprint 15.2 x 9.9 m, long axis WNW-ESE; photo captions put
front on west short end (9.9 m), depth east 15.2 m. Text compass (front
'north') read rotated. Local u: N->S along front (0..9.93), v: inward E
(0..15.17). Roof interpretation (flagged): front block side-gable ridge
along u offset toward front with twin dormers + central pagoda gablet on
west slope ('ridge closer to front, longer sweep to rear'); rear block
ridge along v to east gable end. Heights: basement 0.9, porch roof 3.7,
eave 5.9 (ML 5.88), dormer peaks 7.15, central peak 8.5.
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
 {'gersId':'3041311f-6e53-4cbd-91df-67b6b5186f8a','version':2,
  'outline':[[-114.0910117,46.5123027],[-114.0912069,46.5123253],[-114.0912285,46.5122367],[-114.0910333,46.5122142],[-114.0910117,46.5123027]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "91000754", "3041311f-6e53-4cbd-91df-67b6b5186f8a"
ORIGIN = (-6.65, 6.14); EU = (-0.1661, -0.9861); EV = (0.9861, -0.1661)
W, D = 9.93, 15.17
EAVE, PEAK = 5.9, 8.5
YAW = math.atan2(-EU[1], EU[0])

def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0],
                     ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # walls: front recessed at porch (v=1.9) first story; upper front at v=0
    faces = {"north": S(0, D, 0, 0), "south": S(W, 0, W, D), "east": S(W, D, 0, D)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.06)        # ashlar basement
        B.strip(seg[0], seg[1], 3.62, 3.78, "trim", 0.05)    # story band
        B.strip(seg[0], seg[1], 3.78, EAVE, "wall", 0.03)    # shingle upper (overlay)
    seg = S(0, 0, W, 0)                                       # upper front wall
    B.wall(seg[0], seg[1], EAVE, "wall", 3.55, 0)
    B.strip(seg[0], seg[1], 3.78, EAVE, "wall", 0.03)
    seg = S(0, 1.9, W, 1.9)                                   # porch back wall
    B.wall(seg[0], seg[1], 3.7, "wall", 0, 0)
    B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.06)
    for u in (0, W):                                          # porch cheeks
        seg = S(u, 0, u, 1.9); B.wall(seg[0], seg[1], 3.7, "wall", 0, 0)
    # porch floor, solid apron, battered columns, engaged corner columns
    a, bb, c, d = T(0, -0.15), T(W, -0.15), T(W, 1.9), T(0, 1.9)
    g.quad("trim", P(a, 0.85), P(bb, 0.85), P(c, 0.85), P(d, 0.85), u=3, v=1, normal=[0, 1, 0])
    seg = S(4.6, 0.15, W - 0.2, 0.15); B.wall(seg[0], seg[1], 1.75, "wall", 0.2, 0)  # apron right
    seg = S(0.2, 0.15, 1.15, 0.15); B.wall(seg[0], seg[1], 1.75, "wall", 0.2, 0)
    def battered(u, v, h0, h1, w0, w1):
        for i in range(3):
            f0, f1 = i / 3, (i + 1) / 3
            p = T(u, v); wdt = w0 + (w1 - w0) * (f0 + f1) / 2
            g.box("trim", [p[0], h0 + (h1 - h0) * (f0 + f1) / 2, -p[1]],
                  [wdt, (h1 - h0) / 3 + 0.02, wdt], yaw=YAW)
        p = T(u, v); g.box("trim", [p[0], h1 + 0.07, -p[1]], [w1 + 0.34, 0.15, w1 + 0.34], yaw=YAW)
    for u in (1.35, 4.95, 8.55):
        battered(u, 0.35, 0.85, 3.35, 0.62, 0.40)
    for u in (0.25, W - 0.25):
        battered(u, 0.25, 0.85, 3.35, 0.5, 0.36)
    # porch roof band: shallow hip/shed across front, pagoda flare at ends
    B.roof_quad("roof", (T(-0.45, -0.75), 3.62), (T(W + 0.45, -0.75), 3.62),
                (T(W + 0.45, 2.1), 4.28), (T(-0.45, 2.1), 4.28))
    seg = S(-0.45, -0.75, W + 0.45, -0.75); B.strip(seg[0], seg[1], 3.38, 3.66, "roof", 0.02)
    for u in (-0.45, W + 0.45):                               # flared ends
        g.triangle("roof", P(T(u, -0.75), 3.62), P(T(u, 2.1), 4.28), P(T(u, -0.75), 4.05))
    # small entrance gable in porch roof (left/north)
    seg = S(1.15, -0.55, 3.55, -0.55)
    g.triangle("wall", P(T(1.15, -0.55), 3.95), P(T(3.55, -0.55), 3.95), P(T(2.35, -0.55), 4.85))
    B.roof_quad("roof", (T(1.0, -0.7), 3.95), (T(2.35, -0.7), 4.9),
                (T(2.35, 1.6), 4.55), (T(1.0, 1.6), 4.1))
    B.roof_quad("roof", (T(2.35, -0.7), 4.9), (T(3.7, -0.7), 3.95),
                (T(3.7, 1.6), 4.1), (T(2.35, 1.6), 4.55))
    # porch-back: entrance + sidelights left, 3-part cottage window right
    pb = S(0, 1.9, W, 1.9)
    B.door(pb[0], pb[1], 2.35 / W, w=1.05, h0=0.85, h1=3.0, transom=False)
    for u in (1.55, 3.15):
        B.rect(pb[0], pb[1], u / W, 0.38, 1.15, 2.95, mullions=0)
    B.rect(pb[0], pb[1], 6.9 / W, 2.5, 1.55, 3.05, mullions=2)
    B.rect(pb[0], pb[1], 8.9 / W, 0.8, 1.55, 3.0, mullions=0)
    seg = S(0, 0, W, 0); B.steps(seg[0], seg[1], 2.35 / W, w=1.8, top=0.85, n=4)
    # --- main roofs
    # front block: ridge along u at v=3.4, west slope to porch roof, east sweep
    B.roof_quad("roof", (T(-0.5, -0.55), 5.55), (T(W + 0.5, -0.55), 5.55),
                (T(W + 0.5, 3.4), 8.05), (T(-0.5, 3.4), 8.05))
    B.roof_quad("roof", (T(W + 0.5, 8.6), 5.75), (T(-0.5, 8.6), 5.75),
                (T(-0.5, 3.4), 8.05), (T(W + 0.5, 3.4), 8.05))
    for u in (0, W):                                          # front-block gable ends N/S
        g.triangle("wall", P(T(u, -0.0), EAVE), P(T(u, 8.6), EAVE), P(T(u, 3.4), 8.05))
    # rear block: ridge along v at u=W/2, east gable
    B.roof_quad("roof", (T(W + 0.5, 6.0), EAVE), (T(W + 0.5, D + 0.5), EAVE),
                (T(W / 2, D + 0.5), 7.95), (T(W / 2, 6.0), 7.95))
    B.roof_quad("roof", (T(-0.5, D + 0.5), EAVE), (T(-0.5, 6.0), EAVE),
                (T(W / 2, 6.0), 7.95), (T(W / 2, D + 0.5), 7.95))
    g.triangle("wall", P(T(0, D), EAVE), P(T(W, D), EAVE), P(T(W / 2, D), 7.95))
    # brackets under eaves N/S
    for u in (-0.35, W + 0.35):
        for v in (1.5, 4.0, 6.5, 9.0, 11.5, 14.0):
            p = T(u, v); g.box("trim", [p[0], EAVE - 0.42, -p[1]], [0.11, 0.55, 0.11], yaw=YAW)
    # --- twin dormer bays on west slope + central pagoda gablet
    def dormer_bay(uc):
        width = 3.05; u0, u1 = uc - width / 2, uc + width / 2
        # bay projection: front face v=-0.42, angled sides to wall v=0.35
        seg = S(u0 + 0.45, -0.42, u1 - 0.45, -0.42)
        B.wall(seg[0], seg[1], 6.35, "wall", 3.55, 0)
        B.rect(seg[0], seg[1], 0.5, 1.15, 4.6, 6.0, mullions=1)     # 10-over-1 centre
        B.strip(seg[0], seg[1], 3.7, 4.45, "wall", 0.05)              # shingle below sill
        for (ua, va, ub, vb) in [(u0, 0.35, u0 + 0.45, -0.42), (u1 - 0.45, -0.42, u1, 0.35)]:
            seg2 = S(ua, va, ub, vb); B.wall(seg2[0], seg2[1], 6.35, "wall", 3.55, 0)
            B.rect(seg2[0], seg2[1], 0.5, 0.55, 4.6, 6.0, mullions=0)  # 6-over-1 side
        # dormer gable face + curved (2-stage pagoda) roof
        segf = S(u0, -0.1, u1, -0.1)
        g.triangle("wall", P(T(u0, -0.1), 6.35), P(T(u1, -0.1), 6.35), P(T(uc, -0.1), 7.3))
        for (ua, ub) in [(u0 - 0.35, uc), (uc, u1 + 0.35)]:
            # lower flared stage then upper stage, running back to v=3.2
            B.roof_quad("roof", (T(ua, -0.55), 6.28), (T(ub, -0.55), 7.38 if ub == uc else 6.28),
                        (T(ub, 1.2), 7.55 if ub == uc else 6.5), (T(ua, 1.2), 6.5 if ub == uc else 7.55))
            B.roof_quad("roof", (T(ua, 1.2), 6.5 if ub == uc else 7.55),
                        (T(ub, 1.2), 7.55 if ub == uc else 6.5),
                        (T(ub, 3.3), 7.8 if ub == uc else 6.95), (T(ua, 3.3), 6.95 if ub == uc else 7.8))
        for u in (u0 + 0.15, u1 - 0.15):                              # dormer brackets
            p = T(u, -0.3); g.box("trim", [p[0], 6.0, -p[1]], [0.12, 0.6, 0.12], yaw=YAW)
    dormer_bay(2.45); dormer_bay(7.48)
    # central pagoda gablet between/above dormers
    uc, width = W / 2, 2.7; u0, u1 = uc - width / 2, uc + width / 2
    seg = S(u0, 0.55, u1, 0.55); B.wall(seg[0], seg[1], 7.15, "wall", 5.2, 0)
    g.triangle("wall", P(T(u0, 0.55), 7.15), P(T(u1, 0.55), 7.15), P(T(uc, 0.55), PEAK))
    B.rect(seg[0], seg[1], 0.5, 0.7, 6.15, 7.05, mullions=0)
    for (ua, ub) in [(u0 - 0.4, uc), (uc, u1 + 0.4)]:
        B.roof_quad("roof", (T(ua, 0.15), 7.05), (T(ub, 0.15), PEAK + 0.08 if ub == uc else 7.05),
                    (T(ub, 3.4), PEAK + 0.1 if ub == uc else 7.35), (T(ua, 3.4), 7.35 if ub == uc else PEAK + 0.1))
    # chimney behind ridge (photo small stack left)
    p = T(1.6, 5.2); g.box("roof", [p[0], 7.6, -p[1]], [0.7, 2.2, 0.7], yaw=YAW)
    # --- north side (u=0): upper windows, bays, panelled door, basement window
    n = faces["north"]  # v D..0
    def atn(v): return (D - v) / D
    for v in (3.2, 6.4):
        B.rect(n[0], n[1], atn(v), 0.85, 4.35, 5.6, mullions=1)
    B.rect(n[0], n[1], atn(4.8), 0.8, 2.35, 3.25, mullions=1)         # 3-over-3
    B.door(n[0], n[1], atn(9.6), w=0.95, h0=0.85, h1=2.95, transom=False)
    B.rect(n[0], n[1], atn(11.3), 1.15, 0.25, 0.75, mullions=3)       # basement 8-light
    B.rect(n[0], n[1], atn(13.6), 0.8, 4.35, 5.6, mullions=1)
    B.rect(n[0], n[1], atn(13.6), 0.85, 1.5, 2.9, mullions=1)
    def side_bay(u_face, vc, sign):
        # projecting bay on N (sign -1) or S (+1) wall
        seg = S(u_face + sign * 0.75, vc - 1.05, u_face + sign * 0.75, vc + 1.05)
        B.wall(seg[0], seg[1], 3.35, "wall", 0.35, 0)
        B.rect(seg[0], seg[1], 0.5, 1.25, 1.75, 3.2, mullions=1)
        B.strip(seg[0], seg[1], 0.4, 1.65, "wall", 0.04)
        for v in (vc - 1.05, vc + 1.05):
            seg2 = S(u_face, v, u_face + sign * 0.75, v)
            B.wall(seg2[0], seg2[1], 3.35, "wall", 0.35, 0)
            B.rect(seg2[0], seg2[1], 0.5, 0.5, 1.75, 3.2, mullions=0)
        B.roof_quad("roof", (T(u_face - sign * 0.1, vc - 1.3), 3.75),
                    (T(u_face - sign * 0.1, vc + 1.3), 3.75),
                    (T(u_face + sign * 1.05, vc + 1.3), 3.3), (T(u_face + sign * 1.05, vc - 1.3), 3.3))
    side_bay(0, 7.6, -1)      # original north bay
    side_bay(0, 12.6, -1)     # later north bay (approx)
    # --- south side (u=W): 3 upper, horizontal lower, bay near rear
    s = faces["south"]  # v 0..D
    for v in (3.4, 7.2, 11.0):
        B.rect(s[0], s[1], v / D, 0.85, 4.35, 5.6, mullions=1)
    B.rect(s[0], s[1], 7.2 / D, 1.7, 2.15, 2.95, mullions=2)          # horizontal 5-over-5
    B.rect(s[0], s[1], 3.4 / D, 0.85, 1.5, 2.9, mullions=1)
    side_bay(W, 12.9, +1)
    # --- east rear (v=D): door centred, windows, gable-peak casement
    e = faces["east"]  # u W..0
    def ate(u): return (W - u) / W
    B.door(e[0], e[1], ate(W / 2), w=1.0, h0=0.5, h1=2.7, transom=False)
    for u in (2.2, 7.7):
        B.rect(e[0], e[1], ate(u), 0.85, 4.35, 5.6, mullions=1)
        B.rect(e[0], e[1], ate(u), 0.85, 1.5, 2.9, mullions=1)
    B.rect(e[0], e[1], ate(W / 2), 0.65, 6.55, 7.3, mullions=0)       # peak casement
    B.rect(e[0], e[1], ate(3.6), 1.1, 0.25, 0.7, mullions=2)          # basement 6-light
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "May, Louis, House", GERS, B,
                [0.85, 0.81, 0.71, 1], [0.46, 0.41, 0.35, 1], [0.18, 0.22, 0.26, 1],
                EAVE, PEAK,
                "Manual bespoke from S7+Photos pp.1,3 viewed (west front, west+south). "
                "2.5-story Craftsman, twin curved dormer bays, central pagoda gablet, inset "
                "porch on battered square columns, weatherboard first/shingle upper, ashlar "
                "basement, side bays. Footprint 15.2x9.9m front west short end; text compass "
                "rotated; roof massing interpretation flagged in REVIEW. Eave 5.9 peak 8.5. "
                "No generator, no photo textures.",
                texture="clapboard")
