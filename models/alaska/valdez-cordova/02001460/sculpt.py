#!/usr/bin/env python3
"""Copper River and Northwestern Railway Bunkhouse and Messhouse, Chitina (02001460). Evidence: 'messhouse one story hip roofed 26 x 30 ft with enclosed porch; bunkhouse larger, faces west, single-story rectangular... two rooms 23 x 25 ft' 'tongue and groove siding painted Kennecott red with white trim'; metal over cedar shake bunkhouse roof; board-and-batten foundation skirt; 4/4 and 6/6 sash, two brick chimneys Photo: red one-story hip/gable buildings by pond, white-trimmed windows
Match: 106m2 at 22m assumptive bunkhouse; messhouse second building not in this footprint, flagged. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "02001460"; NAME = 'Copper River and Northwestern Railway Bunkhouse and Messhouse'
GERS = "a8930c6c-57db-4d52-b897-80cfb540078d"
ANG = 176.5; EAVE = 3.2; TOTAL = 5.4
WALL = [0.58, 0.22, 0.16, 1]; ROOF = [0.45, 0.44, 0.42, 1]; ACCENT = [0.9, 0.89, 0.85, 1]; TEXTURE = "siding"
ANCHOR = (-144.435968425, 61.5153976)
WKB = "01030000000100000005000000ce28a787f20d62c06e5809ccf9c14e4039a8b349f40d62c0a43db901fac14e40ebdc5960f40d62c06a17d34cf7c14e40660d839ef20d62c034322317f7c14e40ce28a787f20d62c06e5809ccf9c14e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'a8930c6c-57db-4d52-b897-80cfb540078d', 'version': 1, 'outline': [[-144.4358557, 61.5154357], [-144.4360703, 61.5154421], [-144.4360811, 61.5153595], [-144.4358666, 61.5153531], [-144.4358557, 61.5154357]]},
]
U0, U1, V0, V1 = -5.7, 5.7, -4.6, 4.6  # main block, footprint UV metres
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
    # Stage 5: bunkhouse as documented, not messhouse hip form. Two rooms
    # end to end: south 20x25 ft (6.1x7.6 m) + north 23x25 ft (7.0x7.6 m),
    # 13.1 m long; messhouse is the second, unmodelled building (flagged).
    seg_walls(s, -6.55, 6.55, -3.8, 3.8, 0, 3.2)
    s.roof_gable(-6.55, 6.55, -3.8, 3.8, 3.2, 5.4, axis="u", over=0.35)  # grey metal over shake
    # enclosed porch 4x14 ft (1.2x4.3 m) on front of south room
    seg_walls(s, -5.6, -1.3, 3.8, 5.0, 0, 2.6)
    s.roof_shed_v(-5.6, -1.3, 3.8, 5.0, 3.0, 2.6, over=0.2)
    s.win(((-5.6, 5.0), (-1.3, 5.0)), 0.5, 0.95, 0.1, 2.2, "door")   # porch entry, no window overlap
    s.win(((2.0, 3.8), (6.55, 3.8)), 0.55, 0.95, 0.1, 2.2, "door")  # north room direct entry
    # documented counts only: six 4/4 sash (south room) + eight 6/6 (north)
    front_s = ((-6.55, 3.8), (-0.45, 3.8)); back_s = ((-0.45, -3.8), (-6.55, -3.8))
    for t in (0.12, 0.88): s.win(front_s, t, 0.8, 1.1, 2.5)  # flanking porch
    for t in (0.3, 0.7): s.win(back_s, t, 0.8, 1.1, 2.5)
    for t in (0.3, 0.7): s.win(((-6.55, 3.8), (-6.55, -3.8)), t, 0.8, 1.1, 2.5)
    front_n = ((-0.45, 3.8), (6.55, 3.8)); back_n = ((6.55, -3.8), (-0.45, -3.8))
    for t in (0.16, 0.82): s.win(front_n, t, 0.85, 1.1, 2.55)  # door between, no overlap
    # third north front sash in the porch-side bay, clear of the door
    s.win(front_n, 0.36, 0.85, 1.1, 2.55)
    for t in (0.2, 0.5, 0.8): s.win(back_n, t, 0.85, 1.1, 2.55)
    for t in (0.3, 0.7): s.win(((6.55, -3.8), (6.55, 3.8)), t, 0.85, 1.1, 2.55)
    s.chimney(-3.5, 0, 4.4, 6.0); s.chimney(3.0, 0, 4.4, 6.0)  # one brick chimney per room
    s.band(-6.55, 6.55, -3.8, 3.8, 0, 0.6, mat="wall", off=0.06)  # red board-and-batten skirt
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                  texture_from_stage=5, wall_color_from_stage=5,
                  extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))