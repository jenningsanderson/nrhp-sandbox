#!/usr/bin/env python3
"""Lake Guerin West Shelter Cabin, Angoon (95001301). Evidence: 'three-sided Adirondack style shelter... peeled log superstructure and shake walls and roof' (CCC canoe route) Photo p.1: shake-sided shelter, open front with diagonal braces, two-slope shake roof with raised rear section
Match: only Overture candidate within search radius: isolated 29m2/6.2x4.7m footprint 112m from NRHP point; identity inferred, flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "95001301"; NAME = 'Lake Guerin West Shelter Cabin'
GERS = "b4a53f62-8081-45f4-9399-7dba183714ee"
ANG = 17.1; EAVE = 2.1; TOTAL = 3.4
WALL = [0.55, 0.47, 0.37, 1]; ROOF = [0.47, 0.42, 0.36, 1]; ACCENT = [0.16, 0.14, 0.12, 1]; TEXTURE = "shingle"
ANCHOR = (-134.3434701, 57.649028775000005)
WKB = "01030000000100000005000000c5049035feca60c09d24a7c013d34c405d8d4704feca60c0384bc97212d34c4013a57334fdca60c05045e0fe12d34c407b1cbc65fdca60c049de944d14d34c40c5049035feca60c09d24a7c013d34c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'b4a53f62-8081-45f4-9399-7dba183714ee', 'version': 1, 'outline': [[-134.3435314, 57.6490403], [-134.3435079, 57.6490005], [-134.3434088, 57.6490172], [-134.3434323, 57.6490571], [-134.3435314, 57.6490403]]},
]
U0, U1, V0, V1 = -2.8, 2.8, -2.1, 2.1  # main block, footprint UV metres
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
    seg_walls(s, -2.8, 2.8, -2.1, 2.1, 0, 2.4, sides="SEW")
    [s.B.g.quad('roof', P(s.T(-3.1999999999999997+(6.3999999999999995)*i/8, -2.5+(2.6900000000000004)*j/3), 3.35+(-0.3999999999999999)*j/3), P(s.T(-3.1999999999999997+(6.3999999999999995)*(i+1)/8, -2.5+(2.6900000000000004)*j/3), 3.35+(-0.3999999999999999)*j/3), P(s.T(-3.1999999999999997+(6.3999999999999995)*(i+1)/8, -2.5+(2.6900000000000004)*(j+1)/3), 3.35+(-0.3999999999999999)*(j+1)/3), P(s.T(-3.1999999999999997+(6.3999999999999995)*i/8, -2.5+(2.6900000000000004)*(j+1)/3), 3.35+(-0.3999999999999999)*(j+1)/3)) for i in range(8) for j in range(3)]  # raised rear slope
    s.seg((-2.8, -0.21), (2.8, -0.21), 2.50, 2.95, mat="wall")  # clerestory band
    [s.B.g.quad('roof', P(s.T(-3.25+(6.5)*i/8, -0.66+(3.21)*j/3), 2.75+(-0.6000000000000001)*j/3), P(s.T(-3.25+(6.5)*(i+1)/8, -0.66+(3.21)*j/3), 2.75+(-0.6000000000000001)*j/3), P(s.T(-3.25+(6.5)*(i+1)/8, -0.66+(3.21)*(j+1)/3), 2.75+(-0.6000000000000001)*(j+1)/3), P(s.T(-3.25+(6.5)*i/8, -0.66+(3.21)*(j+1)/3), 2.75+(-0.6000000000000001)*(j+1)/3)) for i in range(8) for j in range(3)]  # lower front slope
    for u in (-2.65, 2.65):  # chunky log front posts
        s.column(u, 2.05, 0, 2.25, r=0.19, mat="trim")
    s.box(-2.90, 2.90, 1.88, 2.18, 1.98, 2.28, 'trim')  # log lintel
    for sgn in (-1, 1):  # diagonal angel-braces, post -> lintel centre
        a=(sgn*2.60, 1.05); b=(sgn*0.35, 2.15)
        du,dv=b[0]-a[0],b[1]-a[1]; L=(du*du+dv*dv)**0.5; pu,pv=-dv/L*0.11,du/L*0.11
        pts=[(a[0]+pu,a[1]+pv),(a[0]-pu,a[1]-pv),(b[0]-pu,b[1]-pv),(b[0]+pu,b[1]+pv)]
        s.B.g.quad('trim', *[P(s.T(u, 2.12), h) for u,h in pts])
    s.box(-2.55, 2.55, -1.90, 0.21, 0.35, 0.55, 'trim')  # bunk platform
    s.box(-2.55, 2.55, -1.95, -1.75, 0.55, 1.05, 'trim')  # bunk backrest
    for u in (-2.65, 2.65):  # sill logs, sides only (front stays open)
        s.box(u-0.12, u+0.12, -2.1, 2.1, 0, 0.28, 'accent')
    s.box(-2.8, 2.8, -2.15, -1.90, 0, 0.28, 'accent')
    return s



SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint unsure-match"}))
