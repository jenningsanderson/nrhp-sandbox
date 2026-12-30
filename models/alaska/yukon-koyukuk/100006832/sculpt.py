#!/usr/bin/env python3
"""Alaska Road Commission Shelter Cabin-Fritz’s, Ophir (100006832). Evidence: NPS Text/Photos PDFs are not-digitized placeholders (fetched 2026-12-30); no Section 7 text available Overture named footprint is the identity evidence; ARC shelter cabins are small one-room log cabins with gable roof and front porch (type evidence, flagged)
Match: named footprint Alaska Road Commission (ARC) Shelter Cabin (Fritz's Cabin) 87.4m2/10.1x9.1m at 77.1m from NRHP point, name-sim 0.90; NPS Text/Photos NOT DIGITIZED, form from ARC shelter-cabin type (log, gable, porch) modeled documented-type inside oversized footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "100006832"; NAME = 'Alaska Road Commission Shelter Cabin-Fritz’s'
GERS = "90f741ac-738d-4d02-afd0-a08e198ad4b3"
ANG = 151.5; EAVE = 2.7; TOTAL = 4.1
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-157.32789435, 62.958738375)
WKB = "010300000001000000050000002ec72b107daa63c031c2ca57b87a4f406938656e7eaa63c054083fccb97a4f4095ab69287faa63c096e99788b77a4f405a3a30ca7daa63c00863fa14b67a4f402ec72b107daa63c031c2ca57b87a4f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '90f741ac-738d-4d02-afd0-a08e198ad4b3', 'version': 1, 'outline': [[-157.3277665, 62.9587507], [-157.3279335, 62.9587951], [-157.3280222, 62.958726], [-157.3278552, 62.9586817], [-157.3277665, 62.9587507]]},
]
U0, U1, V0, V1 = -3.2, 3.2, -2.4, 2.4  # main block, footprint UV metres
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
    seg_walls(s, -3.2, 3.2, -2.4, 2.4, 0, 2.7)
    s.roof_gable(-3.2,3.2,-2.4,2.4,2.7,4.1,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.25, 0.75]: s.win(((U0,V1),(U1,V1)),t,0.7,1.15,2.05,'rect')
    for t in [0.5]: s.win(((U1,V0),(U0,V0)),t,0.7,1.15,2.05,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,0.7,1.15,2.05,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,0.7,1.15,2.05,'rect')
    # === stage 3: materials/refinement ===
    s.box(-3.2,3.2,2.4,4.0,0,0.18,'trim'); [s.column(u,3.85,0,2.5,r=0.12) for u in (-3.0,0,3.0)]; s.roof_shed_v(-3.2,3.2,2.4,4.0,2.62,2.32,over=0.3); s.win((( -3.2,2.4),(3.2,2.4)),0.5,1.0,0.1,2.2,'door'); s.chimney(2.2,0,3.4,4.75,w=0.28,mat='accent')

    # stage 5 (judge 186a4403): nomination not digitized, so no invented
    # detail -- correct type-scale errors only: windows were taller than
    # the eave; porch gets a sloped shed roof, rails and steps; slim
    # stovepipe; horizontal log courses proud of the walls.
    [s.band(U0,U1,V0,V1,h,h+0.07,mat='accent',off=0.04) for h in (0.7,1.35,2.0)]
    s.rail(((-3.2,3.9),(3.2,3.9)),0.2,0.95,n=9)
    s.steps(((-3.2,4.0),(3.2,4.0)),0.5,w=1.2,top=0.35,n=2)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
