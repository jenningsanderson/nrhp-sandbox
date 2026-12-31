#!/usr/bin/env python3
"""Windfall Harbor Shelter Cabin, Angoon (95001299). Evidence: 'three-sided Adirondack shelter cabin with a peeled log superstructure' and shake walls/roof (CCC, Admiralty Island Canoe Route) Photo p.1: open front with diagonal log braces, shake shed roof with raised rear slope, log posts, bunk platform inside
Match: only Overture candidate within search radius: isolated 45m2/7.5x6.0m footprint 87m from NRHP point in wilderness; identity inferred, flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "95001299"; NAME = 'Windfall Harbor Shelter Cabin'
GERS = "8da50cc2-9992-4f99-ac2e-9b5f840b2ab9"
ANG = 166.2; EAVE = 2.1; TOTAL = 3.5
WALL = [0.52, 0.44, 0.34, 1]; ROOF = [0.45, 0.4, 0.34, 1]; ACCENT = [0.16, 0.14, 0.12, 1]; TEXTURE = "shingle"
ANCHOR = (-134.308214075, 57.835249575)
WKB = "010300000001000000050000004858af7ddcc960c0a18fe854e8ea4c4057427749dcc960c0b2f4a10beaea4c405992f249ddc960c0a06f0b96eaea4c4065f8f47dddc960c0fa4a7bdee8ea4c404858af7ddcc960c0a18fe854e8ea4c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '8da50cc2-9992-4f99-ac2e-9b5f840b2ab9', 'version': 1, 'outline': [[-134.3081654, 57.8352152], [-134.3081405, 57.8352675], [-134.3082628, 57.835284], [-134.3082876, 57.8352316], [-134.3081654, 57.8352152]]},
]
U0, U1, V0, V1 = -3.4, 3.4, -2.7, 2.7  # main block, footprint UV metres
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
    seg_walls(s, -3.4, 3.4, -2.7, 2.7, 0, 2.4, sides="SEW")
    [s.B.g.quad('roof', P(s.T(-3.8+(7.6)*i/8, -3.1+(3.2300000000000004)*j/3), 3.35+(-0.3999999999999999)*j/3), P(s.T(-3.8+(7.6)*(i+1)/8, -3.1+(3.2300000000000004)*j/3), 3.35+(-0.3999999999999999)*j/3), P(s.T(-3.8+(7.6)*(i+1)/8, -3.1+(3.2300000000000004)*(j+1)/3), 3.35+(-0.3999999999999999)*(j+1)/3), P(s.T(-3.8+(7.6)*i/8, -3.1+(3.2300000000000004)*(j+1)/3), 3.35+(-0.3999999999999999)*(j+1)/3)) for i in range(8) for j in range(3)]  # raised rear slope
    s.seg((-3.4, -0.27), (3.4, -0.27), 2.50, 2.95, mat="wall")  # clerestory band
    [s.B.g.quad('roof', P(s.T(-3.85+(7.7)*i/8, -0.72+(3.87)*j/3), 2.75+(-0.6000000000000001)*j/3), P(s.T(-3.85+(7.7)*(i+1)/8, -0.72+(3.87)*j/3), 2.75+(-0.6000000000000001)*j/3), P(s.T(-3.85+(7.7)*(i+1)/8, -0.72+(3.87)*(j+1)/3), 2.75+(-0.6000000000000001)*(j+1)/3), P(s.T(-3.85+(7.7)*i/8, -0.72+(3.87)*(j+1)/3), 2.75+(-0.6000000000000001)*(j+1)/3)) for i in range(8) for j in range(3)]  # lower front slope
    for u in (-3.25, 3.25):  # chunky log front posts
        s.column(u, 2.65, 0, 2.25, r=0.19, mat="trim")
    s.box(-3.50, 3.50, 2.48, 2.78, 1.98, 2.28, 'trim')  # log lintel
    for sgn in (-1, 1):  # diagonal angel-braces, post -> lintel centre
        a=(sgn*3.20, 1.05); b=(sgn*0.35, 2.15)
        du,dv=b[0]-a[0],b[1]-a[1]; L=(du*du+dv*dv)**0.5; pu,pv=-dv/L*0.11,du/L*0.11
        pts=[(a[0]+pu,a[1]+pv),(a[0]-pu,a[1]-pv),(b[0]-pu,b[1]-pv),(b[0]+pu,b[1]+pv)]
        s.B.g.quad('trim', *[P(s.T(u, 2.72), h) for u,h in pts])
    s.box(-3.15, 3.15, -2.50, 0.27, 0.35, 0.55, 'trim')  # bunk platform
    s.box(-3.15, 3.15, -2.55, -2.35, 0.55, 1.05, 'trim')  # bunk backrest
    for u in (-3.25, 3.25):  # sill logs, sides only (front stays open)
        s.box(u-0.12, u+0.12, -2.7, 2.7, 0, 0.28, 'accent')
    s.box(-3.4, 3.4, -2.75, -2.50, 0, 0.28, 'accent')
    return s



SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint unsure-match"}))
