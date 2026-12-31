#!/usr/bin/env python3
"""Sheldon Jackson School, Sitka (72000193). Evidence: 'historic district includes seventeen contributing buildings'; core 'six Craftsmen-style two-story' buildings 'protruding roof brackets, projecting balconies and porches, recessed entries, and wood shingle siding'; 'steep pitch jerkinhead gable roof... louvered-triangular dormers' Photos: shingle-sided two-story Craftsman halls, steep roofs, dormers, multi-pane double-hung windows (Tillie Paul Manor view)
Match: point in Whitmore Hall footprint (473m2); Sheldon Jackson is a 17-contributing-building district, Whitmore modeled, rest flagged. Origin = footprint anchor.Stage 5 fix: remodelled at 114x31 ft with central recessed porch/entry (recess panel, timber columns, pediment gable, steps), north-centre enclosed bay above porch, triangular louvered dormers on east/west ends replacing gabled boxes, eave brackets, dark glazing (was pale accent); proud openings, panelized walls, wall baseColorFactor; one-of-several kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "72000193"; NAME = 'Sheldon Jackson School'
GERS = "cdddb33d-89ec-4eb7-9c6f-c2390519922a"
ANG = 154.3; EAVE = 6.8; TOTAL = 10.0
WALL = [0.45, 0.36, 0.28, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "shingle"
ANCHOR = (-135.32257927999999, 57.051181889999995)
WKB = "0103000000010000000b000000843b61d354ea60c0c80e852a90864c40aba9769755ea60c0a0c959338d864c40e2cee04a51ea60c07fa9faf087864c4086c0368750ea60c0e9afa1e58a864c402a08799851ea60c04d897f338c864c40ad17433951ea60c0f351eba28d864c404df564fe51ea60c064d982948e864c4089f60c3c52ea60c0b2906fa58d864c40cae2fe2353ea60c03483f8c08e864c407612b64453ea60c06a824d428e864c40843b61d354ea60c0c80e852a90864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'cdddb33d-89ec-4eb7-9c6f-c2390519922a', 'version': 2, 'outline': [[-135.3228547, 57.0512746], [-135.3229482, 57.0511841], [-135.3224234, 57.0510236], [-135.3223301, 57.0511138], [-135.3224604, 57.0511536], [-135.322415, 57.0511974], [-135.322509, 57.0512262], [-135.3225384, 57.0511977], [-135.322649, 57.0512315], [-135.3226646, 57.0512164], [-135.3228547, 57.0512746]]},
]
U0, U1, V0, V1 = -19.5, 16.5, -11.0, -0.2  # main block, footprint UV metres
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, -5.5))
    # Stage 5: 114x31 ft hall, central recessed porch/entry, north-centre
    # bay over porch, triangular louvered east/west dormers. One of several
    # district buildings (Whitmore Hall only).
    seg_walls(s, -17.4, 17.4, -10.2, -0.75, 0, 6.8)
    s.roof_hip(-17.4, 17.4, -10.2, -0.75, 6.8, 10.0, 2.4, over=0.45)
    for seg in (((-17.4,-0.75),(17.4,-0.75)), ((17.4,-10.2),(-17.4,-10.2))):
        for i in range(10):
            t = 0.06 + i * 0.098
            if seg[0][1] > -1 and abs(t - 0.5) < 0.07: continue   # porch bay
            s.win(seg, t, 1.05, 1.2, 3.1)
            s.win(seg, t, 1.05, 4.3, 6.1)
    for seg in (((17.4,-10.2),(17.4,-0.75)), ((-17.4,-0.75),(-17.4,-10.2))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.0, 1.2, 3.1); s.win(seg, t, 1.0, 4.3, 6.1)
    # Central recessed porch: dark recess panel, timber columns, pediment.
    s.box(-2.6, 2.6, -0.95, -0.7, 0, 3.5, "accent")
    s.win(((-2.6,-0.72),(2.6,-0.72)), 0.5, 1.6, 0.1, 2.9, 'door')
    for u in (-2.4, -0.8, 0.8, 2.4):
        s.column(u, 1.35, 0, 3.5, r=0.16, mat="accent")
    s.box(-2.9, 2.9, -0.75, 1.7, 3.5, 3.8, "trim")
    s.roof_gable(-2.9, 2.9, -0.75, 1.7, 3.8, 5.1, axis='v', over=0.25)
    s.steps(((-2.6,1.7),(2.6,1.7)), 0.5, w=3.2, top=0.55, n=3)
    # North-centre enclosed bay above porch.
    seg_walls(s, -2.6, 2.6, -0.75, 1.5, 5.1, 6.8, sides="NEW")
    s.win(((-2.6,1.5),(2.6,1.5)), 0.5, 1.6, 5.35, 6.55)
    # Triangular louvered dormers on east/west roof ends.
    for sgn in (-1, 1):
        u = sgn * 15.6
        tri_uv(s, [(u,-7.6,7.0),(u,-3.4,7.0),(u,-5.5,9.3)], "wall")
        for k in range(4):
            h = 7.35 + k * 0.42; half = 1.85 - k * 0.4
            s.box(u-0.09, u+0.09, -5.5-half, -5.5+half, h, h+0.16, "trim")
    s.brackets(((-17.4,-0.3),(17.4,-0.3)), 6.8, n=17)             # roof brackets
    s.brackets(((17.4,-10.65),(-17.4,-10.65)), 6.8, n=17)
    s.chimney(-12, -5.5, 8.8, 10.8)
    s.band(-17.4, 17.4, -10.2, -0.75, 0, 0.6, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 10.6.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint one-of-several"}))
