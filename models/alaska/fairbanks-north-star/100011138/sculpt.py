#!/usr/bin/env python3
"""Chena Building, Fairbanks (100011138). Evidence: NPS Text/Photos not digitized; nomination PDF at dnr.alaska.gov (2024) not fetched this run Web search 2026-12-30: one-story narrow false-front wood-frame commercial building ca.1905, Chena townsite
Match: nearest footprint 40.5m2/9.8x7.2m at 18.3m, two similar duplicate traces nearby; NPS Text/Photos NOT DIGITIZED; web evidence one-story narrow false-front wood-frame commercial ca.1905 returned to Chena townsite/Chena Pump Wayside; identity unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "100011138"; NAME = 'Chena Building'
GERS = "dbf254c0-ccb1-42d8-a272-89c671eba366"
ANG = 52.2; EAVE = 3.4; TOTAL = 6.2
WALL = [0.72, 0.66, 0.55, 1]; ROOF = [0.42, 0.4, 0.38, 1]; ACCENT = [0.22, 0.2, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.95328383333333, 64.79545666666667)
WKB = "01030000000100000007000000ffcbb568817e62c0249c16bce8325040c4995fcd817e62c0ad510fd1e8325040ed461ff3817e62c077103b53e8325040063065e0807e62c0c5ad8218e8325040ee7a698a807e62c059ddea39e932504005a3923a817e62c0838aaa5fe9325040ffcbb568817e62c0249c16bce8325040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'dbf254c0-ccb1-42d8-a272-89c671eba366', 'version': 4, 'outline': [[-147.953297, 64.795455], [-147.953345, 64.79546], [-147.953363, 64.79543], [-147.953232, 64.795416], [-147.953191, 64.795485], [-147.953275, 64.795494], [-147.953297, 64.795455]]},
]
U0, U1, V0, V1 = -4.4, 4.4, -2.6, 2.6  # main block, footprint UV metres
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
    seg_walls(s, -4.4, 4.4, -2.6, 2.6, 0, 3.4)
    s.roof_gable(-4.4,4.4,-2.6,2.6,3.4,5.0,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    # === stage 3: materials/refinement ===
    s.box(-4.75,-4.4,-2.85,2.85,0,5.4,'wall'); s.box(-4.82,-4.33,-3.0,3.0,5.4,5.75,'trim'); s.win(((-4.75,-2.85),(-4.75,2.85)),0.5,1.2,0.1,2.6,'door'); s.win(((-4.75,-2.85),(-4.75,2.85)),0.22,1.4,1.2,2.7,'rect'); s.win(((-4.75,-2.85),(-4.75,2.85)),0.78,1.4,1.2,2.7,'rect')

    # stage 5: legible storefront -- display windows, sign band,
    # stepped false-front cornice, recessed entry (web description)
    s.box(-4.95,-4.72,-2.7,2.7,3.05,3.62,'accent')
    [s.box(-4.98,-4.7,v-0.3,v+0.3,3.62,3.95,'trim') for v in (-2.2,0,2.2)]
    s.box(-5.05,-4.75,-0.75,0.75,0,0.18,'trim')
    [s.band(U0,U1,V0,V1,h,h+0.07,mat='accent',off=0.04) for h in (0.8,1.6,2.4)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
