#!/usr/bin/env python3
"""Anchorage Depot, Anchorage (99001027). Evidence: 338x45ft Moderne concrete depot: original 3-story 218x45ft center, 1948 two-story end additions 60x42ft each, central entrance 45x45ft stepped, wings 70x45ft, flat roof 6/9 first-floor and 6/6 upper recessed windows Photos: long white Moderne depot, stepped central entrance block, regular recessed windows, flat roof
Match: named Anchorage Rail Depot footprint 1319m2/96.5x14.5m at 7.1m, h7.88; documented 338x45ft depot converges. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "99001027"; NAME = 'Anchorage Depot'
GERS = "a81cc7c7-b3eb-48b8-922a-48e558248a5b"
ANG = 0.2; EAVE = 7.2; TOTAL = 11.2
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.48, 0.47, 0.45, 1]; ACCENT = [0.2, 0.23, 0.27, 1]; TEXTURE = "stucco"
ANCHOR = (-149.89044277692307, 61.221624923076924)
WKB = "0103000000010000000e000000db73f45377bc62c07582ecab619c4e40c719790f86bc62c0b010678f619c4e4077291a1086bc62c06b42ffa95d9c4e40b1cc11e882bc62c0ac037ba75d9c4e40c90ee0e382bc62c0d65416855d9c4e40d41632b27fbc62c0acd568835d9c4e40b6a1629c7fbc62c0b2ac45555d9c4e40a2009bbd7dbc62c0ee68d25c5d9c4e40ab1386b77dbc62c03b90508e5d9c4e405e937f777cbc62c0ca4a38995d9c4e40181b04677abc62c00002d6aa5d9c4e4059dc7f647abc62c09af4adc55d9c4e40e794db5177bc62c041f163cc5d9c4e40db73f45377bc62c07582ecab619c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'a81cc7c7-b3eb-48b8-922a-48e558248a5b', 'version': 3, 'outline': [[-149.8895664, 61.2217307], [-149.8913648, 61.2217273], [-149.8913651, 61.2216084], [-149.8909798, 61.2216081], [-149.8909778, 61.221604], [-149.8905879, 61.2216038], [-149.8905775, 61.2215983], [-149.8903492, 61.2215992], [-149.8903463, 61.2216051], [-149.8901937, 61.2216064], [-149.8899417, 61.2216085], [-149.8899405, 61.2216117], [-149.8895654, 61.2216125], [-149.8895664, 61.2217307]]}]
U0, U1, V0, V1 = -47.0, 47.0, 0.0, 11.2  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)

def proud_windows(s, centre=(0, 0)):
    """Stage-5 lesson: openings as shallow proud boxes offset outward;
    flat polys were diagonal-clipped by centroid-sorted renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


install_panelization(Builder, [True, 1.7])  # panelized walls (painter-sort)


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s)
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -47.0, 47.0, 0.0, 11.2, 0, 7.2)
    s.box(-47.25,47.25,-0.25,11.45,7.2,8.0,'roof')
    seg_walls(s, -6.8, 6.8, -2.6, 11.2, 0, 10.4)
    s.box(-7.05,7.05,-2.85,11.45,10.4,11.2,'roof')
    seg_walls(s, -47.0, -33.0, 0.0, 11.2, 0, 7.2)
    s.box(-47.25,-32.75,-0.25,11.45,7.2,8.0,'roof')
    seg_walls(s, 33.0, 47.0, 0.0, 11.2, 0, 7.2)
    s.box(32.75,47.25,-0.25,11.45,7.2,8.0,'roof')
    # === stage 2: openings/features ===
    for t in [0.028, 0.083, 0.139, 0.194, 0.25, 0.306, 0.361, 0.417, 0.472, 0.528, 0.583, 0.639, 0.694, 0.75, 0.806, 0.861, 0.917, 0.972]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.028, 0.083, 0.139, 0.194, 0.25, 0.306, 0.361, 0.417, 0.472, 0.528, 0.583, 0.639, 0.694, 0.75, 0.806, 0.861, 0.917, 0.972]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.028, 0.083, 0.139, 0.194, 0.25, 0.306, 0.361, 0.417, 0.472, 0.528, 0.583, 0.639, 0.694, 0.75, 0.806, 0.861, 0.917, 0.972]: s.win(((U0,V1),(U1,V1)),t,1.0,4.8,6.5,'rect')
    for t in [0.028, 0.083, 0.139, 0.194, 0.25, 0.306, 0.361, 0.417, 0.472, 0.528, 0.583, 0.639, 0.694, 0.75, 0.806, 0.861, 0.917, 0.972]: s.win(((U1,V0),(U0,V0)),t,1.0,4.8,6.5,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.8,6.5,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.8,6.5,'rect')
    # === stage 3: materials/refinement ===
    s.win(((-6.8,-2.6),(6.8,-2.6)),0.5,2.6,0.1,3.4,'door'); s.box(-8.2,8.2,-3.4,-2.4,3.6,3.95,'accent'); [s.box(u-0.35,u+0.35,-0.18,0.02,0,7.2,'trim') for u in (-40,-30,-20,-10,10,20,30,40)]; s.band(-47.0,47.0,0.0,11.2,6.9,7.25,mat='accent',off=0.09); s.steps(((-6.8,-2.6),(6.8,-2.6)),0.5,w=4.0,top=0.6,n=3)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 7.8814826011657715.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
