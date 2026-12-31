#!/usr/bin/env python3
"""St. Peter's Episcopal Church, Seward (79003762). Evidence: Church 33x70ft with undercroft/basement with many windows, main chamber 1916, steeple relocated rearward after 1953 Pointed-arch leaded windows three per side, vestibule double door Photos: dark shingled steep-gable church, pointed-arch windows, small rear steeple with cross, round gable window
Match: exact-name St. Peter Episcopal Church pool footprint 247m2/20.5x13.0m, 201m from NRHP point; nomination includes church + rectory, church modeled, flagged one-of-several. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "79003762"; NAME = "St. Peter's Episcopal Church"
GERS = "acbbedd6-dd33-422b-a618-59f9ecba41e9"
ANG = 178.5; EAVE = 5.6; TOTAL = 12.8
WALL = [0.42, 0.36, 0.3, 1]; ROOF = [0.26, 0.25, 0.24, 1]; ACCENT = [0.85, 0.82, 0.74, 1]; TEXTURE = "shingle"
ANCHOR = (-149.4442672625, 60.10268685)
WKB = "01030000000100000009000000d1a2885638ae62c0f32cf7b8250d4e4025a1e35938ae62c065784721240d4e401924d81338ae62c0a639c31e240d4e40d7625c1638ae62c01e1439e9220d4e401db1715835ae62c0d61fbcd1220d4e4032e5435035ae62c0ab7af99d260d4e4066ef31fd37ae62c0f26e76b5260d4e405ace4aff37ae62c034ee72b6250d4e40d1a2885638ae62c0f32cf7b8250d4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'acbbedd6-dd33-422b-a618-59f9ecba41e9', 'version': 2, 'outline': [[-149.4443772, 60.1027137], [-149.4443788, 60.1026651], [-149.4443454, 60.1026648], [-149.4443466, 60.1026279], [-149.4440119, 60.1026251], [-149.444008, 60.102741], [-149.4443346, 60.1027438], [-149.4443356, 60.1027134], [-149.4443772, 60.1027137]]}]
U0, U1, V0, V1 = -5.5, 13.5, -4.9, 4.9  # main block, footprint UV metres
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
    seg_walls(s, -5.5, 13.5, -4.9, 4.9, 0, 5.6)
    s.roof_gable(-5.5,13.5,-4.9,4.9,5.6,10.2,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,2.4,4.4,'gothic')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,2.4,4.4,'gothic')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,2.4,4.4,'gothic')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,2.4,4.4,'gothic')
    # === stage 3: materials/refinement ===
    s.win(((U0,V1),(U0,V0)),0.5,1.5,0.15,2.8,'door'); s.cyl(10.5,0,1.0,9.2,10.6,mat='wall',seg=8); s.cone(10.5,0,1.35,10.6,12.6,mat='roof',seg=8); s.box(10.43,10.57,-0.07,0.07,12.6,13.5,'trim'); s.box(10.28,10.72,-0.05,0.05,13.05,13.18,'trim'); s.win(((U0,V1),(U0,V0)),0.5,1.35,6.75,8.1,'disc')  # true round gable window
    # === stage 5: judge fix (97ac642f) ===
    # regular undercroft window rows, both long sides and the east end
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(((U0,V1),(U1,V1)),t,0.75,0.5,1.4); s.win(((U1,V0),(U0,V0)),t,0.75,0.5,1.4)
    for t in (0.3,0.7):
        s.win(((U1,V0),(U1,V1)),t,0.75,0.5,1.4)
    s.band(U0,U1,V0,V1,1.55,1.72,mat='trim',off=0.07)  # undercroft cap / water table
    # rectory: not modelled (no dimensions in cached excerpt); one-of-several kept explicit in README
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
