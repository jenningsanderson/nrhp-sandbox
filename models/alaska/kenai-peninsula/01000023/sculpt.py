#!/usr/bin/env python3
"""Thorn--Stingley House, Homer (01000023). Evidence: 3-story frame bungalow/cottage, steep gable, two front dormers, shed addition at west rear, horizontal shiplap upper walls over vertical-board basement 3-bay front, off-center door under decorative gable, band of three double-hung windows with shutters left, single window right, garage under SW corner Photos: pale siding, dark steep roof, front balcony/porch, tall exterior chimney on gable end
Match: exact-name Thorn-Stingley House pool footprint 55m2/9.7x5.8m, 287m from legacy-offset NRHP point; name convergence strong, distance flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "01000023"; NAME = 'Thorn--Stingley House'
GERS = "ca8f1412-00b7-4570-86ff-30dfe843a05b"
ANG = 16.3; EAVE = 6.6; TOTAL = 9.4
WALL = [0.86, 0.84, 0.78, 1]; ROOF = [0.3, 0.29, 0.28, 1]; ACCENT = [0.22, 0.24, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-151.50073327500002, 59.656490149999996)
WKB = "01030000000100000005000000478bd8cc06f062c02b1ecd4708d44d40d6e99b8f06f062c0382ee3a606d44d40e355d63605f062c03e473f7507d44d406e47dd7305f062c03137291609d44d40478bd8cc06f062c02b1ecd4708d44d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'ca8f1412-00b7-4570-86ff-30dfe843a05b', 'version': 1, 'outline': [[-151.5008301, 59.6565027], [-151.5008009, 59.656453], [-151.5006365, 59.6564776], [-151.5006656, 59.6565273], [-151.5008301, 59.6565027]]}]
U0, U1, V0, V1 = -4.6, 4.6, -2.7, 2.7  # main block, footprint UV metres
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
    seg_walls(s, -4.6, 4.6, -2.7, 2.7, 0, 6.6)
    s.roof_gable(-4.6,4.6,-2.7,2.7,6.6,9.4,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.13, 0.25, 0.37]: s.win(((U0,V1),(U1,V1)),t,0.85,1.0,2.7,'rect')
    s.win(((U0,V1),(U1,V1)),0.87,0.95,1.0,2.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.0,2.7,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.0,2.7,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.0,2.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,3.9,5.6,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,3.9,5.6,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,3.9,5.6,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,3.9,5.6,'rect')
    # === stage 3: materials/refinement ===
    s.dormer(-2.4,V1,'N',5.6,w=1.1,h=1.4); s.dormer(2.4,V1,'N',5.6,w=1.1,h=1.4); s.win(((U0,V1),(U1,V1)),0.58,1.05,0.15,2.5,'door'); s.box(-4.4,0.4,V1,V1+1.1,2.75,2.95,'roof'); [s.column(u,V1+1.0,0,2.75) for u in (-4.2,-2.2,-0.2)]; s.chimney(4.75,0,0,10.2,w=0.65); pass  # garage doors moved to west end, stage 5
    # === stage 5: judge fix (97ac642f) ===
    # decorative shutters flanking the band of three living-room windows
    for u in (-3.4,-2.3,-1.2):
        s.box(u-0.72,u-0.48,V1+0.02,V1+0.14,1.0,2.7,'accent'); s.box(u+0.48,u+0.72,V1+0.02,V1+0.14,1.0,2.7,'accent')
    # decorative gable over the slightly off-centre front door, on slim posts
    s.roof_gable(0.05,1.85,V1-0.1,V1+1.0,2.65,3.45,axis='v',over=0.12)
    s.column(0.25,V1+0.85,0,2.65,r=0.08); s.column(1.65,V1+0.85,0,2.65,r=0.08)
    # paneled double garage doors (six panes each) under the SW corner, west end
    for vc in (1.85,0.55):
        s.box(U0-0.16,U0-0.02,vc-0.6,vc+0.6,0.12,2.25,'accent')
        for dv in (-0.32,0.32):
            for h in (0.45,1.05,1.65):
                s.box(U0-0.24,U0-0.17,vc+dv-0.2,vc+dv+0.2,h,h+0.42,'trim')
    s.box(U0-0.2,U0-0.05,1.14,1.26,0.12,2.25,'trim')  # centre meeting stile
    # drip molding between horizontal (upper) and vertical (basement) shiplap
    s.band(U0,U1,V0,V1,2.78,2.92,mat='trim',off=0.09)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
