#!/usr/bin/env python3
"""Sanctuary River Cabin No. 31, Denali National Park & Preserve (86003206). Evidence: Log cabin 14x16ft interior, 1 story, medium gable roof wood shakes, gable extends to porch on peeled logs, multi-light windows, shutters
Match: named Sanctuary River Cabin No. 31, 20.8m2/4.9x4.2m at 94.7m (name-sim 1.00); documented 14x16ft log cabin fits. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "86003206"; NAME = 'Sanctuary River Cabin No. 31'
GERS = "2deca14f-0a51-4199-b601-5becf8a65d07"
ANG = 175.9; EAVE = 2.6; TOTAL = 4.0
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-149.47329812499999, 63.722827575)
WKB = "01030000000100000005000000d5b727a325af62c050fd834886dc4f4073a1f2af25af62c08c1b6d0b85dc4f40f3188ae024af62c05d69beef84dc4f40cf9ecbd424af62c00909073186dc4f40d5b727a325af62c050fd834886dc4f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '2deca14f-0a51-4199-b601-5becf8a65d07', 'version': 1, 'outline': [[-149.4733444, 63.722848], [-149.4733505, 63.7228102], [-149.4732516, 63.7228069], [-149.473246, 63.7228452], [-149.4733444, 63.722848]]},
]
U0, U1, V0, V1 = -2.45, 2.45, -2.1, 2.1  # main block, footprint UV metres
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
    seg_walls(s, -2.45, 2.45, -2.1, 2.1, 0, 2.6)
    s.roof_gable(-2.45,2.45,-2.1,2.1,2.6,4.0,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.5]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    # === stage 3: materials/refinement ===
    s.box(-2.45,2.45,2.1,3.6,0,0.16,'trim'); [s.column(u,3.45,0,2.4,r=0.11) for u in (-2.2,2.2)]; s.box(-2.7,2.7,2.0,3.8,2.4,2.58,'roof'); s.win(((-2.45,2.1),(2.45,2.1)),0.32,0.95,0.1,2.1,'door'); s.chimney(1.6,-0.8,3.3,4.6,w=0.45,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
