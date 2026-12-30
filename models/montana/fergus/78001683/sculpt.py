#!/usr/bin/env python3
"""MANUAL bespoke: St. James Episcopal Church and Parish House, Lewistown (78001683).
Read S7 + Photos pp.1,3 (captions 2,4, both view looking northwest).
Evidence: corner of W Montana St + 5th Ave N; 1899 one-story light-gray
sandstone church on corner, 1915 stone parish house immediately west; both
ivy-covered. Church Latin cross, square apsidal end, projecting vestibule
centrally on front/south end of nave with lower gable, transept gables lower
than nave, east transept low square bell tower with pyramidal roof + single
brick chimney just west of it, wood-shake roofs, east transept wider/
shallower/taller than west, west transept no exterior openings, single
squared door south wall east transept, main entry arched opening south wall
vestibule, vertical-board doors rustic red with black strap hinges, Gothic
pointed stained glass (nave 2 east + 3 west, east transept east+north,
sanctuary triplets, oval windows high in both gable ends, 2 small
rectangular beside vestibule, 17 total, frames rustic red).
Parish house: rectangular 1-story, raised main floor over basement windows,
steep wood-shingle gable, open joist/beam/bracket portico on stone columns
shielding entry at east/southeast corner, tall narrow Gothic windows
(basement rectangular), south wall 3 Gothic windows central taller, small
circular window high in gable.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is ONE rotated building
~9.9x17.1m (local u NE / v NW: u -4.5..5.4, v -9.0..8.1) - the church
envelope (asymmetric east-transept step on NE side). Parish house is NOT in
the polygon. Model: church on footprint; parish house offset SW along
street (u -16.5..-7.5) at same frontage, per S7 'immediately west' + photo
p.1 (parish roof left/behind church). Parish position is evidence-based,
outside GERS polygon - flagged, not fabricated to fit.
Heights: Overture eave 4.55/total 9.53 rooted; nave ridge 8.6, bell tower
cross 11.0, parish ridge 9.2 by photo proportion.
Local frame: u = NE (along street), v = NW (nave axis, front at v<0 SE).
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
 {'gersId':'530837f4-9909-475c-9491-9f3498ab1a6f','version':2,
  'outline':[[-109.43172,47.066372],[-109.43167,47.066335],[-109.431668,47.066336],[-109.431569,47.066262],[-109.431497,47.066307],[-109.431569,47.066361],[-109.431552,47.066371],[-109.431628,47.066429],[-109.43172,47.066372]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "78001683", "530837f4-9909-475c-9491-9f3498ab1a6f"
EU = (math.cos(math.radians(45)), math.sin(math.radians(45)))   # NE
EV = (-math.sin(math.radians(45)), math.cos(math.radians(45)))  # NW
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def center(u0, u1, v0, v1): B.c = tuple(T((u0+u1)/2, (v0+v1)/2))
    def block(u0, u1, v0, v1, eave, ridge=None, axis="v", mat="wall"):
        center(u0, u1, v0, v1)
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], eave, mat, 0, 0)
            B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.05)
        if ridge is None:
            a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
            g.quad("roof", P(a, eave-0.05), P(bb, eave-0.05), P(c, eave-0.05), P(d, eave-0.05), u=3, v=3, normal=[0, 1, 0]); return
        ov = 0.3
        if axis == "v":  # ridge along v, gables SE/NW
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u1+ov, v0-ov), eave), (T(u1+ov, v1+ov), eave), (T(um, v1+ov), ridge), (T(um, v0-ov), ridge))
            B.roof_quad("roof", (T(u0-ov, v1+ov), eave), (T(u0-ov, v0-ov), eave), (T(um, v0-ov), ridge), (T(um, v1+ov), ridge))
            for v in (v0, v1):
                g.triangle(mat, P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge))
        else:
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave), (T(u1+ov, vm), ridge), (T(u0-ov, vm), ridge))
            B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave), (T(u0-ov, vm), ridge), (T(u1+ov, vm), ridge))
            for u in (u0, u1):
                g.triangle(mat, P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))
    def pyramid(u0, u1, v0, v1, h0, h1):
        apex = T((u0+u1)/2, (v0+v1)/2); corners = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
        for i in range(4):
            g.triangle("roof", P(corners[i], h0), P(corners[(i+1) % 4], h0), P(apex, h1))
    def cross(u, v, h, s=1.0):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("accent", [c[0], h+0.4*s, -c[1]], [0.08*s, 0.85*s, 0.08*s], yaw=yaw)
        g.box("accent", [c[0], h+0.55*s, -c[1]], [0.5*s, 0.08*s, 0.08*s], yaw=yaw)
    def chimney(u, v, h0, h1):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("wall", [c[0], (h0+h1)/2, -c[1]], [0.75, h1-h0, 0.75], yaw=yaw)
        g.box("trim", [c[0], h1-0.08, -c[1]], [0.95, 0.16, 0.95], yaw=yaw)

    # ---- CHURCH on footprint: nave u -3.6..3.0, v -7.5..5.0; apse to v 8.0
    block(-3.6, 3.0, -7.5, 5.0, 4.3, 8.6, "v")                    # nave
    block(-3.6, 3.0, 5.0, 8.0, 4.1, 7.6, "v")                     # square apse, lower
    block(-5.6, -3.6, 0.5, 4.6, 3.9, 6.4, "u")                    # west transept (no openings)
    block(3.0, 5.4, 0.2, 4.9, 4.4, 7.2, "u")                      # east transept wider/taller
    block(-1.7, 1.1, -9.0, -7.5, 3.4, 5.6, "v")                   # projecting vestibule front
    cross(-0.3, -7.5, 8.6); cross(-0.3, 8.0, 7.6, 0.85)
    # low bell tower on east transept (photo p.1: shingled, louvered, pyramidal)
    block(3.6, 5.3, 2.6, 4.6, 8.0, None)
    center(3.6, 5.3, 2.6, 4.6)
    for seg in [S(3.6, 2.6, 3.6, 4.6), S(3.6, 4.6, 5.3, 4.6), S(5.3, 4.6, 5.3, 2.6), S(5.3, 2.6, 3.6, 2.6)]:
        B.strip(seg[0], seg[1], 7.65, 8.0, "trim", 0.14)
        B.arch(seg[0], seg[1], 0.5, 0.7, 6.6, 7.6, mat="accent")  # louver opening
    pyramid(3.35, 5.55, 2.35, 4.85, 8.0, 10.3)
    cross(4.45, 3.6, 10.3, 0.8)
    chimney(2.6, 3.4, 6.5, 8.5)  # brick chimney just west of bell tower
    # main entry arched, rustic-red double doors (accent) + oval gable window
    center(-1.7, 1.1, -9.0, -7.5)
    seg = S(-1.7, -9.0, 1.1, -9.0)
    B.arch(seg[0], seg[1], 0.5, 1.7, 0.25, 3.1, mat="accent")
    B.rect(seg[0], seg[1], 0.5, 0.08, 0.25, 2.8, mat="trim", trim=False, mullions=0)
    B.steps(seg[0], seg[1], 0.5, w=2.2, top=0.25, n=2)
    center(-3.6, 3.0, -7.5, 5.0)
    seg = S(-3.6, -7.5, 3.0, -7.5)
    B.disc(seg[0], seg[1], 0.5, 1.05, 6.3, mat="accent", ring=True)  # oval-ish gable window (photo)
    for t in (0.14, 0.86):  # small rectangular windows beside vestibule
        B.rect(seg[0], seg[1], t, 0.55, 1.7, 3.0, mullions=0)
    seg = S(3.0, 8.0, -3.6, 8.0)
    B.disc(seg[0], seg[1], 0.5, 0.95, 5.7, mat="accent", ring=True)  # north oval
    # nave Gothic windows: 2 east (NE), 3 west (SW)
    seg = S(3.0, -7.5, 3.0, 0.2)
    for t in (0.3, 0.72): B.gothic(seg[0], seg[1], t, 0.95, 1.4, 3.9)
    seg = S(-3.6, 0.5, -3.6, -7.5)
    for t in (0.22, 0.52, 0.82): B.gothic(seg[0], seg[1], t, 0.95, 1.4, 3.9)
    # east transept: Gothic east + north, squared door south
    center(3.0, 5.4, 0.2, 4.9)
    seg = S(5.4, 0.2, 5.4, 4.9); B.gothic(seg[0], seg[1], 0.35, 0.95, 1.4, 3.9)
    seg = S(5.4, 4.9, 3.0, 4.9); B.gothic(seg[0], seg[1], 0.5, 0.95, 1.4, 3.9)
    seg = S(3.0, 0.2, 5.4, 0.2)
    B.rect(seg[0], seg[1], 0.62, 1.0, 0.25, 2.5, mat="accent", trim=True, mullions=0)
    B.steps(seg[0], seg[1], 0.62, w=1.6, top=0.25, n=2)
    # sanctuary triplets on apse sides
    center(-3.6, 3.0, 5.0, 8.0)
    for seg in [S(3.0, 5.0, 3.0, 8.0), S(-3.6, 8.0, -3.6, 5.0)]:
        for t in (0.28, 0.5, 0.72):
            B.rect(seg[0], seg[1], t, 0.5, 1.8, 3.6, mullions=0)
    # ---- PARISH HOUSE offset SW along street (outside footprint, flagged)
    PU0, PU1, PV0, PV1 = -16.8, -8.2, -7.2, 8.8
    block(PU0, PU1, PV0, PV1, 4.9, 9.2, "v")
    chimney(-12.5, 6.2, 8.0, 10.4)
    center(PU0, PU1, PV0, PV1)
    seg = S(PU0, PV0, PU1, PV0)  # south/front gable: 3 Gothic, central taller, circle above
    B.gothic(seg[0], seg[1], 0.5, 1.05, 1.5, 4.5)
    for t in (0.22, 0.78): B.gothic(seg[0], seg[1], t, 0.95, 1.5, 4.0)
    B.disc(seg[0], seg[1], 0.5, 0.65, 6.6, mat="accent", ring=True)
    for t in (0.3, 0.7): B.rect(seg[0], seg[1], t, 0.7, 0.35, 1.1, mullions=0)  # basement
    seg = S(PU1, PV1, PU0, PV1)  # rear gable inferred
    for t in (0.35, 0.65): B.gothic(seg[0], seg[1], t, 0.9, 1.6, 3.9)
    B.disc(seg[0], seg[1], 0.5, 0.6, 6.4, mat="accent", ring=True)
    seg = S(PU0, PV1, PU0, PV0)  # SW long wall
    for t in (0.18, 0.4, 0.62, 0.84):
        B.gothic(seg[0], seg[1], t, 0.9, 1.6, 4.0)
        B.rect(seg[0], seg[1], t, 0.65, 0.35, 1.1, mullions=0)
    seg = S(PU1, PV0, PU1, PV1)  # NE long wall (photo p.3, ivy): windows + portico at SE
    for t in (0.42, 0.62, 0.82):
        B.gothic(seg[0], seg[1], t, 0.9, 1.6, 4.0)
        B.rect(seg[0], seg[1], t, 0.65, 0.35, 1.1, mullions=0)
    # portico: stone columns, open bracket gable roof, entry door, steps (SE corner, NE face)
    B.door(seg[0], seg[1], 0.13, w=1.15, h0=0.55, h1=2.9, transom=False)
    for (cu, cv) in [(-6.9, -6.2), (-6.9, -3.2)]:
        c = T(cu, cv); B.column(c[0], c[1], 0.55, 3.9, r=0.34, mat="wall", square=True)
    # portico gable roof ridge along u, over u -8.4..-6.4, v -8.1..-4.1
    vm = -4.7
    B.roof_quad("roof", (T(-8.4, -6.85), 3.95), (T(-6.3, -6.85), 3.95), (T(-6.3, vm), 5.35), (T(-8.4, vm), 5.35))
    B.roof_quad("roof", (T(-6.3, -2.55), 3.95), (T(-8.4, -2.55), 3.95), (T(-8.4, vm), 5.35), (T(-6.3, vm), 5.35))
    g.triangle("trim", P(T(-6.3, -6.85), 3.95), P(T(-6.3, -2.55), 3.95), P(T(-6.3, vm), 5.35))
    # bracket diagonals under portico gable (photo p.3)
    for vv in (-6.0, -3.4):
        a, bb = T(-6.45, vv), T(-7.6, vm)
        g.quad("accent", P(a, 3.0), P(bb, 4.35), P(bb, 4.55), P(a, 3.2), u=1, v=1)
    segp = S(PU1, -7.2, PU1, -2.2)
    B.steps(segp[0], segp[1], 0.5, w=2.4, top=0.55, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. James Episcopal Church and Parish House", GERS, B,
        [0.74, 0.72, 0.68, 1], [0.45, 0.40, 0.34, 1], [0.38, 0.20, 0.17, 1], 4.5, 11.0,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Light-gray sandstone church Latin cross, vestibule, east transept low pyramidal bell tower+chimney, Gothic stained glass, rustic-red doors; parish house steep gable, stone-column bracket portico, Gothic windows. FOOTPRINT MISMATCH: GERS polygon is church only; parish house modeled SW along street outside polygon per S7/photo. Eave 4.5m Overture-rooted, tower cross 11.0m photo proportion. No generator, no photo textures.",
        texture="stone")
