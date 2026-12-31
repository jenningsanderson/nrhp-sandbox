#!/usr/bin/env python3
"""Mills, W. P., House, Sitka (77000226). Evidence: 'house is situated on an island 400 feet offshore'; massive Russian saltery stone foundation, courtyard within foundation walls 'high gabled roof, from which spring three off-center dormers'; gray walls, vermillion door Photo: gabled house on rocky island, dormers, trees, stone base
Match: named W.P. Mills House exact-name candidate 230m2 despite NRHP point 201m away (island site point offset); name+size convergence. Origin = footprint anchor.Stage 5 fix: house cube modelled inside massive foundation walls with open courtyard void and courtyard floor (was solid plinth), three off-centre dormers with overhangs, glass sun porch to courtyard, vermillion restricted to great foundation door/house door (glazing and stone now roof mat, accent = vermillion); proud openings, panelized walls, wall baseColorFactor; too-big kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "77000226"; NAME = 'Mills, W. P., House'
GERS = "c5b97ec7-22bc-4b55-b342-c7e1b2573d47"
ANG = 19.5; EAVE = 7.0; TOTAL = 10.2
WALL = [0.58, 0.57, 0.54, 1]; ROOF = [0.36, 0.34, 0.33, 1]; ACCENT = [0.62, 0.16, 0.08, 1]; TEXTURE = "siding"  # vermillion
ANCHOR = (-135.33339535, 57.0482453)
WKB = "0103000000010000000500000055223fd1abea60c0734122122a864c40e84f1bd5a9ea60c0ba2f67b62b864c4088163488aaea60c0176eafbb2f864c40f5e85784acea60c0d17f6a172e864c4055223fd1abea60c0734122122a864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c5b97ec7-22bc-4b55-b342-c7e1b2573d47', 'version': 1, 'outline': [[-135.3334738, 57.0481589], [-135.3332315, 57.048209], [-135.3333169, 57.0483317], [-135.3335592, 57.0482816], [-135.3334738, 57.0481589]]},
]
U0, U1, V0, V1 = -7.9, 7.9, -7.3, 7.3  # main block, footprint UV metres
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



install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls (painter-sort)

def proud_windows(s, centre=(0, 0)):
    """Stage 5: openings as shallow proud boxes offset outward; flat polys
    were diagonal-clipped by centroid-sorted (painter) renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic", "arch"):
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
        def tri(half, off, hb, hh, m):
            a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
            b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
            cc = (cu + nu*off, cv + nv*off)
            s.B.g.triangle(m, P(s.T(*a), hb), P(s.T(*b), hb), P(s.T(*cc), hh))
        if kind in ("gothic", "arch"):
            spring = h1 - w * (0.55 if kind == "gothic" else 0.5)
            bx(w/2 + 0.14, 0.03, 0.09, h0 - 0.07, spring + 0.07, "trim")
            bx(w/2, 0.09, 0.09, h0, spring, mat)
            bx(0.035, 0.17, 0.03, h0, spring + w*0.25, "trim")
            tri(w/2 + 0.14, 0.12, spring + 0.07, h1 + 0.12, "trim")
            tri(w/2, 0.18, spring, h1, mat)
            return
        bx(w/2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w/2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w/2, 0.17, 0.03, (h0+h1)/2 - 0.035, (h0+h1)/2 + 0.035, "trim")
    s.win = win

def lathe(s, u, v, prof, mat="roof", seg=16):
    """Lathed dome profile [(radius, height), ...] (stage 5)."""
    cx, cy = s.T(u, v)
    for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
        s.B.g.cylinder(mat, [cx, h0, -cy], r0, h1 - h0, segments=seg, radius_top=r1)

def cross(s, u, v, h0, h1, three=False):
    s.box(u-0.07, u+0.07, v-0.07, v+0.07, h0, h1, "trim")
    s.box(u-0.42, u+0.42, v-0.06, v+0.06, h1-0.55, h1-0.4, "trim")
    if three:
        s.box(u-0.28, u+0.28, v-0.06, v+0.06, h1-0.22, h1-0.1, "trim")
        s.box(u-0.3, u+0.3, v-0.06, v+0.06, h0+0.18, h0+0.3, "trim")

def quad_uv(s, pts, mat):
    s.B.g.quad(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def tri_uv(s, pts, mat):
    s.B.g.triangle(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-1.2, 0))
    # Stage 5: house cube inside massive saltery foundation walls with open
    # courtyard void (was solid plinth); vermillion only on door/trim,
    # glazing uses roof mat, foundation stone uses roof mat.
    seg_walls(s, -7.9, 7.9, -7.3, 7.3, -1.5, 1.2, mat="roof")     # foundation walls
    s.band(-7.9, 7.9, -7.3, 7.3, 1.05, 1.3, mat='trim', off=0.1)  # coping
    s.box(3.8, 7.7, -7.1, 7.1, 0.95, 1.18, "trim")                # courtyard floor
    seg_walls(s, -6.2, 3.8, -5.2, 4.8, 1.2, 7.0)                  # house cube
    s.roof_gable(-6.2, 3.8, -5.2, 4.8, 7.0, 10.2, axis='u', over=0.4)
    for seg in (((-6.2,4.8),(3.8,4.8)), ((3.8,-5.2),(-6.2,-5.2))):
        for t in (0.16, 0.38, 0.62, 0.84):
            s.win(seg, t, 1.0, 2.3, 4.1, mat="roof")
            s.win(seg, t, 1.0, 5.2, 6.7, mat="roof")
    # Glass sun porch facing courtyard (east wall of house).
    for t in (0.25, 0.5, 0.75):
        s.win(((3.8,-5.2),(3.8,4.8)), t, 1.7, 2.0, 4.4, mat="roof")
    s.win(((-6.2,4.8),(-6.2,-5.2)), 0.5, 1.0, 2.3, 4.1, mat="roof")
    # Three off-centre dormers with overhangs on the front slope.
    s.dormer(-4.6, 3.1, 'N', 7.5, w=1.35, h=1.35)
    s.dormer(-0.4, 3.1, 'N', 7.5, w=1.35, h=1.35)
    s.dormer(2.6, 3.1, 'N', 7.5, w=1.35, h=1.35)
    # Great vermillion door in foundation front wall + house door.
    s.win(((-7.9,7.3),(7.9,7.3)), 0.42, 1.6, -1.3, 1.05, 'door', mat="accent")
    s.win(((-6.2,4.8),(3.8,4.8)), 0.5, 1.25, 1.3, 3.9, 'door', mat="accent")
    s.chimney(-4.8, -0.2, 9.2, 11.0)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.9.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
