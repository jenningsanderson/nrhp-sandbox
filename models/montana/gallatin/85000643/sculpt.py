#!/usr/bin/env python3
"""MANUAL bespoke: Fisher, Burr, House (85000643), 712 S Willson Ave, Bozeman, 1909.
Read S7 + Photos pp.1,3,5 (captions 2,4,6: looking NE, looking west at rear,
interior dining door).
Evidence: 2-story Mission Revival, brick bearing walls stuccoed/painted;
arcaded porch across front (west) 5 large arched openings + 1 at each end
north/south; 7 steps sidewalk through central arch; copper lanterns on beam
ends either side of entry; curvilinear gable with modified quatrefoil window
above entry; hipped roof red Spanish clay tile (now), roofline curves to
projecting eaves with exposed rafters; entry vestibule projects onto porch,
outsized paneled door single light; porch casements 18 lights, sequence from
south: paired, triple, vestibule (central), single, paired, single; north
square bay (buffet) stained glass above; south leaded glass 1st floor near
front; other windows 1/1 double-hung; main-floor sills in continuous
projecting stucco string course; basement partly above grade, 1/1 in wells;
rear east stubby U: 1-story legs hipped tile, flat roof between, rear door in
north leg; large stucco chimney (p.1). Garage/barn NE of lot is separate
contributing building - NOT modelled, flagged.
FOOTPRINT FLAG: Overture polygon ~19x20m near-square, larger than house
(~16m front x 13.5m deep incl porch/U legs); likely merged with NE garage /
ML over-extent east. Model inset to west front edge, east portion left empty.
Heights: raised basement+main floor, eave 6.1m, ridge 8.8m, curvilinear gable
9.1m by photo proportion; Overture 7.2m eave rejected as too tall for the
low eave over the arcade (flagged).
Local: u north along west front, v east inward. Arcade face v=0, inner wall v=2.4.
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
 {'gersId':'68a3ed7a-1a8a-42e4-b8a5-3a70e87fd58e','version':1,
  'outline':[[-111.0382848,45.6720142],[-111.0385283,45.6720111],[-111.0385234,45.6718264],[-111.0382799,45.6718296],[-111.0382848,45.6720142]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85000643", "68a3ed7a-1a8a-42e4-b8a5-3a70e87fd58e"
EU = (0.02, 1.0); EV = (1.0, -0.02); ORIGIN = (-8.2, 0.0)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE, GABLE = 6.1, 8.8, 9.1
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, 7))
    yaw = math.atan2(-EU[1], EU[0])
    def ubox(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=yaw)
    # main block u[-8,8] v[2.4,11.5]; arcade porch v[0,2.4]
    inner = S(-8, 2.4, 8, 2.4); B.wall(inner[0], inner[1], EAVE, "wall")
    n = S(8, 2.4, 8, 11.5); s = S(-8, 11.5, -8, 2.4); r = S(8, 11.5, -8, 11.5)
    for seg in (n, s, r):
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.35, "trim", 0.07)              # raised basement
        B.strip(seg[0], seg[1], 2.55, 2.78, "trim", 0.12)           # string course sills
    # arcade front: solid stucco wall with 5 arch openings as dark inset arches + piers
    af = S(-8, 0, 8, 0); B.wall(af[0], af[1], 5.55, "wall")
    B.strip(af[0], af[1], 0, 1.35, "trim", 0.07)
    B.strip(af[0], af[1], 5.3, 5.55, "trim", 0.14)
    for i, u in enumerate((-6.4, -3.2, 0, 3.2, 6.4)):
        B.arch(af[0], af[1], (u + 8) / 16, 2.15, 1.35, 4.85, mat="accent")
    # arcade end arches north/south returns
    for sgn in (1, -1):
        seg = S(sgn * 8, 0, sgn * 8, 2.4) if sgn > 0 else S(sgn * 8, 2.4, sgn * 8, 0)
        B.wall(seg[0], seg[1], 5.55, "wall")
        B.arch(seg[0], seg[1], 0.5, 1.55, 1.35, 4.6, mat="accent")
    # porch deck + 7 steps through central arch
    ubox(0, 1.2, 16.2, 2.6, 1.15, 1.38, "trim")
    B.steps(af[0], af[1], 0.5, w=2.2, top=1.35, n=7)
    # copper lanterns on beam ends either side of entry (accent boxes on trim beams)
    for u in (-1.7, 1.7):
        ubox(u, -0.25, 0.16, 0.7, 4.55, 4.72, "trim")
        ubox(u, -0.55, 0.34, 0.34, 4.05, 4.55, "accent")
    # curvilinear Mission gable above entry: stepped profile panels + quatrefoil
    prof = [(-2.3, 5.5), (-2.3, 6.9), (-1.55, 7.15), (-1.35, 8.15), (-0.75, 8.45),
            (-0.55, GABLE), (0.55, GABLE), (0.75, 8.45), (1.35, 8.15), (1.55, 7.15),
            (2.3, 6.9), (2.3, 5.5)]
    B.poly(af[0], af[1], 0.5, 4.6, [(u / 4.6, h) for u, h in prof], "wall", 0.16)
    B.poly(af[0], af[1], 0.5, 4.85, [(u / 4.85, h + 0.12) for u, h in prof], "trim", 0.10)
    for du, dh in [(0, 0.28), (0, -0.28), (-0.28, 0), (0.28, 0)]:
        B.disc(af[0], af[1], 0.5 + du / 16, 0.42, 7.55 + dh, "accent", 0.22, seg=10)
    # main hipped red-tile roof, wide eaves; ridge along u
    B.roof_quad("roof", (T(-8.7, -0.7), 5.75), (T(8.7, -0.7), 5.75), (T(4.6, 6.9), RIDGE), (T(-4.6, 6.9), RIDGE))
    B.roof_quad("roof", (T(8.7, 12.2), EAVE), (T(-8.7, 12.2), EAVE), (T(-4.6, 6.9), RIDGE), (T(4.6, 6.9), RIDGE))
    g.triangle("roof", P(T(8.7, -0.7), 5.75), P(T(8.7, 12.2), EAVE), P(T(4.6, 6.9), RIDGE))
    g.triangle("roof", P(T(-8.7, 12.2), EAVE), P(T(-8.7, -0.7), 5.75), P(T(-4.6, 6.9), RIDGE))
    # exposed rafter tails under front + side eaves
    for i in range(15):
        ubox(-8.2 + i * 1.17, -0.45, 0.14, 0.85, 5.42, 5.6, "trim")
    for sgn in (1, -1):
        for i in range(8):
            ubox(sgn * 8.45, 0.6 + i * 1.4, 0.85, 0.14, 5.75, 5.93, "trim")
    ubox(3.4, 8.6, 1.0, 1.0, RIDGE - 1.4, RIDGE + 0.9, "wall")      # large stucco chimney p.1
    ubox(3.4, 8.6, 1.2, 1.2, RIDGE + 0.72, RIDGE + 0.9, "trim")
    # inner-wall casements sequence S->N: paired, triple, vestibule, single, paired, single
    def cas(u, w=0.85):
        B.rect(inner[0], inner[1], (u + 8) / 16, w, 2.8, 4.95, mullions=2)
    for u in (-6.9, -5.9, -4.5, -3.6, -2.7, 2.4, 4.3, 5.2, 6.9):
        cas(u)
    # vestibule projecting onto porch + outsized paneled door
    ubox(0, 1.95, 2.2, 0.95, 1.35, 4.6, "wall")
    vf = S(-1.1, 1.45, 1.1, 1.45)
    B.door(vf[0], vf[1], 0.5, w=1.25, h0=1.38, h1=4.15, transom=False)
    # upper windows behind/above arcade line on inner wall
    for u in (-6.4, -3.2, 3.2, 6.4):
        B.rect(inner[0], inner[1], (u + 8) / 16, 0.95, 5.15, 5.95, mullions=0)
    # north square bay + stained glass above; south leaded glass near front
    ubox(8.35, 6.5, 0.75, 2.6, 1.35, 4.4, "wall")
    nb = S(8.75, 5.2, 8.75, 7.8)
    B.rect(nb[0], nb[1], 0.5, 1.9, 2.8, 4.15, mullions=2)
    B.rect(n[0], n[1], (6.5 - 2.4) / 9.1, 1.7, 4.75, 5.75, mat="accent", mullions=2)  # stained glass
    for v in (3.6, 9.8):
        B.rect(n[0], n[1], (v - 2.4) / 9.1, 0.95, 2.8, 4.7, mullions=0)
        B.rect(n[0], n[1], (v - 2.4) / 9.1, 0.95, 4.95, 5.9, mullions=0)
    B.rect(s[0], s[1], 1 - (3.8 - 2.4) / 9.1, 1.5, 2.8, 4.7, mat="accent", mullions=2)  # leaded
    for v in (6.8, 9.8):
        B.rect(s[0], s[1], 1 - (v - 2.4) / 9.1, 0.95, 2.8, 4.7, mullions=0)
        B.rect(s[0], s[1], 1 - (v - 2.4) / 9.1, 0.95, 4.95, 5.9, mullions=0)
    # basement windows in wells
    for seg, ts in [(s, (0.25, 0.55, 0.85)), (n, (0.2, 0.5, 0.8))]:
        for t in ts:
            B.rect(seg[0], seg[1], t, 0.8, 0.35, 1.1, mullions=0)
    # rear east U: 1-story legs N/S hipped tile, flat roof centre, door north leg
    for sgn in (1, -1):
        u0, u1 = (4.2, 8) if sgn > 0 else (-8, -4.2)
        for seg in [S(u0, 13.8, u1, 13.8), S(u1, 13.8, u1, 11.5) if sgn > 0 else S(u0, 11.5, u0, 13.8)]:
            B.wall(seg[0], seg[1], 4.1, "wall")
        um = (u0 + u1) / 2
        B.roof_quad("roof", (T(u0 - 0.3, 11.2), 4.1), (T(u0 - 0.3, 14.1), 4.1), (T(um, 14.1), 5.5), (T(um, 11.2), 5.5))
        B.roof_quad("roof", (T(um, 11.2), 5.5), (T(um, 14.1), 5.5), (T(u1 + 0.3, 14.1), 4.1), (T(u1 + 0.3, 11.2), 4.1))
        g.triangle("wall", P(T(u0, 13.8), 4.1), P(T(u1, 13.8), 4.1), P(T(um, 13.8), 5.5))
    a, bb, c, d = T(-4.2, 11.5), T(4.2, 11.5), T(4.2, 13.8), T(-4.2, 13.8)
    g.quad("roof", P(a, 4.35), P(bb, 4.35), P(c, 4.35), P(d, 4.35), u=3, v=1, normal=[0, 1, 0])
    B.wall(S(-4.2, 13.8, 4.2, 13.8)[0], S(-4.2, 13.8, 4.2, 13.8)[1], 4.35, "wall")
    for u in (-2.8, 0, 2.8):  # rear 2nd-floor windows over flat roof (p.3)
        B.rect(r[0], r[1], (8 - u) / 16, 1.15, 4.7, 5.85, mullions=1)
    B.door(S(4.2, 13.8, 8, 13.8)[0], S(4.2, 13.8, 8, 13.8)[1], 0.45, w=1.0, h0=1.0, h1=3.4, transom=False)
    B.rect(S(-8, 13.8, -4.2, 13.8)[0], S(-8, 13.8, -4.2, 13.8)[1], 0.5, 1.0, 2.0, 3.6, mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Fisher, Burr, House", GERS, B,
      [0.90, 0.86, 0.78, 1], [0.58, 0.26, 0.18, 1], [0.14, 0.16, 0.18, 1], EAVE, GABLE,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Stuccoed brick Mission Revival, 5-arch west arcade + end arches, 7 steps, curvilinear gable 9.1m with quatrefoil, red tile hip ridge 8.8m eave 6.1m exposed rafters, lanterns, casement sequence, north bay, rear U legs. NE garage separate, not modelled. Footprint oversized/merged (flagged); Overture eave 7.2m rejected. No generator, no photo textures.",
      texture="stucco")
