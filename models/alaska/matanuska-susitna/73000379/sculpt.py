#!/usr/bin/env python3
"""Knik Site, Wasilla (73000379). Evidence: 'Only two structures remain... what is now the Knik Museum, a two-story balloon frame building that once served as a roadhouse and later a store, and a small log cabin' Photo p.1: two-story horizontal-siding block, steep metal gable roof, small upper windows, larger lower windows, lean-to side wing, KNIK sign in gable, stovepipe
Match: point-in named Knik Museum footprint 102m2/15.4x7.5m; nomination covers museum + log cabin, museum modeled, cabin flagged one-of-several. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "73000379"; NAME = 'Knik Site'
GERS = "8e3f4ae7-2059-40aa-b0e5-cfc0781308c7"
ANG = 171.6; EAVE = 6.0; TOTAL = 9.0
WALL = [0.55, 0.48, 0.4, 1]; ROOF = [0.36, 0.37, 0.38, 1]; ACCENT = [0.85, 0.83, 0.78, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.73013277142857, 61.45734444285714)
WKB = "0103000000010000000800000039888cfd5bb762c03caefce88aba4e40c19371e75db762c0c5bf19468bba4e40689027ee5db762c0a7c013c48aba4e40733b45585eb762c030760cd98aba4e40b821c66b5eb762c02b77555689ba4e40693a3b195cb762c0a23726d588ba4e4051e1630b5cb762c0ef7211df89ba4e4039888cfd5bb762c03caefce88aba4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '8e3f4ae7-2059-40aa-b0e5-cfc0781308c7', 'version': 1, 'outline': [[-149.7299793, 61.4573642], [-149.7302129, 61.4573753], [-149.7302161, 61.4573598], [-149.7302667, 61.4573623], [-149.730276, 61.4573162], [-149.7299925, 61.4573008], [-149.7299859, 61.4573325], [-149.7299793, 61.4573642]]},
]
U0, U1, V0, V1 = -7.3, 5.5, -3.4, 3.3  # main block, footprint UV metres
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
    seg_walls(s, -7.3, 5.5, -3.4, 3.3, 0, 6.0)
    s.roof_gable(-7.3,5.5,-3.4,3.3,6.0,9.0,axis='u',over=0.35)
    seg_walls(s, 5.5, 8.0, -3.0, 3.0, 0, 3.0)
    s.roof_shed_u(5.5,8.0,-3.0,3.0,3.7,2.75,over=0.3)  # shed lean-to
    # === stage 2: openings/features ===
    for t in [0.25, 0.7]: s.win(((U0,V1),(U1,V1)),t,0.9,1.1,2.6,'rect')
    for t in [0.3, 0.75]: s.win(((U1,V0),(U0,V0)),t,0.9,1.1,2.6,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,0.65,4.9,5.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,0.65,4.9,5.7,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,0.65,4.9,5.7,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,0.65,4.9,5.7,'rect')
    # === stage 5 fix (judge HELD 3.5/2.5/3.0/3.5/2.5 = 3.00): upper windows shrunk to small photo size (0.65w, 4.9-5.7), lower long walls 3->2/side, lean-to now shed-roofed (was gabled wing); nominated log cabin absent (museum only), one-of-several kept ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.win(((8.0,3.0),(8.0,-3.0)),0.5,1.2,0.15,2.6,'door'); s.box(5.45,5.6,-1.6,1.6,6.9,7.5,'trim'); s.chimney(-3,0,8.0,9.6,w=0.35)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint one-of-several"}))
