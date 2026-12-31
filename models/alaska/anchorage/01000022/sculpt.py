#!/usr/bin/env python3
"""Gill, Oscar, House, Anchorage (01000022). Evidence: 34x24ft 2-story house with 34x10ft shed addition at rear, arctic entry at front, shiplap siding, E-W gable corrugated metal roof, exposed rafter tails and gable brackets, 1/1 windows, faces north Photos: white 2-story house, shallow metal gable roof, central gabled entry porch, symmetric windows, rear lean-to porch
Match: candidate 1 (114m2/14.8x11.4m, h5.73) at 6.1m chosen over 404m2 merged candidate 0; documented 34x24ft house + 34x10ft rear shed addition converges. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "01000022"; NAME = 'Gill, Oscar, House'
GERS = "30ff4c4a-8b28-4db9-a11b-f8c5d1b3f022"
ANG = 78.5; EAVE = 5.9; TOTAL = 8.0
WALL = [0.89, 0.88, 0.84, 1]; ROOF = [0.55, 0.56, 0.55, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.90892116666666, 61.212490333333335)
WKB = "01030000000100000007000000a20c553115bd62c026512ff8349b4e40fa0967b716bd62c026512ff8349b4e40eee87fb916bd62c01c3f541a319b4e409087bebb15bd62c01c3f541a319b4e409087bebb15bd62c0bc02d193329b4e40a20c553115bd62c0bc02d193329b4e40a20c553115bd62c026512ff8349b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '30ff4c4a-8b28-4db9-a11b-f8c5d1b3f022', 'version': 3, 'outline': [[-149.908837, 61.212554], [-149.909023, 61.212554], [-149.909024, 61.212436], [-149.908903, 61.212436], [-149.908903, 61.212481], [-149.908837, 61.212481], [-149.908837, 61.212554]]}]
U0, U1, V0, V1 = -5.2, 5.2, -1.0, 6.3  # main block, footprint UV metres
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
    seg_walls(s, -5.2, 5.2, -1.0, 6.3, 0, 5.9)
    s.roof_gable(-5.2,5.2,-1.0,6.3,5.9,8.0,axis='u',over=0.35)
    seg_walls(s, -5.2, 5.2, -4.5, -1.0, 0, 3.5)
    s.box(-5.45,5.45,-4.75,-0.75,3.5,3.9,'roof')
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,4.0,5.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,4.0,5.7,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.0,5.7,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.0,5.7,'rect')
    # === stage 3: materials/refinement ===
    s.win(((U0,V1),(U1,V1)),0.5,1.1,0.15,2.6,'door'); s.box(-1.3,1.3,V1,V1+1.2,0,3.1,'wall'); s.roof_gable(-1.5,1.5,V1-0.1,V1+1.35,3.1,4.0,axis='v',over=0.2); s.brackets(((U0,V1+0.3),(U1,V1+0.3)),5.8,n=7); s.chimney(2.8,2.6,7.2,8.8,w=0.4)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 5.729931831359863.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
