#!/usr/bin/env python3
"""Pioneer School House, Anchorage (80000747). Evidence: 30ft4in x 58ft1in 2-story frame shiplap school, hip roof, 4-6 large sash windows per classroom (38x60in, patterned upper sash), corner/side/rear entrances Photo: white 2-story shiplap block, hip roof, tall regular windows
Match: nearest candidate 194m2/18.7x10.3m at 22m, h9.46, assumptive match for documented 30ft4in x 58ft1in school; flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80000747"; NAME = 'Pioneer School House'
GERS = "30e9fc44-fbbd-4a29-af13-524206b8fbe0"
ANG = 20.8; EAVE = 6.6; TOTAL = 9.5
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.36, 0.35, 0.34, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.87557800000002, 61.2199075)
WKB = "01030000000100000005000000f1f44a5906bc62c0105a0f5f269c4e4027dd96c805bc62c041464085239c4e4046d1031f03bc62c0164b917c259c4e4010e9b7af03bc62c0e55e6056289c4e40f1f44a5906bc62c0105a0f5f269c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '30e9fc44-fbbd-4a29-af13-524206b8fbe0', 'version': 3, 'outline': [[-149.875775, 61.219921], [-149.875706, 61.219834], [-149.875381, 61.219894], [-149.87545, 61.219981], [-149.875775, 61.219921]]}]
U0, U1, V0, V1 = -9.1, 9.1, -5.0, 5.0  # main block, footprint UV metres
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
    seg_walls(s, -9.1, 9.1, -5.0, 5.0, 0, 6.6)
    s.roof_hip(-9.1,9.1,-5.0,5.0,6.6,9.5,3.33,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,4.8,6.5,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,4.8,6.5,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.8,6.5,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.8,6.5,'rect')
    # === stage 3: materials/refinement ===
    s.win(((U1,V0),(U1,V1)),0.18,1.15,0.15,2.7,'door'); s.win(((U0,V1),(U0,V0)),0.82,1.15,0.15,2.7,'door'); s.band(U0,U1,V0,V1,6.3,6.65,mat='accent',off=0.10); s.chimney(5.5,0,8.4,10.0)
    # === stage 5: judge fix (97ac642f) ===
    # patterned upper sash: fine muntin grids on both long elevations
    for vv,sgn in ((V1,1),(V0,-1)):
        for u in (-7.28,-3.64,0.0,3.64,7.28):
            for du in (-0.28,0.0,0.28):
                s.box(u+du-0.035,u+du+0.035,vv+sgn*0.14,vv+sgn*0.22,4.85,6.45,'trim')
            for h in (5.35,5.9):
                s.box(u-0.45,u+0.45,vv+sgn*0.14,vv+sgn*0.22,h,h+0.07,'trim')
    # arctic-entry vestibules with gabled hoods at the corner doors + steps
    seg_walls(s,U1,U1+1.15,-3.95,-2.45,0,2.85); s.roof_gable(U1-0.1,U1+1.3,-4.1,-2.3,2.85,3.7,axis='u',over=0.12)
    s.win(((U1+1.15,-3.95),(U1+1.15,-2.45)),0.5,1.05,0.15,2.6,'door')
    seg_walls(s,U0-1.15,U0,2.45,3.95,0,2.85); s.roof_gable(U0-1.3,U0+0.1,2.3,4.1,2.85,3.7,axis='u',over=0.12)
    s.win(((U0-1.15,3.95),(U0-1.15,2.45)),0.5,1.05,0.15,2.6,'door')
    s.steps(((U1+1.15,-3.95),(U1+1.15,-2.45)),0.5,w=1.7,top=0.55,n=3)
    s.steps(((U0-1.15,3.95),(U0-1.15,2.45)),0.5,w=1.7,top=0.55,n=3)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.456722259521484.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
