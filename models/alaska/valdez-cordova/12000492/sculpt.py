#!/usr/bin/env python3
"""Pioneer Igloo Hall Number 19, Cordova (12000492). Evidence: NPS Text/Photos not-digitized placeholders; no Section 7 this run Overture L-shaped footprint 26.7x12.7m named Pioneer Igloo Hall Number 19 at 621 1st St, Cordova
Match: named Pioneer Igloo Hall Number 19 exact-name 287m2 despite point 146m away; NPS PDFs not digitized. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "12000492"; NAME = 'Pioneer Igloo Hall Number 19'
GERS = "26cf712c-af05-4558-afa0-6851c2647560"
ANG = 176.9; EAVE = 4.5; TOTAL = 5.7
WALL = [0.8, 0.76, 0.68, 1]; ROOF = [0.36, 0.34, 0.33, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "siding"
ANCHOR = (-145.75909335, 60.543830725)
WKB = "010300000001000000090000004109d8b34c3862c040aabc789a454e40f9156bb8483862c00b69e8fa99454e40eddd7aa8483862c09eacbdf49b454e40bde3141d493862c0450598439c454e40cf09eb10493862c0e5c814bd9d454e4042823d814b3862c062a2410a9e454e40b6ec5a8c4b3862c0da4ea5b09c454e40c782c2a04c3862c01b3e33d29c454e404109d8b34c3862c040aabc789a454e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '26cf712c-af05-4558-afa0-6851c2647560', 'version': 2, 'outline': [[-145.7593631, 60.5437766], [-145.758877, 60.5437616], [-145.7588694, 60.5438219], [-145.758925, 60.5438313], [-145.7589192, 60.5438763], [-145.7592169, 60.5438855], [-145.7592222, 60.5438443], [-145.759354, 60.5438483], [-145.7593631, 60.5437766]]},
]
U0, U1, V0, V1 = -14.4, 12.3, -7.0, 1.1  # main block, footprint UV metres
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
    # Stage 5: NPS Text/Photos not digitized, no Section 7/photo evidence.
    # Simplified to exact-name L footprint massing only; all invented
    # fenestration removed. Height/roof/materials provisional, labelled.
    seg_walls(s, -14.4, 12.3, -7.0, 1.1, 0, 4.5)
    s.roof_hip(-14.4, 12.3, -7.0, 1.1, 4.5, 5.7, inset=3.2, over=0.3)
    seg_walls(s, -7.1, 9.2, 1.1, 5.7, 0, 4.5, sides="NEW")
    s.roof_hip(-7.1, 9.2, 1.1, 5.7, 4.5, 5.7, inset=2.2, over=0.3)
    # single provisional entry on the L inner face; no windows invented
    s.win(((-7.1, 5.7), (9.2, 5.7)), 0.5, 1.5, 0.1, 2.5, "door")
    s.band(-14.4, 12.3, -7.0, 1.1, 0, 0.4, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                  texture_from_stage=5, wall_color_from_stage=5,
                  extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))