#!/usr/bin/env python3
"""Toklat Ranger Station--Pearson Cabin No. 4, Denali National Park & Preserve (86003207). Evidence: Round log cabin 10x12ft inside, low gable roof (split poles/sod/shiplap/asphalt), porch with stacked-log railing; cache and dog houses on site
Match: Toklat Patrol Cabin footprint 45.1m2/8.4x5.3m at 15.7m chosen for Pearson Cabin No.4 (closer of the two Toklat refs claiming it; Upper Toklat No.24 at 55m left unmatched, duplicate GERS not shared); documented 10x12ft cabin + porch inside oversized footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "86003207"; NAME = 'Toklat Ranger Station--Pearson Cabin No. 4'
GERS = "b0f8f39d-1e42-4a7f-aeff-d008c9d1b3d1"
ANG = 81.9; EAVE = 2.5; TOTAL = 3.7
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-150.04841225, 63.51804285)
WKB = "01030000000100000005000000803221418cc162c09da1b8e34dc24f40320ba30f8cc162c03ca7b45950c24f40f36b90ee8cc162c09b0b129150c24f4041930e208dc162c0fc05161b4ec24f40803221418cc162c09da1b8e34dc24f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'b0f8f39d-1e42-4a7f-aeff-d008c9d1b3d1', 'version': 1, 'outline': [[-150.0483709, 63.518002], [-150.0483473, 63.5180771], [-150.0484536, 63.5180837], [-150.0484772, 63.5180086], [-150.0483709, 63.518002]]},
]
U0, U1, V0, V1 = -2.6, 1.8, -1.9, 1.9  # main block, footprint UV metres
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
    seg_walls(s, -2.6, 1.8, -1.9, 1.9, 0, 2.5)
    s.roof_gable(-2.6,1.8,-1.9,1.9,2.5,3.7,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.5]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    # === stage 3: materials/refinement ===
    s.box(1.8,4.1,-1.9,1.9,0,0.16,'trim'); [s.column(3.95,v,0,2.3,r=0.11) for v in (-1.7,1.7)]; s.box(1.7,4.25,-2.05,2.05,2.3,2.48,'roof'); s.rail(((4.1,-1.9),(4.1,1.9)),0.2,1.0,n=7); s.win(((1.8,-1.9),(1.8,1.9)),0.5,0.95,0.1,2.1,'door'); seg_walls(s,-4.0,-3.25,2.75,3.5,2.15,2.95,mat='wall'); s.roof_gable(-4.0,-3.25,2.75,3.5,2.95,3.35,axis='u',over=0.22); [s.column(u,v,0,2.15,r=0.07) for u in (-3.92,-3.33) for v in (2.83,3.42)]  # stage5: small log cache on tall poles (10ft, text), not black cube

    # stage 5: stacked-log porch railing (horizontal log rails + posts)
    for h in (0.35,0.62,0.89):
        s.box(4.02,4.18,-1.85,1.85,h,h+0.13,'wall')
        s.box(1.9,4.1,1.78,1.94,h,h+0.13,'wall')
        s.box(1.9,4.1,-1.94,-1.78,h,h+0.13,'wall')
    [s.column(4.1,v,0.16,1.05,r=0.08) for v in (-1.8,-0.6,0.6,1.8)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
