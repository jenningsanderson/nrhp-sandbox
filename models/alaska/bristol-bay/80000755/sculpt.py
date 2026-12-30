#!/usr/bin/env python3
"""Elevation of Holy Cross Church, South Naknek (80000755). Evidence
read/seen: nomination Section 7 (thematic p.28) + Photos p.1. Modest
church soon after 1900, dimensions of the pre-enlargement Naknek church;
main chamber with three window sets each side, finished entry vestibule
west, neatly painted white, two roofs shingled in red, bell rack with two
bells along south wall of vestibule, modest crosses near east and west
ends of higher ridge. Assumptive match: nearest footprint 12.7 m, irregular
outline; model to photo proportions inside it. Sculpt origin = footprint
ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "80000755"; NAME = "Elevation of Holy Cross Church"
GERS = "79e9a97d-b401-4a10-94f3-b1589e91eab7"
ANG = 123.6; EAVE = 3.3; TOTAL = 5.8
WALL = [0.96, 0.95, 0.91, 1]; ROOF = [0.42, 0.15, 0.11, 1]  # white walls, red roofs (text)
ACCENT = [0.2, 0.18, 0.16, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.0047774, 58.714996533333334)
WKB = "01030000000100000007000000217aaddf27a063c03993db9b845b4d40137c783b27a063c0ab54f597825b4d4073fd16f825a063c03937b753845b4d40c81ddbd726a063c002188513875b4d4060d1089127a063c0d9565815865b4d4019af795527a063c09eb47059855b4d40217aaddf27a063c03993db9b845b4d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '79e9a97d-b401-4a10-94f3-b1589e91eab7', 'version': 1, 'outline': [[-157.004867, 58.714984], [-157.004789, 58.714923], [-157.004635, 58.714976], [-157.004742, 58.71506], [-157.00483, 58.715029], [-157.004802, 58.715007], [-157.004867, 58.714984]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls

def proud_windows(s):
    # stage 5: rect/door openings as shallow proud boxes offset outward -
    # flat polys were diagonal-clipped by centroid-sorted (painter) renderers
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        vert = abs(du) < abs(dv)
        # outward normal in uv, pointing away from model centre
        nu, nv = (dv, -du) if (dv * cu - du * cv) > 0 else (-dv, du)
        L = (nu * nu + nv * nv) ** 0.5 or 1; nu, nv = nu / L, nv / L
        def bx(half_w, off, half_d, a, b, m):
            ou, ov = cu + nu * off, cv + nv * off
            if vert: s.box(ou - half_d, ou + half_d, ov - half_w, ov + half_w, a, b, m)
            else: s.box(ou - half_w, ou + half_w, ov - half_d, ov + half_d, a, b, m)
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.09, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.17, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win

def cross(s, u, v, h0, h1, w=0.09):
    s.box(u - w / 2, u + w / 2, v - w / 2, v + w / 2, h0, h1, "trim")
    s.box(u - 0.32, u + 0.32, v - w / 2, v + w / 2, h1 - 0.42, h1 - 0.42 + w, "trim")
    s.box(u - 0.22, u + 0.22, v - w / 2, v + w / 2, h0 + 0.28, h0 + 0.28 + w, "trim")


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # Massing: main chamber + finished west vestibule, both gabled (photo)
    # stage 5: longer, narrower chamber, lower pitches (photo proportions)
    s.walls(-2.6, 5.0, -2.45, 2.45, 0, EAVE)
    s.roof_gable(-2.6, 5.0, -2.45, 2.45, EAVE, 4.95, axis="u", over=0.35)
    s.walls(-5.6, -2.6, -1.45, 1.45, 0, 2.55)             # stepped-down vestibule
    s.roof_gable(-5.6, -2.6, -1.45, 1.45, 2.55, 3.55, axis="u", over=0.3)
    # === stage 2: openings/features ===
    south = ((-2.6, -2.45), (5.0, -2.45))
    for t in (0.22, 0.5, 0.78):                           # three tall sashes (text/photo)
        s.win(south, t, 0.8, 1.1, 2.85)
    north = ((5.0, 2.45), (-2.6, 2.45))
    for t in (0.22, 0.5, 0.78):
        s.win(north, t, 0.8, 1.1, 2.85)
    s.win(((-5.6, 1.45), (-5.6, -1.45)), 0.5, 0.95, 0.2, 2.25, "rect", mat="trim")  # single light door (photo)
    s.steps(((-5.6, 1.45), (-5.6, -1.45)), 0.5, w=1.4, top=0.3, n=3)
    s.win(((-5.6, -1.45), (-2.6, -1.45)), 0.55, 0.7, 1.15, 2.1)  # vestibule side window
    s.win(((-2.6, 1.45), (-5.6, 1.45)), 0.45, 0.7, 1.15, 2.1)
    # === stage 3: materials/refinement ===
    s.band(-2.6, 5.0, -2.45, 2.45, 0, 0.3, mat="trim", off=0.05)
    cross(s, -2.2, 0, 4.9, 5.8)                           # crosses near ridge ends
    cross(s, 4.6, 0, 4.9, 5.8)
    for du in (-0.7, 0.7):                                # small two-bell rack S of vestibule
        s.box(-4.1 + du - 0.07, -4.1 + du + 0.07, -2.92, -2.78, 0, 2.1, "accent")
    s.box(-4.9, -3.3, -2.92, -2.78, 2.02, 2.16, "accent")
    s.box(-4.9, -3.3, -3.05, -2.65, 0, 0.12, "trim")      # rack platform
    for du in (-0.35, 0.35):
        s.cone(-4.1 + du, -2.85, 0.22, 1.35, 1.95, "accent", seg=10)  # two bells
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 m / ridge cross 6.6 m from Photo p.1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; assumptive match, footprint wrong-shape"}))
