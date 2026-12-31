#!/usr/bin/env python3
"""St. Nicholas Chapel, Nondalton (80000751). Evidence read/seen:
nomination Section 7 (thematic pp.16-17) + Photos p.1. Rectangular
37x25 ft (11.3x7.6 m), truncated octagonal altar extension east, 10x12 ft
vestibule west, low-angle gable roof with three-sided truncated pyramid
over altar, two ridge crosses, whole building sheathed in corrugated metal
(photo: galvanized walls/roof, white-trimmed windows, open bell frame on
west roof). Overture footprint (15.7x13.7 m) is far wider than the church;
model built to nomination dimensions centred in it, flagged too-big.
Sculpt origin = footprint ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "80000751"; NAME = "St. Nicholas Chapel"
GERS = "356541c7-7aa4-4de8-a74d-5a60a019337a"
ANG = -23.8; EAVE = 3.4; TOTAL = 6.5
WALL = [0.66, 0.67, 0.66, 1]; ROOF = [0.66, 0.67, 0.66, 1]  # corrugated metal throughout (text)
ACCENT = [0.15, 0.16, 0.17, 1]; TEXTURE = "clapboard"  # corrugation lines approx.
ANCHOR = (-154.848511675, 59.9731892)
WKB = "01030000000100000005000000c3633f8b255b63c0cdf3966192fc4d40e98601a6275b63c0c644944094fc4d40d65d8f78285b63c039ded38b90fc4d4096ea025e265b63c0408dd6ac8efc4d40c3633f8b255b63c0cdf3966192fc4d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '356541c7-7aa4-4de8-a74d-5a60a019337a', 'version': 1, 'outline': [[-154.848333, 59.973217], [-154.84859, 59.973274], [-154.84869, 59.973161], [-154.848433, 59.973104], [-154.848333, 59.973217]]},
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
    # Massing to nomination dims inside oversize footprint: vestibule W,
    # 37x25 ft nave, truncated-octagonal altar E
    s.walls(-7.2, -4.2, -1.85, 1.85, 0, 2.6)
    s.roof_gable(-7.2, -4.2, -1.85, 1.85, 2.6, 3.45, axis="u", over=0.3)
    s.walls(-4.2, 5.6, -3.8, 3.8, 0, EAVE)
    s.roof_gable(-4.2, 5.6, -3.8, 3.8, EAVE, 5.0, axis="u", over=0.35)  # low-angle gable (text)
    s.prism([(5.6, -3.8), (6.8, -2.6), (7.4, -1.2), (7.4, 1.2),
             (6.8, 2.6), (5.6, 3.8)], 0, EAVE)
    s.pyramid(6.1, 0, 1.7, 3.95, EAVE, 4.75)              # truncated pyramid altar roof
    # === stage 2: openings/features ===
    south = ((-4.2, -3.8), (5.6, -3.8))
    for t in (0.14, 0.38, 0.58, 0.80):                    # irregular spacing (text/photo)
        s.win(south, t, 1.0, 1.25, 2.65)
    north = ((5.6, 3.8), (-4.2, 3.8))
    for t in (0.20, 0.45, 0.68, 0.88):
        s.win(north, t, 1.0, 1.25, 2.65)
    s.win(((-7.2, 1.85), (-7.2, -1.85)), 0.5, 1.2, 0.2, 2.3, "door")  # west entry
    s.steps(((-7.2, 1.85), (-7.2, -1.85)), 0.5, w=1.6, top=0.25, n=2)
    for du in (-0.45, 0.45):                              # open bell frame, west roof (photo)
        for dv in (-0.4, 0.4):
            s.box(-3.6 + du - 0.07, -3.6 + du + 0.07, dv - 0.07, dv + 0.07, 4.85, 5.95, "accent")  # open belfry posts
    s.roof_gable(-4.25, -2.95, -0.65, 0.65, 5.95, 6.45, axis="u", over=0.12)
    s.cone(-3.6, 0, 0.28, 5.3, 5.85, "accent", seg=10)     # bell, open frame
    # === stage 3: materials/refinement ===
    cross(s, 2.6, 0, 4.95, 5.9)                           # ridge crosses (two, text)
    cross(s, -1.2, 0, 4.95, 5.75)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.4 m / ridge cross 6.3 m from Photo p.1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big vs nomination dims"}))
