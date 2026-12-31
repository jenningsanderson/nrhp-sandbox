#!/usr/bin/env python3
"""See House, Sitka (78000537). Evidence: 'almost irregular rectangle, with bays jutting out'; 'appearance of a Gothic mansion, lightened by large windows' 'roof... series of broken line forms, hips at east and west ends, and a gable facing the (south) front'; shingle siding, heavy window frames Photo: dark shingled 2.5-story house, front gable, bay windows, stone foundation, white-trimmed windows
Match: named See House 279m2 at 37m chosen; point-in-footprint 652m2 Betty Eliason Child Care is the neighboring building, explicitly rejected. Origin = footprint anchor.Stage 5 fix: front elevation rebuilt: projecting front gable block taller than main hip, two-storey bay windows with large white-trimmed glazing on gable face and main front, broken-line hip/gable roof, stone foundation (accent = stone, glazing roof mat); proud openings, panelized walls, wall baseColorFactor (dark shingle). PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "78000537"; NAME = 'See House'
GERS = "6b17d76a-a64e-4bff-8996-86d2dea1c760"
ANG = 105.7; EAVE = 6.8; TOTAL = 10.3
WALL = [0.38, 0.32, 0.27, 1]; ROOF = [0.3, 0.29, 0.28, 1]; ACCENT = [0.45, 0.43, 0.4, 1]; TEXTURE = "shingle"  # stone
ANCHOR = (-135.32833924615386, 57.051801999999995)
WKB = "0103000000010000000e000000200a664c81ea60c0fe7bf0daa5864c405251ab9e82ea60c0161ae31ea6864c40b7baf7cb82ea60c0cbea67fba1864c40edfe678382ea60c054724eeca1864c401487229382ea60c0842a357ba0864c40a801de5d82ea60c08a2f2471a0864c40706a566c82ea60c01419671d9f864c4070253b3682ea60c0855e7f129f864c4068469ad380ea60c01ac231cb9e864c40328ffcc180ea60c066b56565a0864c40200d028680ea60c0ae7bd058a0864c4056968d7380ea60c06ce22e0ca2864c407336d37381ea60c0e3885a3fa2864c40200a664c81ea60c0fe7bf0daa5864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '6b17d76a-a64e-4bff-8996-86d2dea1c760', 'version': 2, 'outline': [[-135.3282835, 57.0519365], [-135.3284448, 57.0519446], [-135.3284664, 57.0518183], [-135.3284318, 57.0518165], [-135.3284393, 57.0517725], [-135.3284139, 57.0517713], [-135.3284208, 57.0517308], [-135.328395, 57.0517295], [-135.3282259, 57.051721], [-135.3282175, 57.0517699], [-135.3281889, 57.0517684], [-135.3281801, 57.0518203], [-135.3283023, 57.0518264], [-135.3282835, 57.0519365]]},
]
U0, U1, V0, V1 = -13.4, 6.8, -6.9, 6.1  # main block, footprint UV metres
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-2.0, 1.0))
    # Stage 5: front gable + two-storey bay-window facade rebuilt from
    # photo; broken-line hip/gable roof; stone base. Accent = stone,
    # glazing uses roof mat, white trim reads against dark shingle.
    seg_walls(s, -13.4, 6.8, -6.9, 3.5, 0, 6.4)
    s.roof_hip(-13.4, 6.8, -6.9, 3.5, 6.4, 9.4, 4.6, over=0.4)
    seg_walls(s, -1.0, 5.0, 3.5, 9.6, 0, 6.8)                     # front gable block
    s.roof_gable(-1.0, 5.0, 3.5, 9.6, 6.8, 10.3, axis='v', over=0.4)
    s.box(-13.6, 7.0, -7.1, 3.7, -0.8, 0.15, 'accent')            # stone foundation
    s.box(-1.2, 5.2, 3.5, 10.8, -0.8, 0.15, 'accent')
    # Two-storey bay on front gable face, large white-trimmed windows.
    seg_walls(s, 0.2, 3.8, 9.6, 10.6, 0, 6.4)
    s.roof_hip(0.2, 3.8, 9.6, 10.6, 6.4, 7.5, 1.1, over=0.25)
    for (h0, h1) in ((0.9, 3.1), (3.9, 6.1)):
        s.win(((0.2,10.6),(3.8,10.6)), 0.5, 2.5, h0, h1, mat="roof")
        s.win(((3.8,9.6),(3.8,10.6)), 0.5, 0.75, h0, h1, mat="roof")
        s.win(((0.2,10.6),(0.2,9.6)), 0.5, 0.75, h0, h1, mat="roof")
    # Second two-storey bay on main front.
    seg_walls(s, -9.5, -5.5, 3.5, 4.5, 0, 6.0)
    s.roof_hip(-9.5, -5.5, 3.5, 4.5, 6.0, 7.0, 1.2, over=0.25)
    for (h0, h1) in ((0.9, 3.0), (3.8, 5.8)):
        s.win(((-9.5,4.5),(-5.5,4.5)), 0.5, 2.6, h0, h1, mat="roof")
    s.win(((-1.0,9.6),(5.0,9.6)), 0.12, 1.2, 0.1, 2.8, 'door', mat="roof")
    s.win(((2.0,9.6),(2.0,9.6)), 0.5, 1.0, 7.4, 9.2, mat="roof") if False else None
    s.win(((-1.0,9.6),(5.0,9.6)), 0.5, 1.1, 7.3, 9.1, mat="roof")  # gable light
    for seg in (((-13.4,3.5),(-1.0,3.5)), ((6.8,-6.9),(-13.4,-6.9))):
        for t in (0.18, 0.42, 0.66, 0.9):
            s.win(seg, t, 1.15, 1.1, 3.1, mat="roof")
            s.win(seg, t, 1.15, 4.2, 6.0, mat="roof")
    for seg in (((6.8,-6.9),(6.8,3.5)), ((-13.4,3.5),(-13.4,-6.9))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.15, 1.1, 3.1, mat="roof")
            s.win(seg, t, 1.15, 4.2, 6.0, mat="roof")
    s.band(-1.0, 5.0, 3.5, 9.6, 6.35, 6.8, mat='trim', off=0.1)
    s.chimney(-10, -1.5, 8.2, 10.4)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 8.3.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint none"}))
