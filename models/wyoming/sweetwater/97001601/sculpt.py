#!/usr/bin/env python3
"""Stage 5 fix. Evidence: Section 7 + Photos (front, NW, NE, 1997).
1913 Slovenian National Home: 2-storey frame, asbestos shingle siding,
T-lock asphalt gable roof, 2 brick chimneys, 3-over-1 windows, banked
front windows 2nd/attic, painted SLOVENSKI DOM sign between floors,
recessed gable-end porch, square columns/carved capitals/flared cornice,
3 concrete steps, north-end side doors, boarded north/stage windows and
boarded rear loading opening.
Plan rebuilt INSIDE oversize footprint (14.4x32.2 m, too-big) at
nomination scale: width 41 ft hall + walls = 12.6 m; length 21.9 m
reconciled from 69 ft basement interior + walls and 54.5 ft hall +
~18 ft front-room depth. Centred on footprint anchor; footprintProblem
too-big retained. u across front, v to rear (north).
No arguments; writes candidate.gltf. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'a1e6c411-b1c4-4ea6-9e55-36912d4053b1', 'version': 2, 'outline': [[-109.2210161, 41.5915869], [-109.2211877, 41.5916017], [-109.2212323, 41.5913127], [-109.2210607, 41.5912979], [-109.2210161, 41.5915869]]},
]
import math, sys
from pathlib import Path
REF = "97001601"; NAME = "Slovenski Dom"; GERS = "a1e6c411-b1c4-4ea6-9e55-36912d4053b1"
ANG = -7; EAVE = 6.6; TOTAL = 10.7
WALL = [0.76, 0.72, 0.64, 1]; ROOF = [0.33, 0.28, 0.24, 1]; ACCENT = [0.92, 0.9, 0.85, 1]; TEXTURE = "clapboard"
ANCHOR = (-109.2211242, 41.5914498)
WKB = "01030000000100000005000000ed58b620254e5bc0fb1e9a1eb9cb4440c27174f0274e5bc006e1c09ab9cb4440685485ab284e5bc0d01a7222b0cb4440933bc7db254e5bc0c4584ba6afcb4440ed58b620254e5bc0fb1e9a1eb9cb4440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def t_of(seg, coord, axis=0):
    a, b = seg; return (coord - a[axis]) / (b[axis] - a[axis])
# 3x5 pixel letterforms for the painted sign (geometry, not texture)
FONT = {
 "S": ("111","100","111","001","111"), "L": ("100","100","100","100","111"),
 "O": ("111","101","101","101","111"), "V": ("101","101","101","101","010"),
 "E": ("111","100","110","100","111"), "N": ("101","111","111","101","101"),
 "K": ("101","110","100","110","101"), "I": ("111","010","010","010","111"),
 "D": ("110","101","101","101","110"), "M": ("101","111","111","101","101"),
 " ": ("000","000","000","000","000")}
def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    U, V = 6.3, 10.95            # 12.6 x 21.9 m nomination-scale plan
    s.walls(-U, U, -V, V, 0, EAVE)
    s.roof_gable(-U, U, -V, V, EAVE, TOTAL, axis="v", over=0.45)
    s.band(-U, U, -V, V, 0, 0.55, "accent", 0.09)        # concrete foundation
    s.band(-U, U, -V, V, EAVE-0.28, EAVE, "accent", 0.12)  # eave trim
    for u in (-U, U):                                     # corner boards
        for v in (-V, V):
            s.box(u-0.11, u+0.11, v-0.11, v+0.11, 0.55, EAVE-0.28, "accent")
    front = ((-U, -V), (U, -V))
    # recessed porch: dark inset bay, double door, square columns, capitals,
    # two-step flared cornice at second-storey level
    s.box(-3.0, 3.0, -V-0.06, -V+0.02, 0.35, 3.3, "wall")
    s.win(front, 0.5, 1.7, 0.4, 2.75, "door")
    for u in (-2.45, 2.45):
        s.box(u-0.19, u+0.19, -V-0.55, -V-0.17, 0.35, 3.05, "accent")
        s.box(u-0.30, u+0.30, -V-0.66, -V-0.06, 3.05, 3.32, "accent")
        s.box(u-0.26, u+0.26, -V-0.62, -V-0.10, 0.35, 0.62, "accent")
    s.box(-3.25, 3.25, -V-0.72, -V+0.05, 3.32, 3.52, "accent")
    s.box(-3.45, 3.45, -V-0.85, -V+0.05, 3.52, 3.72, "accent")
    for t in (0.10, 0.90):
        s.win(front, t, 1.05, 1.0, 2.85)
    for u in (-2.8, -1.4, 0.0, 1.4, 2.8):                 # banked 2nd-floor
        s.win(front, (u+U)/(2*U), 1.05, 4.25, 6.05)
    for u in (-5.1, 5.1):
        s.win(front, (u+U)/(2*U), 0.95, 4.45, 6.05)
    for u in (-1.15, 1.15):                               # attic banked
        s.win(front, (u+U)/(2*U), 0.85, 7.55, 8.95)
    s.steps(front, 0.5, w=2.4, top=0.4, n=3)
    # painted sign between floors, legible pixel-letter geometry
    s.box(-3.55, 3.55, -V-0.10, -V-0.02, 3.82, 4.18, "accent")
    word = "SLOVENSKI DOM"; cw = 7.0/len(word)
    for i, ch in enumerate(word):
        x0 = -3.5 + i*cw + 0.04
        for r, row in enumerate(FONT[ch]):
            for c, bit in enumerate(row):
                if bit == "1":
                    px = x0 + c*(cw-0.08)/3
                    s.box(px, px+(cw-0.08)/3-0.015, -V-0.16, -V-0.10,
                          4.13-(r+1)*0.058, 4.13-r*0.058-0.012, "roof")
    # sides: small front upper, spaced tall hall, boarded stage, north door
    for side in (-U, U):
        seg = ((side, -V), (side, V))
        for v in (-8.6, -6.9, -5.2):
            s.win(seg, (v+V)/(2*V), 0.85, 4.55, 5.95)
        for v in (-2.2, 1.2, 4.6):
            s.win(seg, (v+V)/(2*V), 1.0, 1.45, 4.45)
        s.win(seg, (7.6+V)/(2*V), 1.0, 2.1, 4.3, mat="wall")   # boarded
        s.win(seg, (9.9+V)/(2*V), 0.95, 0.55, 2.65, "door")    # north door
        sgn = 1 if side > 0 else -1
        s.box(min(side, side+0.75*sgn), max(side, side+0.75*sgn),
              9.25, 10.55, 0.42, 0.58, "accent")               # landing
    rear = ((U, V), (-U, V))   # boarded loading opening + boarded windows
    s.win(rear, 0.5, 3.0, 0.75, 3.55, mat="wall")
    for t in (0.16, 0.84):
        s.win(rear, t, 1.0, 2.2, 4.35, mat="wall")
    s.win(rear, 0.5, 0.9, 7.4, 8.7, mat="wall")
    s.chimney(0, -6.2, 9.2, 11.45, w=0.68, mat="roof")    # brick, front
    s.chimney(0, 8.8, 9.2, 11.3, w=0.78, mat="roof")      # brick, north
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Stage 5: nomination-scale 12.6x21.9 m plan inside oversize 14.4x32.2 m footprint (too-big retained); eave 6.6 m, gable ridge 10.7 m by photo proportion.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "HELD pending-rejudge", "heldReason": "stage-3 mean 2.7 HELD; footprintProblem too-big (model at nomination scale inside oversize footprint); anchor unverified"}))
