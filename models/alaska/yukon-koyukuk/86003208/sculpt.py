#!/usr/bin/env python3
"""Igloo Creek Cabin No. 25, Denali National Park & Preserve (86003208). Evidence: Log cabin 14x16ft, medium gable roof shakes, porch
Match: named Igloo Patrol Cabin candidate 1 (20.9m2/4.9x4.3m at 54.6m) chosen over nearer unnamed similar footprint at 21.3m by name convergence; documented 14x16ft log cabin fits. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "86003208"; NAME = 'Igloo Creek Cabin No. 25'
GERS = "090e5714-7578-4202-97fc-bd4af91407bc"
ANG = 106.8; EAVE = 2.6; TOTAL = 4.1
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-149.585513825, 63.609469125000004)
WKB = "01030000000100000005000000dbb1c7fabcb262c08733bf9a03ce4f4052cebcc1bcb262c09aa4e83702ce4f40f9e41714bcb262c03af8d39002ce4f406778584dbcb262c093c7d3f203ce4f40dbb1c7fabcb262c08733bf9a03ce4f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '090e5714-7578-4202-97fc-bd4af91407bc', 'version': 1, 'outline': [[-149.5855688, 63.609485], [-149.5855416, 63.6094427], [-149.5854588, 63.6094533], [-149.5854861, 63.6094955], [-149.5855688, 63.609485]]},
]
U0, U1, V0, V1 = -2.45, 2.45, -2.15, 2.15  # main block, footprint UV metres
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
    seg_walls(s, -2.45, 2.45, -2.15, 2.15, 0, 2.6)
    s.roof_gable(-2.45,2.45,-2.15,2.15,2.6,4.1,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.5]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    # === stage 3: materials/refinement ===
    s.box(-2.45,2.45,2.15,3.55,0,0.16,'trim'); [s.column(u,3.4,0,2.4,r=0.11) for u in (-2.2,2.2)]; s.box(-2.7,2.7,2.05,3.75,2.4,2.58,'roof'); s.win(((-2.45,2.15),(2.45,2.15)),0.35,0.95,0.1,2.1,'door')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
