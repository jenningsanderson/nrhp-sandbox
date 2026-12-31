#!/usr/bin/env python3
"""Davis, Mary Lee, House, Fairbanks (82004901). Evidence: 32x48ft 1.5-story frame bungalow, wood-drop siding, overhanging eaves, low hip tin roof, two hip-roofed dormers, leaded-glass storm sash
Match: point-in-footprint 196.3m2/16.8x11.8m; documented 32x48ft 1.5-story bungalow (143m2) modeled inside, CB2. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "82004901"; NAME = 'Davis, Mary Lee, House'
GERS = "a27488a9-6df3-42a4-8931-9b90ef923d30"
ANG = 144.3; EAVE = 3.8; TOTAL = 6.4
WALL = [0.78, 0.72, 0.62, 1]; ROOF = [0.5, 0.51, 0.5, 1]; ACCENT = [0.28, 0.3, 0.32, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.731000475, 64.843324975)
WKB = "0103000000010000000500000024bd0397627762c0f2dd9c00f9355040179348ec647762c0df837c75fa355040fbc9181f667762c05d35cf11f9355040eea309ca637762c03aef5a9df735504024bd0397627762c0f2dd9c00f9355040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'a27488a9-6df3-42a4-8931-9b90ef923d30', 'version': 1, 'outline': [[-147.7307849, 64.8433229], [-147.7310697, 64.8434118], [-147.731216, 64.843327], [-147.7309313, 64.8432382], [-147.7307849, 64.8433229]]},
]
U0, U1, V0, V1 = -7.3, 7.3, -4.9, 4.9  # main block, footprint UV metres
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
    seg_walls(s, -7.3, 7.3, -4.9, 4.9, 0, 3.8)
    s.roof_hip(-7.3,7.3,-4.9,4.9,3.8,6.4,3.27,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    # === stage 3: materials/refinement ===
    s.dormer(-3.4,3.1,'N',3.9,w=1.7,h=1.4,depth=1.5); s.dormer(3.4,3.1,'N',3.9,w=1.7,h=1.4,depth=1.5); s.box(-4.5,4.5,4.9,7.0,0,0.2,'trim'); [s.column(u,6.8,0,3.0,r=0.12) for u in (-4.3,-1.5,1.5,4.3)]; s.box(-4.8,4.8,4.8,7.3,3.0,3.3,'roof'); s.win(((-7.3,4.9),(7.3,4.9)),0.5,1.2,0.1,2.6,'door'); s.chimney(5.5,-2,5.6,7.2,w=0.6,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
