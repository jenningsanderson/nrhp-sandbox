#!/usr/bin/env python3
"""St. John the Baptist Chapel, Naknek (80000750). Evidence: 'nave and altar... rectangular chamber measuring approximately 30'3" in length by 19'2" in width, lighted by four 6-light window sashes on each of the north and south walls' 'entry vestibule... approximately 10'3" square' at west end; 'low-angle gable roof... galvanized metal'; 'single prominent R.O. high cross' near ridge midpoint Photo p.1: white horizontal siding, metal gable roof, lower vestibule left, bell on elevated uncovered platform by vestibule, Orthodox cross on ridge
Match: candidate 1 (188m2, 20.4x9.2m) at 34m chosen over 539m2 cannery-scale candidate 0 at 24m; documented chapel ~71m2, so footprint is too large/merged and identity is not certain; NPS county field places Naknek chapel in Skagway-Yakutat-Angoon census (Bristol Bay in nomination). Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80000750"; NAME = 'St. John the Baptist Chapel'
GERS = "86a31602-598e-49d3-b43c-6c6873861b73"
ANG = 105.6; EAVE = 3.6; TOTAL = 7.0
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.55, 0.56, 0.55, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.010186525, 58.727776500000004)
WKB = "01030000000100000005000000167a0e7654a063c0cda090532a5d4d40c68c4bb053a063c0ffc64384245d4d40e54c6e6f52a063c052abf93b255d4d404f8afb3453a063c02085460b2b5d4d40167a0e7654a063c0cda090532a5d4d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '86a31602-598e-49d3-b43c-6c6873861b73', 'version': 1, 'outline': [[-157.0103102, 58.7278542], [-157.0102159, 58.7276769], [-157.0100629, 58.7276988], [-157.0101571, 58.7278761], [-157.0103102, 58.7278542]]},
]
U0, U1, V0, V1 = -2.0, 7.2, -2.9, 2.9  # main block, footprint UV metres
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
    seg_walls(s, -2.0, 7.2, -2.9, 2.9, 0, 3.6)
    s.roof_gable(-2.0,7.2,-2.9,2.9,3.6,5.0,axis='u',over=0.35)
    seg_walls(s, -5.1, -2.0, -1.55, 1.55, 0, 2.8)
    s.roof_gable(-5.1,-2.0,-1.55,1.55,2.8,3.9,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,0.75,1.5,2.7,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,0.75,1.5,2.7,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,0.75,1.5,2.7,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,0.75,1.5,2.7,'rect')
    # === stage 5 fix (judge HELD 3.5/3.5/3.5/4.0/2.0 = 3.30): lowered roof pitch (nave ridge 5.6->5.0, vestibule 4.2->3.9), shrank sashes to small 6-light proportions (0.75w, 1.5-2.7); footprint unsure-match kept, identity/anchor unverified ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.box(2.52,2.68,-0.08,0.08,4.9,7.0,'trim'); s.box(2.25,2.95,-0.06,0.06,6.45,6.6,'trim'); s.box(2.38,2.82,-0.06,0.06,5.95,6.07,'trim'); s.win(((-5.1,1.55),(-5.1,-1.55)),0.5,1.1,0.1,2.4,'door'); s.box(-4.6,-3.4,1.8,2.9,0,1.5,'accent'); s.cyl(-4.0,2.35,0.45,1.5,2.3,mat='accent',seg=10)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint unsure-match"}))
