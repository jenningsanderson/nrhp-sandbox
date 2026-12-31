#!/usr/bin/env python3
"""Sons of Norway Hall, Petersburg (79003765). Evidence read/seen:
nomination description + Photos p.1. 1912, two-and-one-half story on
pilings over Hammer Slough, large moderately-sloped gambrel roof broken by
two hipped dormers each side, white lateral siding, pastel Norwegian-motif
fixed shutters on front/back windows, two red-brick chimneys, metal roof,
three front doors, second-story fire-escape walkway on west wall.
Nomination 55x105 ft vs footprint 27.0x12.9 m (nearest by 240 m margin on
Indian St); model to footprint, flagged too-small vs nomination dims.
Sculpt origin = footprint ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "79003765"; NAME = "Sons of Norway Hall"
GERS = "473fb3d0-e5ba-4fe2-b1ca-c614fe731d39"
ANG = 131.7; EAVE = 7.4; TOTAL = 11.6
WALL = [0.96, 0.95, 0.91, 1]; ROOF = [0.18, 0.17, 0.16, 1]  # white siding / dark metal roof
ACCENT = [0.38, 0.2, 0.15, 1]; TEXTURE = "clapboard"  # red-brick accent
ANCHOR = (-132.95915455, 56.8105907)
WKB = "0103000000010000000500000064c0a3d7b09e60c03a162532bd674c40ca46318aaf9e60c07a13e8b8bf674c406c4320f2b19e60c0dcda1dadc5674c4007bd923fb39e60c09cdd5a26c3674c4064c0a3d7b09e60c03a162532bd674c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '473fb3d0-e5ba-4fe2-b1ca-c614fe731d39', 'version': 1, 'outline': [[-132.959087, 56.810461], [-132.958928, 56.810538], [-132.959222, 56.81072], [-132.959381, 56.810643], [-132.959087, 56.810461]]},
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
    # stage 5: documented 55x105 ft (16.8x32.0 m) anchored on footprint
    # centroid (footprint too-small, recorded); moderate gambrel, tall
    # pilings over the slough, hipped dormers on the SIDE lower slopes
    s.walls(-16, 16, -8.4, 8.4, 2.2, EAVE)
    for sgn in (-1, 1):                                   # gambrel slopes
        for (v0, h0, v1, h1) in ((8.75, EAVE, 4.8, 9.6), (4.8, 9.6, 0, 10.9)):
            for i in range(8):                            # panelized roof planes
                a, b = -16.35 + 32.7 * i / 8, -16.35 + 32.7 * (i + 1) / 8
                s.B.roof_quad("roof", (s.T(a, sgn * v0), h0), (s.T(b, sgn * v0), h0),
                              (s.T(b, sgn * v1), h1), (s.T(a, sgn * v1), h1))
    for u in (-16, 16):                                   # gambrel end walls
        prof = [(-8.4, EAVE), (-4.8, 9.6), (0, 10.9), (4.8, 9.6), (8.4, EAVE)]
        for i in range(2):
            a, b, c, d = prof[i], prof[i + 1], prof[4 - i], prof[3 - i]
            s.B.g.quad("wall", P(s.T(u, a[0]), a[1]), P(s.T(u, b[0]), b[1]),
                       P(s.T(u, d[0]), d[1]), P(s.T(u, c[0]), c[1]), u=3, v=2)
        s.B.g.triangle("wall", P(s.T(u, -4.8), 9.6), P(s.T(u, 4.8), 9.6), P(s.T(u, 0), 10.9))
    front = ((-16, 8.4), (-16, -8.4))                     # gambrel front (Indian St)
    for t in (0.3, 0.5, 0.7):                             # three front doors (text)
        s.win(front, t, 1.15, 2.3, 4.65, "door")
    for t in (0.22, 0.5, 0.78):                           # shuttered front windows
        s.win(front, t, 1.2, 5.3, 7.05)
        s.win(front, t, 1.1, 8.05, 9.45)
        v = 8.4 - 16.8 * t
        for dv in (-1.0, 1.0):                            # pastel fixed shutters
            s.box(-16.2, -16, v + dv - 0.3, v + dv + 0.3, 5.3, 7.05, "trim")
    back = ((16, -8.4), (16, 8.4))
    for t in (0.25, 0.5, 0.75):
        s.win(back, t, 1.2, 3.0, 4.85)
        s.win(back, t, 1.2, 5.5, 7.05)
        v = -8.4 + 16.8 * t
        for dv in (-1.0, 1.0):
            s.box(16, 16.2, v + dv - 0.3, v + dv + 0.3, 5.5, 7.05, "trim")
    for seg in (((-16, -8.4), (16, -8.4)), ((16, 8.4), (-16, 8.4))):
        for t in (0.1, 0.26, 0.42, 0.58, 0.74, 0.9):      # regular side rows
            s.win(seg, t, 1.1, 3.0, 4.85)
            s.win(seg, t, 1.1, 5.5, 7.05)
    for du in (-8, 8):                                    # 2 hipped dormers EACH side
        for sgn in (-1, 1):
            v0, v1 = sorted((sgn * 8.0, sgn * 6.1))
            s.walls(du - 0.9, du + 0.9, v0, v1, 7.85, 9.25)
            s.pyramid(du, sgn * 7.05, 1.12, 1.12, 9.25, 10.0)  # hipped dormer cap
            seg = ((du - 0.9, sgn * 8.0), (du + 0.9, sgn * 8.0))
            if sgn > 0: seg = seg[::-1]
            s.win(seg, 0.5, 0.95, 8.1, 9.05)
    s.chimney(-10, 0, 9.9, 11.6, 0.85, mat="accent")      # two red-brick chimneys
    s.chimney(10, 0, 9.9, 11.6, 0.85, mat="accent")
    for pu in (-15, -11.25, -7.5, -3.75, 0, 3.75, 7.5, 11.25, 15):
        for pv in (-7.6, 0, 7.6):                         # tall pilings over slough
            s.box(pu - 0.18, pu + 0.18, pv - 0.18, pv + 0.18, 0, 2.25, "accent")
    s.box(-10, 10, -9.2, -8.4, 5.3, 5.5, "accent")        # fire-escape walkway (side)
    s.rail(((-10, -9.1), (10, -9.1)), 5.5, 6.45, n=20)
    for i in range(7):                                    # external fire-escape stair
        s.box(10 + i * 0.55, 10.55 + i * 0.55, -9.2, -8.45, 5.3 - i * 0.72, 5.45 - i * 0.72, "accent")
    s.cyl(-16.9, 0, 0.07, 2.2, 11.2, "trim", seg=8)       # flagpole mast (photo)
    s.box(-16.95, -16.85, -0.9, 0.9, 10.5, 10.62, "trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.6 m / gambrel ridge 11.8 m from Photo p.1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; assumptive match, footprint too-small vs nomination dims"}))
