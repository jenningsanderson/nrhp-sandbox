#!/usr/bin/env python3
"""Alaska Engineering Commission Cottage No. 25, Anchorage (96000094). Evidence: 2-story rectangular AEC cottage, low gable roof, exposed rafter tails, central south entry with glazed door, evenly spaced double-hung windows Photos: pale/grey 2-story cottage, low gable, regular windows, entry porch
Match: named Wilderness Society footprint (cottage reuse) 137m2/21.0x10.4m at 7.0m, h7.57; footprint long vs cottage, flagged too-big, documented cottage modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "96000094"; NAME = 'Alaska Engineering Commission Cottage No. 25'
GERS = "ee77824e-fa72-42a0-8c59-59567bae3439"
ANG = 2.7; EAVE = 6.1; TOTAL = 8.1
WALL = [0.66, 0.68, 0.64, 1]; ROOF = [0.36, 0.35, 0.34, 1]; ACCENT = [0.88, 0.86, 0.8, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.89527992857143, 61.22032981428571)
WKB = "0103000000010000000f0000003447fbc4a6bc62c0f1b33632349c4e40661b13bda7bc62c003f11538349c4e403faa61bfa7bc62c0da77a0a9329c4e407e0459aaa6bc62c0c83ac1a3329c4e402e14faaaa6bc62c0ec2a4943329c4e40c3352d67a5bc62c0462e933c329c4e406416eb65a5bc62c0b6b52a2e339c4e40ffdd4c96a4bc62c0cef7f829339c4e40d55e9f94a4bc62c0276bd443349c4e4043c13170a5bc62c00f290648349c4e40e4a1ef6ea5bc62c01470743a359c4e40165ffe54a6bc62c0fd2da63e359c4e40ab1ed555a6bc62c062838593349c4e4069e78fc4a6bc62c021c20996349c4e403447fbc4a6bc62c0f1b33632349c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'ee77824e-fa72-42a0-8c59-59567bae3439', 'version': 2, 'outline': [[-149.8953576, 61.2203429], [-149.8954759, 61.2203436], [-149.895477, 61.2202961], [-149.8953449, 61.2202954], [-149.8953452, 61.2202839], [-149.8951908, 61.2202831], [-149.8951902, 61.2203119], [-149.8950912, 61.2203114], [-149.8950904, 61.220345], [-149.8951951, 61.2203455], [-149.8951945, 61.2203744], [-149.8953042, 61.2203749], [-149.8953046, 61.2203545], [-149.8953574, 61.2203548], [-149.8953576, 61.2203429]]}]
U0, U1, V0, V1 = -6.1, 6.1, -4.8, 4.8  # main block, footprint UV metres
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
    seg_walls(s, -6.1, 6.1, -4.8, 4.8, 0, 6.1)
    s.roof_gable(-6.1,6.1,-4.8,4.8,6.1,8.1,axis='u',over=0.35)
    pass  # undocumented east addition removed stage 5 (was footprint-driven)
    # === stage 2: openings/features ===
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,4.5,6.2,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,4.5,6.2,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.5,6.2,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.5,6.2,'rect')
    # === stage 3: materials/refinement ===
    s.win(((U0,V1),(U1,V1)),0.5,1.1,0.15,2.6,'door'); s.box(-1.3,1.3,V1,V1+1.2,2.8,3.02,'roof'); [s.column(u,V1+1.05,0,2.8) for u in (-1.1,1.1)]; s.brackets(((U0,V1+0.32),(U1,V1+0.32)),6.0,n=8); s.chimney(3.4,0,7.4,8.8,w=0.55)
    # === stage 5: judge fix (97ac642f) ===
    # exposed rafter tails under both eaves (were brackets only)
    for (vv,sgn) in ((V1,1),(V0,-1)):
        for i in range(11):
            u=-5.5+i*1.1
            s.box(u-0.07,u+0.07,vv+sgn*0.05,vv+sgn*0.62,5.78,5.98,'trim')
    # east end windows now that the addition is gone
    for (h0,h1) in ((1.2,2.9),(4.5,6.2)):
        s.win(((U1,V0),(U1,V1)),0.5,1.0,h0,h1)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 7.572488307952881.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
