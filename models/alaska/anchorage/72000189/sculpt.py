#!/usr/bin/env python3
"""Old St. Nicholas Russian Orthodox Church, Eklutna (72000189). Evidence: Hand-hewn log church about 8x5m, two south double-sash 12-light windows, west enclosed porch with plank door, Greek cross on four-legged tower above porch, blank east end, low shingle gable roof from 2.5m Photos: dark log walls, low gable roof, small tower with pyramidal cap over west porch
Match: named Old St. Nicholas Russian Orthodox Church footprint 63m2/9.8x6.4m at 1.6m; size converges with documented log church. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "72000189"; NAME = 'Old St. Nicholas Russian Orthodox Church'
GERS = "e592c2cb-67d7-4f9c-9379-feeb43ad8564"
ANG = 159.4; EAVE = 2.9; TOTAL = 7.6
WALL = [0.42, 0.33, 0.24, 1]; ROOF = [0.34, 0.32, 0.3, 1]; ACCENT = [0.85, 0.82, 0.74, 1]; TEXTURE = "log"
ANCHOR = (-149.36149995, 61.4609178)
WKB = "010300000001000000050000005120a28790ab62c02a2389b9ffba4e4041bd74ee91ab62c0236019c000bb4e400b900d4992ab62c0c501f4fbfeba4e401bf33ae290ab62c0cbc463f5fdba4e405120a28790ab62c02a2389b9ffba4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'e592c2cb-67d7-4f9c-9379-feeb43ad8564', 'version': 1, 'outline': [[-149.3613928, 61.4609291], [-149.3615639, 61.4609604], [-149.3616071, 61.4609065], [-149.361436, 61.4608752], [-149.3613928, 61.4609291]]}]
U0, U1, V0, V1 = -2.8, 4.8, -2.5, 2.5  # main block, footprint UV metres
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
    seg_walls(s, -2.8, 4.8, -2.5, 2.5, 0, 2.9)
    s.roof_gable(-2.8,4.8,-2.5,2.5,2.9,4.7,axis='u',over=0.35)
    seg_walls(s, -4.8, -2.8, -1.9, 1.9, 0, 2.5)
    s.roof_gable(-4.8,-2.8,-1.9,1.9,2.5,3.9,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.25, 0.75]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in []: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in []: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in []: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.win(((-4.8,1.9),(-4.8,-1.9)),0.5,1.05,0.15,2.4,'door'); [s.column(-3.8+dx,dy,3.6,5.6,r=0.09) for dx in (-0.7,0.7) for dy in (-0.7,0.7)]; s.cone(-3.8,0,1.25,5.6,6.7,mat='roof',seg=4); s.box(-3.87,-3.73,-0.07,0.07,6.7,7.7,'trim'); s.box(-4.05,-3.55,-0.05,0.05,7.25,7.38,'trim')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
