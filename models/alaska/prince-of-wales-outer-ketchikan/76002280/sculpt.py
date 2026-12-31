#!/usr/bin/env python3
"""Storehouse No. 4, Hyder/Eagle Point (76002280). Evidence read/seen:
nomination description + Photos p.1. Rubble masonry, interior 10x15x8 ft,
12-inch side walls (exterior c.5.2x3.7 m), hip roof pitch 2-on-3 with
5-foot ridge, cedar shingles (sheet tin by 1975, photo), door 6x6.5 ft at
one end, window 2x3 ft at opposite end, dressed inscription stone by door.
Exact-name footprint 281 m from NRHP point (point in error), outline
7.6x5.8 m oversize; model to nomination dims centred in it.
Sculpt origin = footprint ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "76002280"; NAME = "Storehouse No. 4"
GERS = "1c17961c-519d-48b3-8a3e-8f972b3868a1"
ANG = -177.2; EAVE = 2.44; TOTAL = 3.67
WALL = [0.56, 0.54, 0.5, 1]; ROOF = [0.38, 0.34, 0.3, 1]  # rubble stone / cedar-tin
ACCENT = [0.16, 0.15, 0.14, 1]; TEXTURE = "stone"  # rubble masonry coursing
ANCHOR = (-130.01781075, 55.91195045)
WKB = "01030000000100000005000000f422c962914060c077b00ffcb9f44b4024be6e6c914060c0db1324b6bbf44b40260eea6c924060c017a29e99bbf44b40f7724463924060c0b33e8adfb9f44b40f422c962914060c077b00ffcb9f44b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '1c17961c-519d-48b3-8a3e-8f972b3868a1', 'version': 1, 'outline': [[-130.017747, 55.911926], [-130.017752, 55.911978], [-130.017874, 55.911975], [-130.01787, 55.911922], [-130.017747, 55.911926]]},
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


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # Massing: rubble-masonry box, exterior c.17x12 ft, hip roof 2-on-3, 5 ft ridge
    s.walls(-2.6, 2.6, -1.85, 1.85, 0, EAVE)
    s.roof_hip(-2.6, 2.6, -1.85, 1.85, EAVE, TOTAL, inset=2.14, over=0.3)  # 2-on-3 pitch, 5 ft ridge
    # === stage 2: openings/features ===
    # stage 5: legible end openings (door() transom overflowed the eave)
    s.win(((-2.6, 1.85), (-2.6, -1.85)), 0.5, 1.83, 0.05, 2.03, "rect")  # 6x6.5 ft door
    s.box(-2.72, -2.6, -0.05, 0.05, 0.05, 2.03, "trim")     # door centre stile
    s.box(-2.74, -2.58, -1.05, 1.05, 2.03, 2.2, "trim")     # dressed lintel
    s.win(((2.6, -1.85), (2.6, 1.85)), 0.5, 0.61, 1.2, 2.11)          # 2x3 ft window, opposite end
    s.box(2.58, 2.74, -0.45, 0.45, 2.11, 2.26, "trim")  # window lintel
    s.box(2.58, 2.74, -0.45, 0.45, 1.05, 1.2, "trim")   # window sill
    # === stage 3: materials/refinement ===
    for cu in (-2.6, 2.6):                                # dressed corner quoins
        for cv in (-1.85, 1.85):
            s.box(cu - 0.11, cu + 0.11, cv - 0.11, cv + 0.11, 0, EAVE, "trim")
    s.box(-2.76, -2.58, 1.0, 1.78, 1.22, 1.68, "trim")      # dressed inscription stone by door
    for lh in (1.52, 1.38):                               # inscription lines (text not rendered)
        s.box(-2.79, -2.76, 1.12, 1.66, lh, lh + 0.05, "accent")
    s.box(-3.95, -3.25, 1.05, 1.75, 0, 0.3, "trim")         # flagstaff/monument base (photo, site)
    s.cone(-3.6, 1.4, 0.2, 0.3, 2.6, "trim", seg=4)        # tapered white post
    s.steps(((-2.6, 1.85), (-2.6, -1.85)), 0.5, w=2.0, top=0.18, n=1)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 8 ft (2.44 m) interior height + 2-on-3 hip pitch from nomination; total 3.67 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; exact-name reassignment, footprint too-big"}))
