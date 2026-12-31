#!/usr/bin/env python3
"""US Coast Guard and Geodetic Survey Seismological and Geomagnetic House, Sitka (86003234). Evidence: 'two-story rectangular wood frame... gambrel-roofed cottage... approximately 36 by 26 feet... white with brown trim' 'covered front porch 7 by 8 feet... seven straight wood steps'; shed dormer east, pediment gable west Photo: white gambrel-end house, dark roof band, regular windows
Match: named U.S. Coast and Geodetic Survey House 117m2 at 31m chosen; nearer 213m2 is Murray Apartments (separate district). Origin = footprint anchor.Stage 5 fix: true gambrel roof profile built (steep lower slope to break, shallow upper slope to ridge, gambrel end walls) replacing steep gable, with long shed dormer, apron eaves, covered porch and steps, per-elevation window counts rechecked; proud openings, panelized walls, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "86003234"; NAME = 'US Coast Guard and Geodetic Survey Seismological and Geomagnetic House'
GERS = "9b82be41-78e2-40e9-96c1-cf5512fc8d85"
ANG = 89.3; EAVE = 5.0; TOTAL = 8.6
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.34, 0.3, 0.27, 1]; ACCENT = [0.36, 0.26, 0.18, 1]; TEXTURE = "siding"
ANCHOR = (-135.33610167, 57.05057596)
WKB = "0103000000010000000b000000c1012d5dc1ea60c0518ab1a778864c401dce5724c1ea60c07061dd7877864c40622d3e05c0ea60c02ee2e07778864c40f4ad6aa4c0ea60c08b3acec87b864c40440e5bc4c1ea60c038faf3c87a864c40e4a9fd8cc1ea60c0928daca179864c40c7a75bd1c1ea60c0b6ab466579864c4038ed73c6c1ea60c09808652b79864c4058422dbcc1ea60c039a407f478864c4038bf61a2c1ea60c0e0e8746a78864c40c1012d5dc1ea60c0518ab1a778864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '9b82be41-78e2-40e9-96c1-cf5512fc8d85', 'version': 1, 'outline': [[-135.336104, 57.0505571], [-135.3360769, 57.050521], [-135.33594, 57.0505514], [-135.3360159, 57.0506526], [-135.3361532, 57.0506221], [-135.3361268, 57.0505869], [-135.3361594, 57.0505797], [-135.3361542, 57.0505728], [-135.3361493, 57.0505662], [-135.336137, 57.0505498], [-135.336104, 57.0505571]]},
]
U0, U1, V0, V1 = -5.5, 5.5, -4.0, 4.0  # main block, footprint UV metres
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
    # Stage 5: true gambrel profile (steep lower slope, shallow upper)
    # with shed dormer, apron eaves, pediment gable end.
    seg_walls(s, -5.5, 5.5, -4.0, 4.0, 0, 5.0)
    # Gambrel roof: eave v=+-4.35 h5.0, break v=+-2.55 h7.35, ridge h8.6.
    prof = [(4.35, 5.0), (2.55, 7.35), (0.0, 8.6)]
    for sgn in (1, -1):
        for (v0, h0), (v1, h1) in zip(prof, prof[1:]):
            for i in range(4):
                a, b = -5.85 + i * 2.925, -5.85 + (i + 1) * 2.925
                quad_uv(s, [(a, sgn*v0, h0), (b, sgn*v0, h0),
                            (b, sgn*v1, h1), (a, sgn*v1, h1)], "roof")
        # Apron eave strip below gambrel break line.
        quad_uv(s, [(-5.85, sgn*4.95, 4.72), (5.85, sgn*4.95, 4.72),
                    (5.85, sgn*4.35, 5.0), (-5.85, sgn*4.35, 5.0)], "roof")
    for u in (-5.5, 5.5):                                         # gambrel end walls
        pts = [(-4.0, 5.0), (-2.55, 7.35), (0.0, 8.6), (2.55, 7.35), (4.0, 5.0)]
        for (v0, h0), (v1, h1) in zip(pts, pts[1:]):
            tri_uv(s, [(u, v0, h0), (u, v1, h1), (u, 0.0, 5.0)], "wall")
    for seg in (((-5.5,4.0),(5.5,4.0)), ((5.5,-4.0),(-5.5,-4.0))):
        for t in (0.16, 0.38, 0.62, 0.84):
            s.win(seg, t, 0.95, 1.2, 2.9)
            s.win(seg, t, 0.95, 3.7, 5.0)
    for seg in (((5.5,-4.0),(5.5,4.0)), ((-5.5,4.0),(-5.5,-4.0))):
        for t in (0.28, 0.72):
            s.win(seg, t, 0.95, 1.2, 2.9)
        s.win(seg, 0.5, 0.9, 5.6, 7.1)                            # gambrel-end light
    # Long shed dormer on front gambrel slope.
    seg_walls(s, -2.6, 2.6, 2.3, 3.7, 5.8, 7.25, sides="NEW")
    s.roof_shed_v(-2.6, 2.6, 2.3, 3.7, 7.7, 7.25, over=0.2)
    for t in (0.22, 0.5, 0.78):
        s.win(((-2.6,3.7),(2.6,3.7)), t, 1.0, 6.0, 7.1)
    # Covered front porch 7x8 ft, seven steps.
    s.box(-1.2, 1.2, 4.0, 6.2, 0, 0.65, "accent")
    for u in (-1.05, 1.05):
        s.column(u, 5.95, 0.65, 3.15, r=0.11)
    s.roof_shed_v(-1.35, 1.35, 4.0, 6.35, 3.55, 3.15, over=0.15)
    s.win(((-5.5,4.0),(5.5,4.0)), 0.5, 1.1, 0.65, 3.0, 'door')
    s.steps(((-1.2,6.2),(1.2,6.2)), 0.5, w=1.7, top=0.65, n=5)
    s.chimney(4.0, 0, 7.8, 9.3)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 8.4.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint none"}))
