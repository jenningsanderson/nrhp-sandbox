#!/usr/bin/env python3
"""Mills House, Sitka (78000536). Evidence: 'full basement... two living floors, surmounted by a medium gabled roof with twin dormers front and back' 'one-story glass enclosed sun porch' across front; Palladian windows in attic dormers/gable ends; 8-over-1 double-hung windows, four per side wall per floor Photo: tall gabled house, glazed sun porch with columns above, dormer with Palladian window
Match: nearest pair: 95m2 at 5.4m chosen over 35m2 fragment at 1.8m; size fits two-living-floor house. Origin = footprint anchor.Stage 5 fix: modelled at documented 42.5x35 ft centred on too-small outline with half-basement and basement transom windows, glazed sun porch with pillars carried to roof, twin Palladian dormers front/back (arched centre lights), four windows per side per floor, dark glazing (was pale accent); proud openings, panelized walls, wall baseColorFactor; too-small kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "78000536"; NAME = 'Mills House'
GERS = "8dc59c66-0e5c-4498-8651-028dbb41b647"
ANG = 25.3; EAVE = 7.2; TOTAL = 9.9
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.36, 0.34, 0.33, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "siding"
ANCHOR = (-135.3381455, 57.05101953333334)
WKB = "01030000000100000007000000021e62cdd2ea60c061aaf46e87864c4017df066bd2ea60c074ed0be885864c40d415c7dcd0ea60c05b012ac187864c40ee06d15ad1ea60c00787cdb689864c40f6b75f99d2ea60c0d2037a3c88864c40c705b17dd2ea60c0143bbfcd87864c40021e62cdd2ea60c061aaf46e87864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '8dc59c66-0e5c-4498-8651-028dbb41b647', 'version': 3, 'outline': [[-135.3382327, 57.0510081], [-135.3381858, 57.0509615], [-135.3379959, 57.0510179], [-135.338056, 57.0510777], [-135.3382079, 57.0510326], [-135.3381947, 57.0510194], [-135.3382327, 57.0510081]]},
]
U0, U1, V0, V1 = -4.9, 7.8, -4.4, 3.2  # main block, footprint UV metres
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(1.45, -0.6))
    # Stage 5: documented 42.5x35 ft (13.0x10.7 m) plan centred on the
    # too-small outline, half-basement with transom windows, Palladian
    # twin dormers front/back, pillars carried to roof.
    seg_walls(s, -5.05, 7.95, -5.95, 4.75, -1.2, 0.9, mat="accent")  # half-basement
    seg_walls(s, -5.05, 7.95, -5.95, 4.75, 0.9, 7.2)
    s.roof_gable(-5.05, 7.95, -5.95, 4.75, 7.2, 9.9, axis='u', over=0.4)
    for seg in (((-5.05,4.75),(7.95,4.75)), ((7.95,-5.95),(-5.05,-5.95))):
        for t in (0.14, 0.38, 0.62, 0.86):
            s.win(seg, t, 1.1, -0.55, 0.45)                       # basement transoms
            s.win(seg, t, 1.05, 1.9, 3.8)
            s.win(seg, t, 1.05, 5.0, 6.8)
    for seg in (((7.95,-5.95),(7.95,4.75)), ((-5.05,4.75),(-5.05,-5.95))):
        for t in (0.16, 0.39, 0.61, 0.84):                        # 4/side/floor
            s.win(seg, t, 1.0, 1.9, 3.8)
            s.win(seg, t, 1.0, 5.0, 6.8)
    # Glazed sun porch across front; pillars continue to main roof.
    seg_walls(s, -5.05, 7.95, 4.75, 6.6, 0.9, 3.9, sides="NEW")
    for t in (0.12, 0.31, 0.5, 0.69, 0.88):
        s.win(((-5.05,6.6),(7.95,6.6)), t, 1.6, 1.3, 3.6)
    s.box(-5.05, 7.95, 4.75, 6.75, 3.9, 4.15, 'trim')             # porch roof
    for u in (-4.6, -1.5, 1.45, 4.4, 7.5):
        s.column(u, 6.45, 4.15, 7.15, r=0.13)                     # pillars to roof
    s.box(-5.05, 7.95, 6.3, 6.75, 7.0, 7.25, 'trim')
    # Twin Palladian dormers front/back: arched centre + side lights.
    s.dormer(1.45, 3.2, 'N', 7.7, w=2.3, h=1.7)
    s.dormer(1.45, -4.4, 'S', 7.7, w=2.3, h=1.7)
    s.win(((0.3,3.2),(2.6,3.2)), 0.5, 1.1, 7.85, 9.35, 'arch')
    s.win(((0.3,-4.4),(2.6,-4.4)), 0.5, 1.1, 7.85, 9.35, 'arch')
    s.win(((-5.05,4.75),(7.95,4.75)), 0.5, 1.2, 0.95, 3.5, 'door')
    s.chimney(5.5, -0.6, 8.8, 10.4)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 4.8.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-small"}))
