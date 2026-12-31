#!/usr/bin/env python3
"""Hanlon--Osbakken House, Sitka (92000404). Evidence: 'two-story gabled house... L plan... gabled roof extends over a porch'; 'right, a two story canted bay... square butt shingles side the canted bay' 'shiplap siding with vertical corner boards'; central door with transom, porch single post, scrolled brackets Photo: small gabled house, canted bay right, porch, dormer bay above, picket fence
Match: 85m2 house at 8.5m chosen; point-in-footprint 565m2 Pacific High School is neighboring merged block, explicitly rejected. Origin = footprint anchor.Stage 5 fix: canted two-storey bay made to project 1.5 m in shingled material with a window in each canted plane on both floors, porch with posts/scrolled brackets/balustrade/transom door, L-plan rear addition modelled, dark glazing (was pale accent); proud openings, panelized walls, wall baseColorFactor; unsure-match kept until identity verified. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "92000404"; NAME = 'Hanlon--Osbakken House'
GERS = "93870937-3758-4f09-99a5-bdb05044613e"
ANG = 104.6; EAVE = 5.6; TOTAL = 8.6
WALL = [0.78, 0.74, 0.66, 1]; ROOF = [0.38, 0.35, 0.32, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "siding"
ANCHOR = (-135.330858675, 57.0514867)
WKB = "01030000000100000005000000bfc0070a97ea60c0b2c7fabc98864c402769fe9896ea60c0d262df0495864c407845f0bf95ea60c01fe6817e95864c402aedc33096ea60c0ff4a9d3699864c40bfc0070a97ea60c0b2c7fabc98864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '93870937-3758-4f09-99a5-bdb05044613e', 'version': 3, 'outline': [[-135.3309374, 57.0515362], [-135.3308835, 57.0514227], [-135.33078, 57.0514372], [-135.3308338, 57.0515507], [-135.3309374, 57.0515362]]},
]
U0, U1, V0, V1 = -6.5, 6.5, -3.2, 3.2  # main block, footprint UV metres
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, 0))
    # Stage 5: canted two-storey bay projecting with window in each plane
    # both floors, porch brackets/balustrade/transom, L-plan rear addition.
    seg_walls(s, -6.5, 3.5, -3.2, 3.2, 0, 5.6)
    s.roof_gable(-6.5, 3.5, -3.2, 3.2, 5.6, 8.6, axis='u', over=0.4)
    seg_walls(s, 3.5, 6.5, -3.2, 0.6, 0, 5.0)                     # L rear addition
    s.roof_gable(3.5, 6.5, -3.2, 0.6, 5.0, 7.4, axis='v', over=0.35)
    # Canted bay, shingled (roof mat), projecting 1.5 m from front.
    bay = [(1.2, 3.2), (4.6, 3.2), (3.9, 4.7), (1.9, 4.7)]
    s.prism(bay, 0, 5.6, mat='roof', cap='roof')
    s.pyramid(2.9, 3.95, 1.95, 0.95, 5.6, 6.6, mat='roof')
    for (p, q) in ((bay[3], bay[2]), (bay[2], bay[1]), (bay[0], bay[3])):
        for (h0, h1) in ((1.1, 2.9), (3.9, 5.4)):
            s.win((p, q), 0.5, 0.95, h0, h1)
    for seg in (((-6.5,3.2),(1.2,3.2)), ((3.5,-3.2),(-6.5,-3.2))):
        for t in (0.25, 0.55, 0.85):
            s.win(seg, t, 1.0, 1.1, 2.9)
            s.win(seg, t, 1.0, 3.9, 5.4)
    s.win(((6.5,-3.2),(6.5,0.6)), 0.5, 1.0, 1.1, 2.9)
    s.win(((-6.5,3.2),(-6.5,-3.2)), 0.5, 1.0, 3.9, 5.4)
    # Porch left of bay: single post, scrolled brackets, balustrade.
    s.box(-6.5, 1.2, 3.2, 4.9, 0, 0.35, "accent")
    s.column(-6.1, 4.6, 0.35, 3.0, r=0.11)
    s.column(0.85, 4.6, 0.35, 3.0, r=0.11)
    s.box(-6.6, 1.3, 3.2, 5.05, 3.0, 3.25, "trim")
    s.roof_shed_v(-6.6, 1.3, 3.2, 5.05, 3.75, 3.25, over=0.15)
    s.brackets(((-6.3,4.75),(1.0,4.75)), 3.0, n=6)
    s.rail(((-6.3,4.75),(-3.6,4.75)), 0.35, 1.25, n=7)            # balustrade
    s.rail(((-1.6,4.75),(1.0,4.75)), 0.35, 1.25, n=7)
    s.win(((-6.5,3.2),(1.2,3.2)), 0.66, 1.15, 0.35, 2.85, 'door')  # transom door
    s.steps(((-3.6,4.9),(-1.6,4.9)), 0.5, w=1.8, top=0.35, n=2)
    s.dormer(2.9, 1.7, 'N', 6.3, w=1.7, h=1.35)
    s.chimney(-4.0, 0, 7.6, 9.2)
    s.band(-6.5, 6.5, -3.2, 3.2, 0, 0.5, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.1.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint unsure-match"}))
