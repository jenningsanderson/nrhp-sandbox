#!/usr/bin/env python3
"""Thayer Lake North Shelter Cabin, Angoon (95001304). Evidence: 'three-sided Adirondack style shelter cabin... Admiralty Island Canoe Route' (CCC); shake walls/roof, peeled log superstructure Photo p.1: shake gable/shed roof with raised rear slope, vertical shake side walls, dark open front
Match: only Overture candidate within search radius: isolated 19m2/5.2x3.8m footprint 52m from NRHP point, size consistent with shelter cabin; flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "95001304"; NAME = 'Thayer Lake North Shelter Cabin'
GERS = "fa3372b3-a82a-451f-b0fb-5a3da98ed500"
ANG = 133.6; EAVE = 2.0; TOTAL = 3.3
WALL = [0.54, 0.46, 0.36, 1]; ROOF = [0.48, 0.43, 0.37, 1]; ACCENT = [0.15, 0.13, 0.11, 1]; TEXTURE = "shingle"
ANCHOR = (-134.411531525, 57.689216200000004)
WKB = "010300000001000000050000007f5f6dd62acd60c066063b0f38d84c402b0252512bcd60c05439ed2939d84c40edc1ffb12bcd60c031d9d36938d84c405b6fe5362bcd60c043a6214f37d84c407f5f6dd62acd60c066063b0f38d84c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'fa3372b3-a82a-451f-b0fb-5a3da98ed500', 'version': 1, 'outline': [[-134.4114792, 57.6892108], [-134.4115378, 57.6892445], [-134.4115839, 57.6892216], [-134.4115252, 57.6891879], [-134.4114792, 57.6892108]]},
]
U0, U1, V0, V1 = -2.3, 2.3, -1.6, 1.6  # main block, footprint UV metres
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
    # === stage 5 fix (judge HELD): open three-sided Adirondack shelter ===
    # Shake side/back walls only (front N side open, no fake dark slab);
    # two-slope shake roof: lower front slope + raised rear slope with
    # clerestory band; chunky peeled-log front posts, lintel and diagonal
    # angel-braces; bunk platform visible inside. Identity/footprint
    # unsure-match kept (sole candidate, unverified).
    seg_walls(s, -2.3, 2.3, -1.6, 1.6, 0, 2.3, sides="SEW")
    [s.B.g.quad('roof', P(s.T(-2.6999999999999997+(5.3999999999999995)*i/8, -2.0+(2.24)*j/3), 3.25+(-0.3999999999999999)*j/3), P(s.T(-2.6999999999999997+(5.3999999999999995)*(i+1)/8, -2.0+(2.24)*j/3), 3.25+(-0.3999999999999999)*j/3), P(s.T(-2.6999999999999997+(5.3999999999999995)*(i+1)/8, -2.0+(2.24)*(j+1)/3), 3.25+(-0.3999999999999999)*(j+1)/3), P(s.T(-2.6999999999999997+(5.3999999999999995)*i/8, -2.0+(2.24)*(j+1)/3), 3.25+(-0.3999999999999999)*(j+1)/3)) for i in range(8) for j in range(3)]  # raised rear slope
    s.seg((-2.3, -0.16), (2.3, -0.16), 2.40, 2.85, mat="wall")  # clerestory band
    [s.B.g.quad('roof', P(s.T(-2.75+(5.5)*i/8, -0.61+(2.66)*j/3), 2.65+(-0.6000000000000001)*j/3), P(s.T(-2.75+(5.5)*(i+1)/8, -0.61+(2.66)*j/3), 2.65+(-0.6000000000000001)*j/3), P(s.T(-2.75+(5.5)*(i+1)/8, -0.61+(2.66)*(j+1)/3), 2.65+(-0.6000000000000001)*(j+1)/3), P(s.T(-2.75+(5.5)*i/8, -0.61+(2.66)*(j+1)/3), 2.65+(-0.6000000000000001)*(j+1)/3)) for i in range(8) for j in range(3)]  # lower front slope
    for u in (-2.15, 2.15):  # chunky log front posts
        s.column(u, 1.55, 0, 2.15, r=0.19, mat="trim")
    s.box(-2.40, 2.40, 1.38, 1.68, 1.88, 2.18, 'trim')  # log lintel
    for sgn in (-1, 1):  # diagonal angel-braces, post -> lintel centre
        a=(sgn*2.10, 0.95); b=(sgn*0.35, 2.05)
        du,dv=b[0]-a[0],b[1]-a[1]; L=(du*du+dv*dv)**0.5; pu,pv=-dv/L*0.11,du/L*0.11
        pts=[(a[0]+pu,a[1]+pv),(a[0]-pu,a[1]-pv),(b[0]-pu,b[1]-pv),(b[0]+pu,b[1]+pv)]
        s.B.g.quad('trim', *[P(s.T(u, 1.62), h) for u,h in pts])
    s.box(-2.05, 2.05, -1.40, 0.16, 0.35, 0.55, 'trim')  # bunk platform
    s.box(-2.05, 2.05, -1.45, -1.25, 0.55, 1.05, 'trim')  # bunk backrest
    for u in (-2.15, 2.15):  # sill logs, sides only (front stays open)
        s.box(u-0.12, u+0.12, -1.6, 1.6, 0, 0.28, 'accent')
    s.box(-2.3, 2.3, -1.65, -1.40, 0, 0.28, 'accent')
    return s



SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint unsure-match"}))
