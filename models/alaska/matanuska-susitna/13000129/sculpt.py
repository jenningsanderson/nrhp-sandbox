#!/usr/bin/env python3
"""Campbell House, Palmer (13000129). Evidence: '1.5-story side gable farmhouse... chimney centrally positioned at the apex of the moderately pitched roof... composite rolled roofing... exposed rafter tails across the front elevation' 'eastern portion of front: wood 6/6 double hung window and Colony vertical plank door near center; western half: paired wood 6/6 double hung windows'; log chicken coop behind (not modeled) Photos PDF not digitized (placeholder); form from Section 7 text only
Match: exact-name Campbell House footprint 97m2/9.9x9.9m at 209m (rural tract, NRHP point offset); no other named candidate; flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "13000129"; NAME = 'Campbell House'
GERS = "bbd9fd15-6603-4496-b658-40da2d8fb141"
ANG = 90.7; EAVE = 3.6; TOTAL = 6.0
WALL = [0.8, 0.76, 0.68, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.2, 0.18, 0.16, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.127121275, 61.57094975)
WKB = "010300000001000000050000002dd4f59f10a462c07d19315816c94e4032d3ac2212a462c0bfdaac5516c94e40d3b36a2112a462c04fcf166b13c94e40e9047e9e10a462c00e0e9b6d13c94e402dd4f59f10a462c07d19315816c94e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'bbd9fd15-6603-4496-b658-40da2d8fb141', 'version': 1, 'outline': [[-149.1270294, 61.5709944], [-149.1272138, 61.5709941], [-149.1272132, 61.5709051], [-149.1270287, 61.5709054], [-149.1270294, 61.5709944]]},
]
U0, U1, V0, V1 = -4.9, 4.9, -4.4, 4.4  # main block, footprint UV metres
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
    seg_walls(s, -4.9, 4.9, -4.4, 4.4, 0, 3.6)
    s.roof_gable(-4.9,4.9,-4.4,4.4,3.6,6.0,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.14, 0.34, 0.82]: s.win(((U0,V1),(U1,V1)),t,0.9,1.1,2.7,'rect')  # asymmetric 2 west + 1 east of door
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    # === stage 5 fix (judge HELD 3.0/2.5/2.5/3.0/2.5 = 2.70): removed invented dormers, asymmetric front (two 6/6 west of door, one east; door/window overlap removed), exposed rafter tails, Colony plank door; text-only, unsure-match kept ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.win(((U0,V1),(U1,V1)),0.58,1.05,0.15,2.5,'door'); s.chimney(0,0,5.4,7.0); s.brackets(((U0,V1+0.3),(U1,V1+0.3)),3.55,n=12)  # rafter tails; dormers removed (unevidenced)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint unsure-match"}))
