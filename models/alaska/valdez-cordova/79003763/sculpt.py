#!/usr/bin/env python3
"""Chitina Tin Shop, Chitina (79003763). Evidence: 'tall 2 story (17 x 33 ft) narrow false front frame building, rough cut siding; extended 15 ft back, galvanized metal roof' 'first floor workshop 12ft ceiling, upstairs living quarters'; large front windows/doors Photo: narrow false-front two-story shop, big ground windows, diagonal-board door, sagging side wall
Match: 247m2 Uncle Toms Tavern footprint merges tin shop+neighbors; documented 17x48ft shop modeled inside footprint, identity assumptive. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "79003763"; NAME = 'Chitina Tin Shop'
GERS = "d80cd0ff-4f2d-4e4d-8db1-3f407c82c4ab"
ANG = 175.5; EAVE = 7.0; TOTAL = 8.6
WALL = [0.55, 0.47, 0.38, 1]; ROOF = [0.52, 0.52, 0.5, 1]; ACCENT = [0.16, 0.15, 0.14, 1]; TEXTURE = "siding"
ANCHOR = (-144.44174403333332, 61.51678233333333)
WKB = "01030000000100000007000000da1ce736210e62c06e14596b28c24e406b943f29240e62c0c817a36428c24e4076b52627240e62c0ff7e8c1425c24e40fab083ef220e62c0bdbd101725c24e40305118ef220e62c065a6594524c24e401cde6234210e62c04d648b4924c24e40da1ce736210e62c06e14596b28c24e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'd80cd0ff-4f2d-4e4d-8db1-3f407c82c4ab', 'version': 1, 'outline': [[-144.4415545, 61.5168585], [-144.4419142, 61.5168577], [-144.4419132, 61.5167566], [-144.4417646, 61.5167569], [-144.4417644, 61.5167319], [-144.4415533, 61.5167324], [-144.4415545, 61.5168585]]},
]
U0, U1, V0, V1 = -2.6, 2.6, -7.3, 7.3  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls

def proud_windows(s):
    # stage 5: rect/door openings as shallow proud boxes offset outward -
    # flat polys were diagonal-clipped by centroid-sorted (painter) renderers
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind == "flatdoor":
            return orig(seg, t, w, h0, h1, "door", mat)
        if kind not in ("rect", "door"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        vert = abs(du) < abs(dv)
        nu, nv = (dv, -du) if (dv * cu - du * cv) > 0 else (-dv, du)
        L = (nu * nu + nv * nv) ** 0.5 or 1; nu, nv = nu / L, nv / L
        def bx(half_w, off, half_d, a, b, m):
            ou, ov = cu + nu * off, cv + nv * off
            if vert: s.box(ou - half_d, ou + half_d, ov - half_w, ov + half_w, a, b, m)
            else: s.box(ou - half_w, ou + half_w, ov - half_d, ov + half_d, a, b, m)
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win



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


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # Stage 5: documented 17x33 ft + 15 ft rear extension (5.2x14.6 m)
    # tall false-front kept; long sides blanked to photo evidence.
    seg_walls(s, -2.6, 2.6, -7.3, 7.3, 0, 7.0)
    s.roof_shed_v(-2.6, 2.6, -7.3, 7.3, 7.8, 7.0, over=0.25)  # galvanized metal
    s.box(-2.6, 2.6, 7.05, 7.45, 7.0, 8.6, "wall")             # false front
    front = ((-2.6, 7.3), (2.6, 7.3))
    s.win(front, 0.28, 1.5, 0.5, 2.0)                          # large front window, lower
    s.win(front, 0.28, 1.5, 2.15, 3.5)                         # large front window, upper (photo stacked)
    s.win(front, 0.74, 1.35, 0.1, 3.1, "door")                 # diagonal-board door
    for i in range(4):  # stepped diagonal brace across the door leaf
        u = 0.72 + i * 0.34
        s.box(u, u + 0.36, 7.48, 7.56, 0.45 + i * 0.55, 0.85 + i * 0.55, "trim")
    s.win(front, 0.5, 1.8, 4.7, 6.5)                           # upper front paired window
    side = ((-2.6, -7.3), (-2.6, 7.3))                         # photo side only, largely blank
    s.win(side, 0.88, 0.7, 4.9, 6.1)                           # small upper window near front
    s.win(side, 0.14, 0.6, 1.2, 2.3)                           # small lower rear window
    s.cyl(1.6, 3.5, 0.09, 7.2, 9.3, mat="trim", seg=8)         # stove/safety pipe (photo/text)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                  texture_from_stage=5, wall_color_from_stage=5,
                  extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))