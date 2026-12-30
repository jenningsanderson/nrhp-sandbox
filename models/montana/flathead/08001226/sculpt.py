#!/usr/bin/env python3
"""MANUAL bespoke: Sherwood Lodge (main lodge) (08001226), ca.1919, Lake McDonald.
Read S7 + Photos pp.1-5 (p.1 north end w/ carved totem post + stone chimney-
room door + porch steps; p.2 SE: three-sided bay on south wall, east porch
under extended roof slope, cobblestone kneewall, log posts; pp.3-4 boathouse
and p.5 septic pumphouse = other contributing/noncontributing resources,
NOT modeled). Text: unpeeled notched cedar logs, clay daubing, heavy cedar
shakes; two rectangular 1.5-story gable blocks offset, larger east block
side-gabled, long east wall facing lake, roof extended over open porch on
heavy log posts, cobblestone kneewall + stone steps at each end, oversized
center plank door flanked by 8-light casements w/ 2-light transoms,
three-sided bay w/ tall multi-light casements + hipped roof on south wall,
large cobblestone chimney on west wall, north kneewalls chest-height,
smaller stone chimney between blocks, west block (kitchen/bedrooms) offset,
ridgelines parallel, separate door off small stone porch, 12-light kitchen
sash, small 6-light upper casements.
Footprint 10.5 x 18.65 m rectangle = envelope of the two offset blocks +
porch; block split/offset inside it is interpretation (flagged minor).
Principal facade = east (lake) wall. Eave 3.7 m, east peak 7.0 m by photo
proportion (no Overture height; manifest area-default rejected as generic).
Local: u east (2.2 deg), v north.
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
 {'gersId':'dd0576e4-d9eb-4010-84c0-6d89025254a5','version':1,
  'outline':[[-113.995373,48.5370027],[-113.9953631,48.5368342],[-113.9952204,48.5368379],[-113.9952303,48.5370064],[-113.995373,48.5370027]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "08001226", "dd0576e4-d9eb-4010-84c0-6d89025254a5"
A = math.radians(2.2); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, PEAK = 3.7, 7.0

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def rect_walls(u0, u1, v0, v1, h):
        segs = {"s": S(u0, v0, u1, v0), "e": S(u1, v0, u1, v1),
                "n": S(u1, v1, u0, v1), "w": S(u0, v1, u0, v0)}
        for seg in segs.values():
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.05)   # stone foundation
        return segs
    def gable_roof(u0, u1, v0, v1, ridge_u, eave, peak, east_ext=None):
        # ridge along v; gable triangles at v0/v1 over wall span u0..u1
        for v in (v0, v1):
            g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(ridge_u, v), peak))
        B.roof_quad("roof", (T(u0 - 0.35, v0 - 0.35), eave), (T(u0 - 0.35, v1 + 0.35), eave),
                    (T(ridge_u, v1 + 0.35), peak), (T(ridge_u, v0 - 0.35), peak))
        if east_ext:  # slope continues over porch to (u_ext, h_ext)
            ue, he = east_ext
            B.roof_quad("roof", (T(ue, v1 + 0.35), he), (T(ue, v0 - 0.35), he),
                        (T(ridge_u, v0 - 0.35), peak), (T(ridge_u, v1 + 0.35), peak))
        else:
            B.roof_quad("roof", (T(u1 + 0.35, v1 + 0.35), eave), (T(u1 + 0.35, v0 - 0.35), eave),
                        (T(ridge_u, v0 - 0.35), peak), (T(ridge_u, v1 + 0.35), peak))
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=-A)
    def post(u, v, h0, h1, r=0.15, mat="accent"):
        c = T(u, v); g.cylinder(mat, [c[0], h0, -c[1]], r, h1 - h0, segments=9)

    # east (main) block + west block offset north
    E = rect_walls(-1.4, 3.9, -7.8, 6.2, EAVE)
    W = rect_walls(-5.25, -0.4, -3.2, 9.3, 3.6)
    gable_roof(-1.4, 3.9, -7.8, 6.2, 1.25, EAVE, PEAK, east_ext=(5.55, 2.55))
    gable_roof(-5.25, -0.4, -3.2, 9.3, -2.82, 3.6, 6.6)
    # log-end stacks at east block corners
    for (u, v) in [(3.9, -7.8), (3.9, 6.2), (-5.25, 9.3), (-5.25, -3.2)]:
        for i in range(8):
            box_uv("accent", u - 0.16, u + 0.16, v - 0.16, v + 0.16, 0.25 + i * 0.45, 0.5 + i * 0.45)
    # east porch: flagged stone floor, cobblestone kneewall, heavy log posts
    box_uv("trim", 3.9, 5.3, -7.8, 6.2, 0, 0.45)
    box_uv("trim", 5.02, 5.3, -7.8, 6.2, 0.45, 1.05)
    for v in (-7.3, -3.9, -0.5, 2.9, 5.9):
        post(5.12, v, 1.05, 2.72, 0.16)
    for v in (-8.35, 6.75):   # stone steps at each porch end
        for i in range(3):
            box_uv("trim", 4.1, 5.1, v - 0.28 + i * 0.0, v + 0.28, 0, 0.15 + i * 0.15)
    # east wall: oversized plank door flanked by casements + transoms
    e = E["e"]; te = lambda v: (v + 7.8) / 14.0
    B.door(e[0], e[1], te(-0.8), w=1.25, h0=0.45, h1=2.75, transom=False)
    for v in (-4.3, 2.7):
        B.rect(e[0], e[1], te(v), 1.15, 0.95, 2.45, mullions=3)
        B.rect(e[0], e[1], te(v), 1.15, 2.55, 2.95, mullions=1)   # transom
    B.rect(e[0], e[1], te(5.2), 0.7, 1.1, 2.3, mullions=1)
    # three-sided bay on south wall, hipped roof
    bay = [S(-0.4, -7.8, 0.2, -9.25), S(0.2, -9.25, 2.4, -9.25), S(2.4, -9.25, 3.0, -7.8)]
    for seg in bay:
        B.wall(seg[0], seg[1], 3.0, "wall", 0, 0)
        B.rect(seg[0], seg[1], 0.5, 0.85, 0.85, 2.65, mullions=2)
    apex_a, apex_b = T(0.85, -8.55), T(1.75, -8.55)
    for (u0, v0, u1, v1) in [(-0.55, -7.75, 0.2, -9.45), (0.2, -9.45, 2.4, -9.45), (2.4, -9.45, 3.15, -7.75)]:
        B.roof_quad("roof", (T(u0, v0), 3.0), (T(u1, v1), 3.0), (apex_b, 3.95), (apex_a, 3.95))
    # north end: chest-height stone kneewall, chimney-room door, totem post
    box_uv("trim", -1.4, 3.9, 6.2, 6.55, 0, 1.3)
    n = E["n"]; tn = lambda u: (3.9 - u) / 5.3
    B.door(n[0], n[1], tn(0.4), w=0.95, h0=0.3, h1=2.45, transom=False)
    B.rect(n[0], n[1], tn(2.6), 0.75, 1.15, 2.35, mullions=1)
    B.rect(n[0], n[1], tn(1.25), 0.65, 4.35, 5.35, mullions=1)   # upper 6-light
    post(4.15, 6.75, 0, 4.3, 0.19)                                # carved post (plain)
    for i in range(5):
        box_uv("wall", 3.92, 4.38, 6.52, 6.98, 0.7 + i * 0.75, 0.95 + i * 0.75)
    # south gable upper window
    s = E["s"]; B.rect(s[0], s[1], (1.25 + 1.4) / 5.3, 0.65, 4.35, 5.35, mullions=1)
    # chimneys: large cobblestone west wall (south of west block), smaller between blocks
    box_uv("accent", -2.25, -1.3, -5.6, -3.9, 0, 8.15)
    box_uv("trim", -2.4, -1.15, -5.75, -3.75, 7.9, 8.3)
    box_uv("accent", -1.25, -0.45, 6.2, 7.05, 0, 7.55)
    box_uv("trim", -1.38, -0.32, 6.08, 7.17, 7.32, 7.7)
    # west block: separate door + small stone porch (west), 12-light kitchen sash
    w = W["w"]; tw = lambda v: (9.3 - v) / 12.5
    B.door(w[0], w[1], tw(7.6), w=0.95, h0=0.4, h1=2.5, transom=False)
    box_uv("trim", -5.95, -5.25, 6.9, 8.3, 0, 0.4)
    B.rect(w[0], w[1], tw(2.0), 1.5, 1.0, 2.5, mullions=3)
    B.rect(w[0], w[1], tw(-1.2), 0.8, 1.1, 2.3, mullions=1)
    wn = W["n"]; B.rect(wn[0], wn[1], 0.5, 0.65, 4.2, 5.2, mullions=1)
    B.rect(wn[0], wn[1], 0.5, 0.85, 1.05, 2.35, mullions=1)   # north ground window (inferred)
    ws = W["s"]; B.rect(ws[0], ws[1], 0.5, 0.65, 4.2, 5.2, mullions=1)
    we = W["e"]; B.rect(we[0], we[1], (8.0 + 3.2) / 12.5, 0.75, 1.1, 2.3, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Sherwood Lodge", GERS, B,
      [0.50, 0.36, 0.24, 1], [0.48, 0.38, 0.28, 1], [0.28, 0.22, 0.18, 1], EAVE, PEAK,
      "Manual bespoke from S7 + Photos pp.1-5 viewed (main lodge pp.1-2; boathouse/pumphouse not modeled). Two offset 1.5-story log blocks, parallel ridges, east lake facade with porch under extended roof slope, cobblestone kneewall/log posts, plank door + casements/transoms, three-sided south bay with hipped roof, cobblestone chimneys, north stone kneewall + carved post (plain). Eave 3.7m peak 7.0m by photo proportion. Footprint rectangle used as envelope; block split/offset interpreted. No generator, no photo textures.",
      texture="clapboard")
