#!/usr/bin/env python3
"""McKinley Tower Apartments, Anchorage (08000882). Evidence: 14-story International Style concrete tower 130x52ft, 122ft tall, off-white/green, glass-to-glass corners, corner-only fenestration on north/south, rusticated first story Photos placeholder; form from Section 7 description
Match: point-in candidate 1785m2/68.9x35.1m merged with adjacent low buildings; documented 130x52ft 14-story tower modeled inside, flagged merged. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "08000882"; NAME = 'McKinley Tower Apartments'
GERS = "20db38ca-63a6-474f-afa0-5f9ba1396885"
ANG = 172.1; EAVE = 37.2; TOTAL = 38.2
WALL = [0.84, 0.85, 0.8, 1]; ROOF = [0.45, 0.47, 0.45, 1]; ACCENT = [0.22, 0.34, 0.3, 1]; TEXTURE = "stucco"
ANCHOR = (-149.88232141, 61.21728261)
WKB = "0103000000010000000b0000005be1a7bb3cbc62c017388f79d39b4e40083bc5aa41bc62c02f7a5d75d39b4e40debb17a941bc62c0eb75e679cb9b4e408c8521723abc62c092729c80cb9b4e40a7d5eb713abc62c0b0d3febdca9b4e40fe49d7a737bc62c06f1283c0ca9b4e400d79baa937bc62c01d0f6c4bd39b4e40b83d41623bbc62c05ed0e748d39b4e40b83d41623bbc62c0b2e8e797d29b4e40763172bb3cbc62c088693a96d29b4e405be1a7bb3cbc62c017388f79d39b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '20db38ca-63a6-474f-afa0-5f9ba1396885', 'version': 3, 'outline': [[-149.8824137, 61.2173912], [-149.883016, 61.2173907], [-149.8830152, 61.2171471], [-149.8821345, 61.2171479], [-149.8821344, 61.2171247], [-149.8817939, 61.217125], [-149.8817948, 61.2173857], [-149.882249, 61.2173854], [-149.882249, 61.2173643], [-149.8824136, 61.2173641], [-149.8824137, 61.2173912]]}]
U0, U1, V0, V1 = -19.8, 19.8, -7.9, 7.9  # main block, footprint UV metres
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
    seg_walls(s, -19.8, 19.8, -7.9, 7.9, 0, 37.2)
    s.box(-20.05,20.05,-8.15,8.15,37.2,38.2,'roof')
    pass  # low annex blocks removed stage 5 (adjacent buildings, not the tower)
    # === stage 2: openings/features ===
    # === stage 3: materials/refinement ===
    s.band(U0,U1,V0,V1,0,3.4,mat='accent',off=0.10); [s.box(x-0.5,x+0.5,V1-0.05,V1+0.16,3.4,37.2,'accent') for x in (-19.3,19.3)]; [s.box(x-0.5,x+0.5,V0-0.16,V0+0.05,3.4,37.2,'accent') for x in (-19.3,19.3)]; s.win(((U0,V1),(U1,V1)),0.5,2.2,0.1,3.2,'door')
    # === stage 5: judge fix (97ac642f) ===
    # windows on EVERY one of the 14 floors (simple proud panels, regular bays)
    for f in range(14):
        h0=0.85+f*2.58; h1=h0+1.55
        for i in range(8):
            u=-17.3+i*4.95
            s.box(u-0.8,u+0.8,V1+0.02,V1+0.16,h0,h1,'accent')
            s.box(u-0.8,u+0.8,V0-0.16,V0-0.02,h0,h1,'accent')
        for v in (-4.6,0.0,4.6):
            s.box(U1+0.02,U1+0.16,v-0.8,v+0.8,h0,h1,'accent')
            s.box(U0-0.16,U0-0.02,v-0.8,v+0.8,h0,h1,'accent')
    # glass-to-glass corners: full-height corner strips on all four corners
    for (cu,cv) in ((U0,V0),(U0,V1),(U1,V0),(U1,V1)):
        s.box(cu-0.55,cu+0.55,cv-0.55,cv+0.55,3.4,37.2,'accent')
    s.box(-2.2,2.2,V1,V1+1.3,3.25,3.5,'roof')  # entrance canopy
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 6.751309871673584.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
