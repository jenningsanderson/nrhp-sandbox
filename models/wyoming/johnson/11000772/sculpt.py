#!/usr/bin/env python3
"""Blue Gables Motel, 662 N. Main St., Buffalo (11000772).
Evidence: Section 7 + Photos 1,2,6,7 in Text PDF (Photos PDF is a
placeholder image). Picturesque log motor court (1938-55): nine 14x18 ft
log cabins, office cabin of same size/design with additions, two 3-unit
buildings, residence; flattened logs without chinking, extensions beyond
notching, blue-painted barge boards and opening trim, brown ribbed metal
roofs, flat sheet-metal canopy on slender steel poles around office with
porte-cochere and gabled internally lit sign. Match: top candidate
fdd31aac named 'Blue Gables Motel & Coffee Bar' (score 50, 8.9 m) = office
complex at east/Main St side; COMPLEX: cabins/multi-unit/residence are
separate footprints and are NOT modelled here (flagged in README).
Footprint L-shape includes canopy/porte-cochere apron south+east.
u east to Main St, v north. Origin = footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': 'fdd31aac-a665-4cc7-94e1-be93589a470f', 'version': 2, 'outline': [[-106.6991548, 44.3552738], [-106.6992537, 44.3552739], [-106.6992538, 44.3552229], [-106.6993576, 44.355223], [-106.6993576, 44.3551819], [-106.6990926, 44.3551818], [-106.6990925, 44.3552111], [-106.6991549, 44.3552112], [-106.6991548, 44.3552738]]},
]
import math, sys
from pathlib import Path
REF = "11000772"; NAME = 'Blue Gables Motel'
GERS = "fdd31aac-a665-4cc7-94e1-be93589a470f"
ANG = 0; EAVE = 2.7; TOTAL = 6.5
WALL = [0.34, 0.23, 0.15, 1]; ROOF = [0.38, 0.29, 0.22, 1]; ACCENT = [0.13, 0.3, 0.58, 1]; TEXTURE = "clapboard"
ANCHOR = (-106.6992146875, 44.35522245)
WKB = "01030000000100000009000000da35c6f3beac5ac01510a49c792d4640d9469792c0ac5ac0aacf7a9d792d4640a3a60293c0ac5ac02825a9f1772d4640610d6146c2ac5ac0bde47ff2772d4640610d6146c2ac5ac0c950ba99762d46400a78e3eebdac5ac03491e398762d4640401878eebdac5ac08dd6ac8e772d4640a49531f4beac5ac02296838f772d4640da35c6f3beac5ac01510a49c792d4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)

    # Stage 1 massing.
    s.walls(-0.7, 4.8, 0.4, 4.9, 0, 2.7)                 # office log cabin 18x14 ft
    s.roof_gable(-0.7, 4.8, 0.4, 4.9, 2.7, 4.7, axis="u", over=0.35)  # steep gable, blue barge ends
    s.walls(-3.1, -0.7, 0.4, 5.7, 0, 2.5)                # north/west shed addition (log siding)
    s.roof_shed_u(-3.1, -0.7, 0.4, 5.7, 2.9, 2.5, over=0.2)
    s.walls(-3.1, -1.4, -1.2, 0.4, 0, 2.4, mat="trim")   # rear board-and-batten addition, pale vs log cabin
    s.roof_shed_u(-3.1, -1.4, -1.2, 0.4, 2.4, 2.65, over=0.15)
    # Stage 5: canopy shrunk to the documented narrow sheet-metal strip
    # tucked under the eaves on two sides + east porte-cochere; the L-shaped
    # footprint apron is NOT filled with slab, cabin stays readable.
    s.box(-0.7, 4.8, -1.55, 0.4, 2.42, 2.58, "trim")     # south canopy strip
    s.box(4.8, 7.1, -1.55, 4.9, 2.42, 2.58, "trim")      # east porte-cochere
    s.column(9.35, -1.9, 0, 4.7, r=0.09, mat="trim")      # sign pole, separate + east of canopy
    # Stage 2 openings/features.
    east = ((4.8, 4.9), (4.8, 0.4)); south = ((4.8, 0.4), (-0.7, 0.4))
    s.win(east, 0.32, 1.0, 0, 2.15, "door")               # office door, gable end to road
    s.win(east, 0.72, 1.1, 1.0, 2.2)                     # window flanking door
    s.win(south, 0.45, 1.8, 0.9, 2.2)                    # picture window, south wall
    north = ((-3.1, 5.7), (-0.7, 5.7))
    for t in (0.3, 0.7):
        s.win(north, t, 1.2, 1.7, 2.35)                  # high horizontal addition windows
    s.win((( -0.7, 5.7), (-0.7, 0.4)), 0.5, 1.0, 0.9, 2.1)  # west window
    s.box(4.8, 5.7, 3.6, 4.9, 0, 2.3, "wall")            # service-window extension to drive
    s.win(((5.7, 4.9), (5.7, 3.6)), 0.5, 0.9, 1.1, 2.1)
    # Stage 3 materials/refinement.
    for u in (-0.7, 4.8):                                # log ends beyond notching, cabin corners
        for v in (0.4, 4.9):
            for i in range(6):
                s.box(u - 0.28, u + 0.28, v - 0.14, v + 0.14, 0.25 + i * 0.42, 0.45 + i * 0.42, "wall")
    for i in range(6):                                   # BLUE barge boards, east gable rake (stepped, bold)
        s.box(4.92, 5.14, 0.5 + i * 0.36, 1.02 + i * 0.36, 2.8 + i * 0.34, 3.04 + i * 0.34, "accent")
        s.box(4.92, 5.14, 4.28 - i * 0.36, 4.8 - i * 0.36, 2.8 + i * 0.34, 3.04 + i * 0.34, "accent")
    s.band(-0.7, 4.8, 0.4, 4.9, 2.42, 2.62, mat="accent", off=0.06)  # blue trim line
    for seg in (east, south):                            # flattened-log courses, cabin faces
        for i in range(6):
            s.B.poly(s.T(*seg[0]), s.T(*seg[1]), 0.5,
                     4.3 if seg is east else 5.3,
                     [(-.5, 0.32 + i * 0.42), (.5, 0.32 + i * 0.42),
                      (.5, 0.38 + i * 0.42), (-.5, 0.38 + i * 0.42)], "roof", 0.045)
    for i in range(5):                                   # vertical battens, rear addition south face
        s.box(-2.95 + i * 0.36, -2.83 + i * 0.36, -1.28, -1.18, 0.1, 2.35, "roof")
    for u, v in [(-0.5, -1.35), (2.0, -1.35), (4.6, -1.35), (6.9, -1.35), (6.9, 1.6), (6.9, 4.65)]:
        s.column(u, v, 0, 2.42, r=0.06, mat="trim")       # slender steel canopy poles
    s.box(-0.7, 7.1, -1.66, -1.55, 2.3, 2.58, "accent")  # blue canopy coping / shadow line
    # Tall separate front-gabled sign east of the canopy, blue barge boards
    s.box(9.08, 9.34, -3.15, -0.65, 4.55, 6.0, "trim")   # internally-lit sign panel
    s.roof_gable(9.08, 9.34, -3.15, -0.65, 6.0, 6.5, axis="u", over=0.1, mat="accent", gable="accent")  # front gable to road
    for i in range(3):
        s.box(9.34, 9.42, -2.85 + i * 0.72, -2.45 + i * 0.72, 5.35, 5.75, "accent")  # lettering ticks
        s.box(9.34, 9.42, -2.7 + i * 0.62, -2.42 + i * 0.62, 4.85, 5.12, "accent")
    s.steps(east, 0.32, w=1.6, top=0.25, n=1)            # concrete stoop
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Log office cabin eave 2.7 m, steep gable ridge 4.7 m; narrow canopy 2.58 m; separate sign to 6.5 m (photo proportion; Overture height 3.45 m).')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage-5 fix round pending independent re-judge; COMPLEX-INCOMPLETE office only, 13-building motor court unmodelled (see README)"}))
