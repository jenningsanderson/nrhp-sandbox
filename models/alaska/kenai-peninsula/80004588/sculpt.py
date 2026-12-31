#!/usr/bin/env python3
"""St. Nicholas Chapel, Seldovia (80004588). Evidence: Main chamber 37ft10.5in x 21ft2in, medium low gable roof, quadrangular cupola with pyramidal roof and Orthodox cross West tower 8ft2in x 8ft6.5in, octagonal bell tower with pyramidal roof and high cross Photo: white chapel, two pyramidal-roofed towers/cupolas with crosses, dark gable roof
Match: exact-name St. Nicholas Chapel pool footprint 127m2/16.1x7.9m, 1093m from NRHP point; documented main + tower about 91m2, footprint too-big, documented chapel modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80004588"; NAME = 'St. Nicholas Chapel'
GERS = "22d507e9-f3a1-4b86-b13b-40d0258e7f02"
ANG = 172.5; EAVE = 4.2; TOTAL = 11.0
WALL = [0.89, 0.88, 0.84, 1]; ROOF = [0.33, 0.34, 0.35, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-151.7164325, 59.4394054)
WKB = "010300000001000000050000006a5611c9ebf662c05d2beb483fb84d40b62fa017eef662c0681b24e93fb84d403ffca13eeef662c0348463963db84d40f22213f0ebf662c028942af63cb84d406a5611c9ebf662c05d2beb483fb84d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '22d507e9-f3a1-4b86-b13b-40d0258e7f02', 'version': 1, 'outline': [[-151.7162824, 59.4394313], [-151.716564, 59.4394504], [-151.7165826, 59.4393795], [-151.716301, 59.4393604], [-151.7162824, 59.4394313]]}]
U0, U1, V0, V1 = -3.0, 8.0, -3.2, 3.2  # main block, footprint UV metres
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
    seg_walls(s, -3.0, 8.0, -3.2, 3.2, 0, 4.2)
    s.roof_gable(-3.0,8.0,-3.2,3.2,4.2,6.8,axis='u',over=0.35)
    seg_walls(s, -7.8, -3.0, -1.7, 1.7, 0, 5.8)
    s.roof_hip(-7.8,-3.0,-1.7,1.7,5.8,7.6,1.13,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.5,3.5,'gothic')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.5,3.5,'gothic')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.5,3.5,'gothic')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.5,3.5,'gothic')
    # === stage 3: materials/refinement ===
    s.cyl(4.5,0,1.0,6.4,7.4,mat='wall',seg=8); s.cone(4.5,0,1.25,7.4,8.8,mat='roof',seg=8); s.box(4.43,4.57,-0.07,0.07,8.8,9.9,'trim'); s.box(4.25,4.75,-0.05,0.05,9.35,9.48,'trim'); pass  # west tower rebuilt square in stage 5; s.win(((-7.8,1.7),(-7.8,-1.7)),0.5,1.1,0.15,2.7,'door')
    # === stage 5: judge fix (97ac642f) ===
    # quadrangular west bell tower (was octagonal cone): square bell stage,
    # pyramidal cap, cross; arched bell openings on all four faces
    seg_walls(s,-6.7,-4.1,-1.3,1.3,5.8,7.7)
    s.band(-6.7,-4.1,-1.3,1.3,5.65,5.85,mat='trim',off=0.08)
    s.pyramid(-5.4,0,1.55,1.55,7.7,9.5,mat='roof')
    s.box(-5.47,-5.33,-0.07,0.07,9.5,10.6,'trim'); s.box(-5.65,-5.15,-0.05,0.05,10.05,10.18,'trim')
    s.win(((-6.7,1.3),(-4.1,1.3)),0.5,0.75,6.05,7.35,'arch')
    s.win(((-4.1,-1.3),(-6.7,-1.3)),0.5,0.75,6.05,7.35,'arch')
    s.win(((-6.7,-1.3),(-6.7,1.3)),0.5,0.75,6.05,7.35,'arch')
    s.win(((-4.1,1.3),(-4.1,-1.3)),0.5,0.75,6.05,7.35,'arch')
    # tower side windows below the bell stage
    s.win(((-7.8,1.7),(-3.0,1.7)),0.5,0.8,2.2,3.9,'arch')
    s.win(((-3.0,-1.7),(-7.8,-1.7)),0.5,0.8,2.2,3.9,'arch')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
