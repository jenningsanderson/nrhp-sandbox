#!/usr/bin/env python3
"""Presentation of Our Lord Chapel, Nikolai (80004584). Evidence: Segments vestibule/nave/altar lengths 11\'10"/23\'10"/11\'9", widths 16\'3"/18\'1"/16\'6" (Russian Orthodox multi-property nomination, Nikolai section Item 7 p.26) Nave four-sided pyramidal roof + octagonal cylinder + onion crown + Russian Orthodox cross; end segments medium gable roofs with RO crosses; entrance on south wall of vestibule
Match: point-in-footprint 118.3m2/16.2x7.3m; documented three segments (vestibule/nave/altar) total ~14.6m long, widths 4.9-5.5m, fits footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80004584"; NAME = 'Presentation of Our Lord Chapel'
GERS = "69ae8fef-a531-4da2-9280-eed77a951af5"
ANG = 151.7; EAVE = 3.8; TOTAL = 9.6
WALL = [0.86, 0.84, 0.78, 1]; ROOF = [0.4, 0.44, 0.42, 1]; ACCENT = [0.2, 0.24, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-154.376352175, 63.01261315)
WKB = "0103000000010000000500000089e9e7f20b4c63c0553607639f814f4088a130830c4c63c009e7ae809d814f4057186c340a4c63c08d89833a9b814f403d1059a4094c63c0d9d8db1c9d814f4089e9e7f20b4c63c0553607639f814f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '69ae8fef-a531-4da2-9280-eed77a951af5', 'version': 1, 'outline': [[-154.3764586, 63.0126766], [-154.3765274, 63.0126191], [-154.3762457, 63.0125497], [-154.376177, 63.0126072], [-154.3764586, 63.0126766]]},
]
U0, U1, V0, V1 = -7.3, -3.7, -2.45, 2.45  # main block, footprint UV metres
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
    seg_walls(s, -7.3, -3.7, -2.45, 2.45, 0, 3.4)
    s.roof_gable(-7.3,-3.7,-2.45,2.45,3.4,5.2,axis='u',over=0.18)
    seg_walls(s, -3.7, 3.6, -2.75, 2.75, 0, 3.8)
    s.pyramid(-0.050000000000000044,0.0,3.95,3.05,3.8,6.4)
    seg_walls(s, 3.6, 7.2, -2.5, 2.5, 0, 3.4)
    s.roof_gable(3.6,7.2,-2.5,2.5,3.4,5.2,axis='u',over=0.18)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    # === stage 3: materials/refinement ===
    s.cyl(0,0,1.45,5.95,7.0,mat='wall',seg=8); s.cyl(0,0,1.62,7.0,7.5,mat='roof',seg=8); s.cone(0,0,1.58,7.42,8.75,mat='roof',seg=8); s.box(-0.07,0.07,-0.07,0.07,8.7,9.7,'trim'); s.box(-0.36,0.36,-0.05,0.05,9.25,9.38,'trim'); s.box(-0.25,0.25,-0.05,0.05,8.92,9.03,'trim'); s.box(-0.28,0.28,-0.05,0.05,8.78,8.86,'trim'); s.win(((-7.3,-2.45),(-3.7,-2.45)),0.5,1.1,0.1,2.5,'door')

    # stage 5: true bulbous onion (drum + bulge + tapering cone) at
    # photo proportion; side segments carry onion finials on poles
    # (photo), not plain crosses; two large nave windows per side.
    for u in (-5.5, 5.4):
        s.column(u,0,5.0,6.35,r=0.06)
        s.cyl(u,0,0.30,6.05,6.42,mat='roof',seg=8)
        s.cone(u,0,0.29,6.38,6.95,mat='roof',seg=8)
        s.box(u-0.05,u+0.05,-0.05,0.05,6.9,7.45,'trim')
        s.box(u-0.24,u+0.24,-0.04,0.04,7.18,7.28,'trim')
    for u in (-1.8, 1.8):
        s.win(((u-0.9,2.75),(u+0.9,2.75)),0.5,1.1,1.25,3.15,'rect')
        s.win(((u+0.9,-2.75),(u-0.9,-2.75)),0.5,1.1,1.25,3.15,'rect')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
