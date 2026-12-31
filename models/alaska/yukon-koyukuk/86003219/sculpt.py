#!/usr/bin/env python3
"""Upper Windy Creek Ranger Cabin No. 7, Denali National Park & Preserve (86003219). Evidence: Peeled log cabin 12x14ft, medium gable roof corrugated steel over sod/poles, porch
Match: named Windy Patrol Cabin 22.4m2/6.1x3.7m at 24.8m; documented 12x14ft peeled-log cabin + porch fits elongated footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "86003219"; NAME = 'Upper Windy Creek Ranger Cabin No. 7'
GERS = "16f0932c-d924-4b11-bb97-3fbbcfcbb2c7"
ANG = 47.4; EAVE = 2.6; TOTAL = 4.0
WALL = [0.52, 0.44, 0.34, 1]; ROOF = [0.55, 0.56, 0.55, 1]; ACCENT = [0.2, 0.17, 0.14, 1]; TEXTURE = "log"
ANCHOR = (-149.026553, 63.4359198)
WKB = "01030000000100000005000000e48409a3d9a062c0575aeb30cbb74f40eabaa6f6d8a062c062307f85ccb74f408212b067d9a062c07353b93fcdb74f40dbfb5415daa062c0687d25ebcbb74f40e48409a3d9a062c0575aeb30cbb74f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '16f0932c-d924-4b11-bb97-3fbbcfcbb2c7', 'version': 1, 'outline': [[-149.026567, 63.4358884], [-149.0264848, 63.435929], [-149.0265387, 63.4359512], [-149.0266215, 63.4359106], [-149.026567, 63.4358884]]},
]
U0, U1, V0, V1 = -3.05, 1.4, -1.85, 1.85  # main block, footprint UV metres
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
    seg_walls(s, -3.05, 1.4, -1.85, 1.85, 0, 2.6)
    s.roof_gable(-3.05,1.4,-1.85,1.85,2.6,4.0,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.5]: s.win(((U0,V1),(U1,V1)),t,0.65,1.25,2.15,'rect')
    for t in [0.5]: s.win(((U1,V0),(U0,V0)),t,0.65,1.25,2.15,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,0.65,1.25,2.15,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,0.65,1.25,2.15,'rect')
    # === stage 3: materials/refinement ===
    s.box(1.4,3.05,-1.85,1.85,0,0.16,'accent'); [s.column(2.9,v,0,2.45,r=0.12) for v in (-1.65,0,1.65)]; s.roof_gable(1.4,3.05,-1.85,1.85,2.45,3.55,axis='u',over=0.3); s.win(((1.4,-1.85),(1.4,1.85)),0.5,0.95,0.1,2.1,'door')

    # stage 5: open-porch rails, exposed purlin ends under porch gable
    [s.box(2.92,3.08,-1.8,1.8,h,h+0.1,'wall') for h in (0.45,0.85)]
    [s.box(2.75,3.3,v-0.06,v+0.06,2.5,2.62,'wall') for v in (-1.2,0,1.2)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
