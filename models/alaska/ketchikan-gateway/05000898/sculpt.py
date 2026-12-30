#!/usr/bin/env python3
"""Clover Pass School (05000898). Evidence: Section 7 + Photos p.1 (front).
One-room shiplap schoolhouse on pilings, gable roof with exposed rafters,
corrugated metal roofing, small gabled entry added early, bank of five
double-hung windows on the southern side, sign over entry. Nearest footprint
(23.4m, 177m2) is larger than the school, so the documented small building is
modelled inside it, flagged too-big/assumptive. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "05000898"; NAME = 'Clover Pass School'
GERS = "164daf2f-ad49-4643-afb7-8f43c21109ab"
ANG = 123; EAVE = 3.2; TOTAL = 5.9
WALL = [0.87, 0.85, 0.79, 1]; ROOF = [0.52, 0.55, 0.56, 1]; ACCENT = [0.22, 0.27, 0.25, 1]; TEXTURE = "clapboard"
ANCHOR = (-131.79199069999999, 55.4720976)
WKB = "01030000000100000005000000e27c4512587960c08b0343b170bc4b40b2513129597960c0d3cfe5176fbc4b403b527de7577960c09a8125b26abc4b406b7d91d0567960c052b5824b6cbc4b40e27c4512587960c08b0343b170bc4b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '164daf2f-ad49-4643-afb7-8f43c21109ab', 'version': 1, 'outline': [[-131.7920009, 55.4721891], [-131.7921339, 55.4721403], [-131.7919805, 55.4720061], [-131.7918475, 55.4720549], [-131.7920009, 55.4721891]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)



install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls

def proud_windows(s, centre=(0, 0)):
    # stage 5: openings as shallow proud boxes offset outward - flat polys
    # were diagonal-clipped by centroid-sorted (painter) renderers
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        vert = abs(du) < abs(dv)
        ru, rv = cu - centre[0], cv - centre[1]
        nu, nv = (dv, -du) if (dv * ru - du * rv) > 0 else (-dv, du)
        L = (nu * nu + nv * nv) ** 0.5 or 1; nu, nv = nu / L, nv / L
        def bx(half_w, off, half_d, a, b, m):
            ou, ov = cu + nu * off, cv + nv * off
            if vert: s.box(ou - half_d, ou + half_d, ov - half_w, ov + half_w, a, b, m)
            else: s.box(ou - half_w, ou + half_w, ov - half_d, ov + half_d, a, b, m)
        if kind == "gothic":
            # rectangular tracery frame (trim) + lancet sash + pointed head
            bx(w / 2 + 0.14, 0.08, 0.09, h0 - 0.07, h1 + 0.07, "trim")
            bx(w / 2, 0.20, 0.09, h0, h1 - w * 0.5, mat)
            bx(0.035, 0.30, 0.03, h0, h1 - w * 0.35, "trim")
            tu, tv = -nv, nu  # along-wall unit
            for half, off, hh, m in ((w/2+0.14, 0.24, h1+0.07, "trim"), (w/2, 0.30, h1, mat)):
                a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
                b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
                c = (cu + nu*off, cv + nv*off)
                s.B.g.triangle(m, P(s.T(*a), h1 - w*0.5), P(s.T(*b), h1 - w*0.5), P(s.T(*c), hh))
            return
        bx(w / 2 + 0.09, 0.08, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.20, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.30, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.30, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win




def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.7); proud_windows(s)
    # === stage 5 judge fix: entry handedness + south/north sides corrected ===
    # ANG=123: +u = NNW (entry front), +v = WSW (south side), -v = ENE (north).
    # Steeper gables toward Photo p.1 proportion (ridge 5.9 / entry 4.3).
    s.walls(-6.0, 3.6, -3.3, 3.3, 0.55, EAVE)                         # body on pilings
    s.roof_gable(-6.0, 3.6, -3.3, 3.3, EAVE, TOTAL, axis="u", over=0.55)
    s.walls(3.6, 6.1, -1.7, 1.7, 0.55, 2.7, sides="NES")              # gabled entry
    s.roof_gable(3.6, 6.1, -1.7, 1.7, 2.7, 4.3, axis="u", over=0.4)
    # Bank of five on the SOUTH (+v) side; two + rear door on NORTH (-v)
    south = ((3.6, 3.3), (-6.0, 3.3))
    for t in (0.14, 0.32, 0.50, 0.68, 0.86):
        s.win(south, t, 1.05, 1.35, 2.85)
    north = ((-6.0, -3.3), (3.6, -3.3))
    for t in (0.30, 0.52):                                            # southern half of back wall
        s.win(north, t, 1.05, 1.35, 2.85)
    s.win(north, 0.82, 1.0, 0.75, 2.6, "door")                        # rear door, north wall
    # Entry front: window on NORTHERN (-v, photo left) side, three-panel
    # door on SOUTHERN (+v, photo right) side - swapped from stage 3
    front = ((6.1, -1.7), (6.1, 1.7))
    s.win(front, 0.28, 0.95, 1.3, 2.5)                                # window, north/left
    s.win(front, 0.72, 1.0, 0.65, 2.55, "door")                       # door, south/right
    s.win(((3.6, 1.7), (6.1, 1.7)), 0.5, 0.7, 1.5, 2.3)              # entry south sash
    s.win(((-6.0, 3.3), (-6.0, -3.3)), 0.5, 1.0, 1.35, 2.85)          # gable-end window
    # === stage 3 materials/refinement ===
    for u in (-5.6, -3.2, -0.8, 1.6, 3.4, 5.7):                       # wooden pilings
        for v in (-3.0, 3.0):
            s.box(u - 0.14, u + 0.14, v - 0.14, v + 0.14, 0, 0.6, "accent")
    s.box(6.08, 6.26, -1.5, 1.5, 2.85, 3.35, "trim")                  # flat sign board on gable
    s.steps(front, 0.72, w=1.4, top=0.6, n=3)
    s.chimney(-4.6, 0.0, 4.9, 6.4, 0.45, mat="accent")                # stove flue (photo)
    s.band(-6.0, 3.6, -3.3, 3.3, 0.55, 0.85, mat="trim", off=0.05)
    # Exposed rafter tails (Section 7) under both eaves + entry eaves
    for i in range(13):
        u = -5.8 + i * 0.78
        for v in (-3.72, 3.72):
            s.box(u - 0.05, u + 0.05, v - 0.28, v + 0.28, EAVE - 0.16, EAVE - 0.02, "accent")
    for i in range(4):
        u = 3.9 + i * 0.65
        for v in (-2.05, 2.05):
            s.box(u - 0.05, u + 0.05, v - 0.22, v + 0.22, 2.56, 2.68, "accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'One-story school: eave 3.2m, gable ridge 5.9m (stage-5 steepened) from Photo p.1 proportion. No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))
