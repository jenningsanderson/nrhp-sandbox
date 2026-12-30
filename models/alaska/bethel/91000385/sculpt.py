#!/usr/bin/env python3
"""St. Nicholas Russian Orthodox Church, Kwethluk (91000385).
Evidence read/seen: nomination Section 7 + Photos p.1. Built 1935, cedar
shingles roof and walls, ship-like rectangular plan 51'8 long, simple gable
roof, four 6-light windows each side, square vestibule 12'7 at west rising
into square belltower base with round sunburst lights (two stacked west,
one each side), double plank doors. Two onion cupolas and tower crown dome
were blown off/removed c.1983-85 and are absent in nomination photos;
modelled in that documented present state. Name-matched footprint 126 m
from NRHP point, outline oversize/complex; model to nomination dims.
Sculpt origin = footprint ring vertex-mean anchor. No arguments."""
import math, sys
from pathlib import Path

REF = "91000385"; NAME = "St. Nicholas Russian Orthodox Church"
GERS = "b091dea0-b5d8-4cb9-b882-1e08913730fb"
ANG = -20.4; EAVE = 3.4; TOTAL = 6.7
WALL = [0.47, 0.39, 0.31, 1]; ROOF = [0.33, 0.28, 0.23, 1]  # weathered cedar shingle
ACCENT = [0.14, 0.13, 0.12, 1]; TEXTURE = "shingle-wall"
ANCHOR = (-161.43811335, 60.81090975)
WKB = "010300000001000000090000000c00fa22062e64c0e42208a1cd674e40b566d075062e64c07aba04f1cb674e40bf9360bb052e64c04b7e1f69cb674e402d1098e2052e64c06fe4709cca674e4096c1621e032e64c0b726dd96c8674e404f159d76022e64c0f1321e00cc674e40f7729f1c052e64c0f6bb0befcd674e405ddceb49052e64c002b27c02cd674e400c00fa22062e64c0e42208a1cd674e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'b091dea0-b5d8-4cb9-b882-1e08913730fb', 'version': 3, 'outline': [[-161.438249, 60.810963], [-161.438289, 60.810911], [-161.4382, 60.810895], [-161.438218, 60.810871], [-161.437881, 60.810809], [-161.437801, 60.810913], [-161.438124, 60.810972], [-161.438146, 60.810944], [-161.438249, 60.810963]]},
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
    # Massing: square west vestibule + belltower base, long gabled nave
    # stage 5: documented plan 51'8 total; NARROW 10'6 ship-like nave behind
    # the wider 12'7 square vestibule (judge: proportions were inverted)
    s.walls(-7.88, -4.04, -1.92, 1.92, 0, 3.4)            # vestibule 12'7 square
    s.roof_hip(-7.88, -4.04, -1.92, 1.92, 3.4, 4.3, inset=1.55, over=0.35)
    s.box(-6.85, -5.07, -0.89, 0.89, 4.0, 6.5, "wall")    # square belltower base
    s.walls(-4.04, 7.88, -1.6, 1.6, 0, EAVE)              # nave 10'6 wide
    s.roof_gable(-4.04, 7.88, -1.6, 1.6, EAVE, 4.75, axis="u", over=0.4)
    # === stage 2: openings/features ===
    south = ((-4.04, -1.6), (7.88, -1.6))
    for t in (0.16, 0.38, 0.60, 0.82):                    # four windows each side (text)
        s.win(south, t, 0.75, 1.25, 2.75)
    north = ((7.88, 1.6), (-4.04, 1.6))
    for t in (0.16, 0.38, 0.60, 0.82):
        s.win(north, t, 0.75, 1.25, 2.75)
    s.win(((-7.88, 1.92), (-7.88, -1.92)), 0.5, 1.7, 0.25, 2.55, "door")  # double plank doors
    s.steps(((-7.88, 1.92), (-7.88, -1.92)), 0.5, w=2.0, top=0.25, n=2)
    s.win(((-7.88, -1.92), (-4.04, -1.92)), 0.5, 0.6, 1.6, 2.4)  # vestibule side windows
    s.win(((-4.04, 1.92), (-7.88, 1.92)), 0.5, 0.6, 1.6, 2.4)
    west = ((-6.85, 0.89), (-6.85, -0.89))
    s.win(west, 0.5, 0.62, 4.6, 5.25, "disc")             # round sunburst lights, west x2
    s.win(west, 0.5, 0.5, 5.65, 6.15, "disc")
    s.win(((-6.85, -0.89), (-5.07, -0.89)), 0.5, 0.6, 4.9, 5.55, "disc")
    s.win(((-5.07, 0.89), (-6.85, 0.89)), 0.5, 0.6, 4.9, 5.55, "disc")
    # === stage 3: materials/refinement ===
    s.box(-6.97, -4.95, -1.01, 1.01, 6.5, 6.68, "roof")   # flat tower cap, dome removed 1984-85
    s.cyl(6.8, -0.8, 0.09, 4.2, 5.4, "accent", seg=8)     # stovepipe
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 m / tower base cap 6.85 m from Photo p.1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge; name-matched, footprint too-big/wrong-shape"}))
