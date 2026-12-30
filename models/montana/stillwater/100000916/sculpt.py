#!/usr/bin/env python3
"""MANUAL bespoke: Pelton, Charles and Gladys, House (100000916), 1927-28.
Read S7 + nomination photos pp.30-37 (embedded in Text PDF; separate Photos
PDF absent - fetch returned a 1965B PNG placeholder, removed). Evidence:
two-story cobblestone American Foursquare, square plan, "low pyramidal
hipped roof with extended eaves", "full width front porch" (west facade),
hipped dormers E+W slopes w/ paired windows + lapped siding, interior brick
chimney S slope, two wide concrete belt courses (22in + ~10ft above) + small
course below eaves, symmetrical facade: central door flanked by paired
3-over-1 windows, 2nd story small centre window flanked by paired windows,
porch closed stone railing ~23in, white flared posts 2 each side of centred
broad concrete steps, hipped porch roof. North: massive cobblestone wall
chimney slightly W of centre, tapered concrete cap. South: ribbon of 3 +
slider ground, paired + 2 singles upper. East: enclosed hipped porch centre
(stone half-walls, ribbon of 4-light units), upper door to wood deck + exterior
stairs (S end). Photos confirm all; grey composite shingles, white trim.
Footprint: ML diamond square 11.3m side rotated ~38deg; text cardinals map
to its faces (facade=SW face, north=NW, south=SE, east=NE). Local u=SE along
facade, v=NE into house; u -5.65..5.65, v 0 porch front..11.3 rear. Split
porch/main/rear-porch within ML square is interpretation (flagged). ML height
4.89m rejected as eave (2 stories + belt courses + photos: eave ~6.7m).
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
 {'gersId':'556aac8b-87c8-458e-b703-bf75a65aac5e','version':4,
  'outline':[[-109.5243627,45.4078784],[-109.5244526,45.4079587],[-109.524566,45.4078961],[-109.5244761,45.4078158],[-109.5243627,45.4078784]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100000916", "556aac8b-87c8-458e-b703-bf75a65aac5e"
EU = (0.618, -0.786); EV = (0.786, 0.618)      # u SE along facade, v NE depth
ORG = (-4.4, -3.45)                            # facade midpoint
def T(u, v): return [ORG[0]+u*EU[0]+v*EV[0], ORG[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.7, 8.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(u0, u1, v0, v1, h1, h0=0.0, mat="wall"):
        B.c = T((u0+u1)/2, (v0+v1)/2)
        for seg in [S(u0, v1, u1, v1), S(u1, v1, u1, v0), S(u1, v0, u0, v0), S(u0, v0, u0, v1)]:
            B.wall(seg[0], seg[1], h1, mat, h0, 0)
    def hip_roof(u0, u1, v0, v1, eave, top, ridge_half=0.7, ov=0.55):
        u0 -= ov; u1 += ov; v0 -= ov; v1 += ov; vm = (v0+v1)/2
        B.roof_quad("roof", (T(u0, v0), eave), (T(u1, v0), eave),
                    (T(ridge_half, vm), top), (T(-ridge_half, vm), top))
        B.roof_quad("roof", (T(u1, v1), eave), (T(u0, v1), eave),
                    (T(-ridge_half, vm), top), (T(ridge_half, vm), top))
        g.triangle("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(ridge_half, vm), top))
        g.triangle("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(-ridge_half, vm), top))
    # main block v2.3..10.2, belt courses wrapping
    block(-5.4, 5.4, 2.3, 10.2, EAVE)
    B.c = T(0, 6.25)
    faces = {"west": S(-5.4, 2.3, 5.4, 2.3), "south": S(5.4, 2.3, 5.4, 10.2),
             "east": S(5.4, 10.2, -5.4, 10.2), "north": S(-5.4, 10.2, -5.4, 2.3)}
    for seg in faces.values():
        for h0, h1 in [(0.55, 0.78), (3.6, 3.83), (6.32, 6.48)]:
            B.strip(seg[0], seg[1], h0, h1, "trim", 0.10)
    hip_roof(-5.4, 5.4, 2.3, 10.2, EAVE, RIDGE)
    # dormers on west (facade) and east roof slopes, paired windows
    for v_face, v_back in [(2.4, 5.0), (10.1, 7.5)]:
        block(-1.35, 1.35, min(v_face, v_back), max(v_face, v_back), 8.3, 6.7, mat="trim")
        hip_roof(-1.35, 1.35, min(v_face, v_back), max(v_face, v_back), 8.3, 8.85,
                 ridge_half=0.45, ov=0.3)
        seg = S(-1.35, v_face, 1.35, v_face) if v_face < v_back else S(1.35, v_face, -1.35, v_face)
        B.c = T(0, (v_face+v_back)/2)
        for t in (0.32, 0.68):
            B.rect(seg[0], seg[1], t, 0.62, 7.25, 8.1)
    # brick chimney, south roof slope
    c = T(3.4, 6.2); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 8.35, -c[1]], [0.6, 1.5, 0.6], yaw=yaw)
    # front porch: stone railing, white posts, hipped roof, broad steps
    B.c = T(0, 6.25)
    block(-5.5, 5.5, 0.15, 2.3, 0.78)                       # porch base/floor mass
    pf = S(-5.5, 0.15, 5.5, 0.15)
    for seg in [pf, S(5.5, 0.15, 5.5, 2.3), S(-5.5, 2.3, -5.5, 0.15)]:
        B.wall(seg[0], seg[1], 1.36, "wall", 0.78, 0)       # closed stone railing
        B.strip(seg[0], seg[1], 1.36, 1.46, "trim", 0.06)   # concrete cap
    for u in (-5.15, -1.55, 1.55, 5.15):                    # flared white posts
        p = T(u, 0.45)
        B.column(p[0], p[1], 1.46, 3.35, r=0.17, square=True)
        g.box("trim", [p[0], 1.62, -p[1]], [0.52, 0.34, 0.52], yaw=yaw)  # flared base
    hip_roof(-5.5, 5.5, 0.15, 2.6, 3.55, 4.35, ridge_half=2.6, ov=0.4)
    B.steps(pf[0], pf[1], 0.5, w=2.6, top=0.78, n=3)
    # facade fenestration (symmetrical)
    B.c = T(0, 6.25)
    w = faces["west"]
    def atu(u, u0=-5.4, u1=5.4): return (u-u0)/(u1-u0)
    B.door(w[0], w[1], 0.5, w=1.05, h0=0.78, h1=3.05, transom=False)
    for u in (-3.7, -2.55, 2.55, 3.7):
        B.rect(w[0], w[1], atu(u), 0.85, 1.55, 3.35, mullions=0)
        B.rect(w[0], w[1], atu(u), 0.85, 4.35, 5.95, mullions=0)
    B.rect(w[0], w[1], 0.5, 0.7, 4.85, 5.95, mullions=0)    # small centre window
    # north wall + massive cobblestone chimney (slightly west of centre)
    B.c = T(0, 6.25)
    n = faces["north"]  # from v10.2 to v2.3; t: v = 10.2-7.9t
    def atv(v): return (10.2-v)/7.9
    block(-6.25, -5.35, 3.7, 5.3, 7.6)                      # chimney breast
    block(-6.05, -5.4, 3.95, 5.05, 9.9)                     # tapered stack
    c = T(-5.8, 4.5)
    g.box("trim", [c[0], 10.12, -c[1]], [1.15, 0.45, 1.85], yaw=yaw)  # tapered cap approx
    B.c = T(0, 6.25)
    for v, h0, h1 in [(3.0, 1.9, 3.3), (6.1, 1.9, 3.3), (9.3, 1.55, 3.35),
                      (3.0, 4.6, 5.95), (7.3, 4.6, 5.95), (9.0, 4.85, 5.95)]:
        B.rect(n[0], n[1], atv(v), 0.75, h0, h1, mullions=0)
    # south wall: ribbon of 3 + slider; paired + singles upper; basement windows
    B.c = T(0, 6.25)
    s = faces["south"]  # v 2.3->10.2
    def atvs(v): return (v-2.3)/7.9
    for v in (3.9, 4.85, 5.8):
        B.rect(s[0], s[1], atvs(v), 0.8, 1.55, 3.35, mullions=0)
    B.rect(s[0], s[1], atvs(8.6), 0.95, 2.1, 3.3, mullions=0)
    for v in (8.7, 9.55, 3.6, 5.6):
        B.rect(s[0], s[1], atvs(v), 0.8, 4.35, 5.95, mullions=0)
    for v in (3.8, 6.2, 8.8):
        B.rect(s[0], s[1], atvs(v), 0.8, 0.12, 0.5, mullions=0)
    # east (rear): enclosed porch centre, sliders, upper windows + deck door
    B.c = T(0, 6.25)
    e = faces["east"]  # u 5.4 -> -5.4
    def ate(u): return (5.4-u)/10.8
    block(-2.1, 2.1, 10.2, 11.35, 1.35)                     # stone half-walls
    B.c = T(0, 10.7)
    ep = S(2.1, 11.35, -2.1, 11.35)
    B.wall(ep[0], ep[1], 2.95, "trim", 1.35, 0)
    for t in (0.22, 0.5, 0.78):
        B.rect(ep[0], ep[1], t, 1.05, 1.55, 2.8, mullions=1)
    for seg in [S(2.1, 10.2, 2.1, 11.35), S(-2.1, 11.35, -2.1, 10.2)]:
        B.wall(seg[0], seg[1], 2.95, "trim", 1.35, 0)
        B.rect(seg[0], seg[1], 0.5, 0.8, 1.55, 2.8, mullions=0)
    hip_roof(-2.1, 2.1, 10.2, 11.35, 3.1, 3.85, ridge_half=0.9, ov=0.3)
    B.c = T(0, 6.25)
    B.rect(e[0], e[1], ate(-3.6), 0.9, 2.1, 3.3, mullions=0)   # N slider
    B.rect(e[0], e[1], ate(3.7), 1.0, 1.55, 3.3, mullions=0)   # S slider
    for u in (-3.8, -1.6):
        B.rect(e[0], e[1], ate(u), 0.85, 4.35, 5.95, mullions=0)
    B.door(e[0], e[1], ate(3.9), w=0.95, h0=3.95, h1=6.05, transom=False)
    # wood deck + exterior stair at SE upper door (photo p.36)
    dc = T(3.9, 10.95)
    g.box("accent", [dc[0], 3.85, -dc[1]], [2.6, 0.18, 1.5], yaw=yaw)
    for i in range(8):  # stair descending southward along rear face
        p = T(5.15, 11.15)
        q = [p[0]+EU[0]*i*0.0, p[1]]
        pp = T(4.9+i*0.28, 11.3)
        g.box("accent", [pp[0], 3.6-i*0.46, -pp[1]], [0.34, 0.14, 1.05], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Pelton, Charles and Gladys, House", GERS, B,
        [0.74, 0.66, 0.55, 1], [0.42, 0.43, 0.44, 1], [0.25, 0.18, 0.14, 1],
        EAVE, 10.35,
        "Manual bespoke from S7 + nomination photos pp.30-37 viewed. Cobblestone Foursquare, "
        "pyramidal hip roof grey shingles, E/W hipped dormers, concrete belt courses, full-width "
        "west porch w/ stone railing + white flared posts, massive north cobblestone chimney "
        "(total 10.35m incl chimney cap; ridge 8.9m, eave 6.7m; ML height 4.89m rejected), "
        "enclosed east porch, upper deck/stair. ML diamond footprint split porch/main/rear "
        "interpreted. No generator, no photo textures.", texture="stone")
