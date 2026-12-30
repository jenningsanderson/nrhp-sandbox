#!/usr/bin/env python3
"""St. Nicholas Chapel, Ekuk (80000749). Evidence read/seen: nomination
Section 7 (Russian Orthodox thematic, pp.28-29) + Photos p.1. Chamber
34x16 ft (10.4x4.9 m) after 13 ft west extension, hip roof extended to
gable, enclosed vestibule added at west wall with pyramidal-roofed cupola
and high cross, second cross at east ridge end, sunburst over double-leaf
entrance, white siding, dark roof (photo). Footprint 12.1x5.4 m matches
chamber+vestibule; vestibule placed at +u end. Sculpt origin = footprint
ring vertex-mean anchor. No arguments; writes candidate.gltf beside itself."""
import math, sys
from pathlib import Path

REF = "80000749"; NAME = "St. Nicholas Chapel"
GERS = "a6e1296f-b57a-4c7e-beca-268c4145eeb8"
ANG = 174.1; EAVE = 3.1; TOTAL = 7.0
WALL = [0.96, 0.95, 0.91, 1]; ROOF = [0.16, 0.15, 0.14, 1]  # white siding / dark roof
ACCENT = [0.1, 0.1, 0.1, 1]; TEXTURE = "clapboard"
ANCHOR = (-158.551027325, 58.79778805)
WKB = "01030000000100000005000000f25eb532a1d163c0d38ed1f01c664d4019b95d1ea1d163c038c4d3861e664d400fce4cd5a2d163c0ea549ee51e664d40cd23dae9a2d163c0861f9c4f1d664d40f25eb532a1d163c0d38ed1f01c664d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'a6e1296f-b57a-4c7e-beca-268c4145eeb8', 'version': 2, 'outline': [[-158.550928, 58.797758], [-158.550918, 58.797807], [-158.551127, 58.797818], [-158.551137, 58.79777], [-158.550928, 58.797758]]},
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
    # Massing: 34x16 ft chamber (hip roof) + enclosed west vestibule (+u end)
    s.walls(-6.0, 2.4, -2.45, 2.45, 0, EAVE)
    s.roof_hip(-6.0, 2.4, -2.45, 2.45, EAVE, 4.9, inset=2.4, over=0.35)
    s.walls(2.4, 6.0, -1.9, 1.9, 0, 2.7)
    s.roof_gable(2.4, 6.0, -1.9, 1.9, 2.7, 3.8, axis="u", over=0.3)
    s.box(3.3, 5.1, -0.9, 0.9, 3.3, 5.0, "wall")          # cupola tower
    s.pyramid(4.2, 0, 1.15, 1.15, 5.0, 6.15)              # pyramidal cupola roof
    # === stage 2: openings/features ===
    south = ((-6.0, -2.45), (2.4, -2.45))
    for t in (0.20, 0.47, 0.74):                          # 3 south sashes (text+photo)
        s.win(south, t, 1.1, 1.05, 2.65)  # large 12-light sashes
    north = ((2.4, 2.45), (-6.0, 2.45))
    for t in (0.25, 0.55):                                # 2 north sashes
        s.win(north, t, 1.1, 1.05, 2.65)
    s.win(north, 0.85, 0.7, 1.3, 2.4)                     # small north window (extension)
    s.win(((2.4, -1.9), (6.0, -1.9)), 0.5, 0.8, 1.2, 2.3)   # vestibule windows
    s.win(((6.0, 1.9), (2.4, 1.9)), 0.5, 0.8, 1.2, 2.3)
    s.win(((3.3, -0.9), (5.1, -0.9)), 0.5, 0.6, 3.9, 4.7)   # cupola windows (photo)
    s.win(((5.1, 0.9), (3.3, 0.9)), 0.5, 0.6, 3.9, 4.7)
    s.win(((5.1, -0.9), (5.1, 0.9)), 0.5, 0.6, 3.9, 4.7)
    s.win(((6.0, -1.9), (6.0, 1.9)), 0.5, 1.4, 0.3, 2.4, "door")  # double-leaf entry
    s.steps(((6.0, -1.9), (6.0, 1.9)), 0.5, w=1.8, top=0.3, n=3)
    # === stage 3: materials/refinement ===
    s.band(-6.0, 2.4, -2.45, 2.45, 0, 0.3, mat="trim", off=0.05)  # light foundation, no black band
    s.band(2.4, 6.0, -1.9, 1.9, 0, 0.3, mat="trim", off=0.05)
    s.win(((6.0, -1.9), (6.0, 1.9)), 0.5, 1.0, 2.4, 3.2, "disc")  # sunburst over entry (text)
    s.win(((6.0, -1.9), (6.0, 1.9)), 0.5, 0.55, 2.55, 3.05, "disc", mat="trim")
    cross(s, 4.2, 0, 6.1, 7.0)                            # high cross on cupola
    cross(s, -5.5, 0, 4.55, 5.35)                         # east ridge cross
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.1 m / cupola cross 7.0 m from Photo p.1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "stage-5 judge fix, pending re-judge"}))
