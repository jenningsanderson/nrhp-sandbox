#!/usr/bin/env python3
"""Black and Orange Cabins (100005191), 37000 Business Rte. I 80, Fort
Bridger. NPS Text+Photos PDFs NOT digitized (pdfhost returns placeholder);
substitute evidence used and labelled: Wyoming SHPO/WYDOT Lincoln Highway
tour booklet (two long wooden buildings each of four cabins with adjoining
carports, c.1926-39 garage camp, restored 2009), NRHP listing summary
(five contributing properties incl. two four-unit cabin buildings), and
2022 Wikimedia Commons photo (orange horizontal siding, black trim,
false-front office with NEW CABINS sign, recessed porch, large front
window, green shed roofs, cabin rows with alternating carports behind).
Complex: only the matched building modelled -- top candidate 02e15a4f,
2.2 m from NRHP point, score 37.8, L-plan 89.4 m2 east of the two cabin
rows (candidates 55aa969c/ac90992c, 108/110 m2 long rows, flagged
unmodelled); modelled as the false-front office building in the photo,
identity provisional (see README gaps). Local x east, y north.
Origin = footprint ring vertex-mean."""
FOOTPRINTS=[
 {'gersId': '02e15a4f-8329-4e07-a649-a5b1e11ada88', 'version': 2, 'outline': [[-110.3890858, 41.3179427], [-110.3890863, 41.3179867], [-110.3891679, 41.3179861], [-110.3891667, 41.3178886], [-110.3890548, 41.3178894], [-110.3890555, 41.3179429], [-110.3890858, 41.3179427]]},
]
import math, sys
from pathlib import Path
REF="100005191"; NAME="Black and Orange Cabins"
GERS="02e15a4f-8329-4e07-a649-a5b1e11ada88"
ANG=0.0; EAVE=3.1; TOTAL=5.0
WALL=[0.93, 0.63, 0.43, 1]; ROOF=[0.22, 0.35, 0.28, 1]; ACCENT=[0.1, 0.1, 0.1, 1]; TEXTURE="clapboard"
ANCHOR=(-110.38910039999999,41.31793987142857)
WKB="01030000000100000007000000a29520c8e6985bc04040ad58b2a84440967439cae6985bc00f88c6c9b3a84440cbc97a20e8985bc0920abec4b3a844404e4c721be8985bc0b862da92b0a8444084961a46e6985bc05e5f9099b0a844400d350a49e6985bc069bf5a5ab2a84440a29520c8e6985bc04040ad58b2a84440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(-0.9, -0.2)

    # Stage 5 (judge fixes 2-4): narrow false-front office dominates; the
    # footprint's east L leg is kept (footprint fit) but demoted to a low,
    # blank orange annex -- no invented front/side windows or door -- so
    # the photographed blank side wall reads. Cabin rows are other GERS
    # resources, still flagged unmodelled in README (judge fix 1 skipped:
    # identity/cabin-row modelling is a coordinator match decision).
    s.walls(-5.6, 1.2, -5.7, 5.2, 0, 3.1)
    s.roof_shed_v(-5.6, 1.2, -5.7, 5.2, 3.45, 3.05, over=0.25)
    s.walls(1.2, 3.8, -5.6, 0.3, 0, 2.4)                    # blank annex leg
    s.roof_shed_v(1.2, 3.8, -5.6, 0.3, 2.62, 2.42, over=0.22)
    # False front: sign parapet full width; below, recessed porch in the
    # left third (back wall set in, black post, porch ceiling + deck) and
    # the single large multi-light window to the right (photo).
    s.box(-5.6, 1.2, -5.85, -5.45, 3.0, 5.0, "wall")        # sign parapet
    s.box(-2.9, 1.2, -5.85, -5.45, 0, 3.05, "wall")         # front right of porch
    s.box(-5.6, -2.9, -4.95, -4.65, 0, 3.05, "wall")        # recessed porch back
    s.box(-3.05, -2.85, -5.85, -4.65, 0, 3.05, "wall")      # porch jamb
    s.box(-5.75, -5.45, -5.95, -5.65, 0, 3.05, "accent")    # porch post
    s.box(-5.7, -2.8, -5.95, -4.6, 2.92, 3.08, "accent")    # porch ceiling
    s.box(-5.6, -2.85, -6.15, -4.6, 0, 0.2, "trim")         # porch deck
    s.box(-5.02, -3.88, -5.1, -4.9, 0.15, 2.45, "accent")  # porch door, proud of recess back
    s.box(-4.85, -4.05, -5.14, -5.08, 1.55, 2.25, "trim")  # door glazing
    s.win(((-2.45, -5.85), (0.85, -5.85)), 0.5, 2.7, 1.05, 2.55)
    s.box(-2.62, 1.02, -5.98, -5.88, 0.88, 1.02, "accent")  # window sill board
    for x in (-4.2, -1.2):                                   # small rear windows
        s.win(((x - 0.7, 5.2), (x + 0.7, 5.2)), 0.5, 0.95, 1.25, 2.35)
    s.cyl(0.65, -3.4, 0.13, 3.15, 4.25, mat="trim", seg=8)  # stove pipe, photo position

    # Sign lettering as black block letters on the parapet (photo:
    # NEW / CABINS / $1.00 UP), 3x5 pixel font, proud of the face.
    FONT = {
        "N": ["#.#", "##.#", "#.##", "#.#", "#.#"], "E": ["###", "#..", "##.", "#..", "###"],
        "W": ["#.#", "#.#", "#.#", "###", "#.#"], "C": [".##", "#..", "#..", "#..", ".##"],
        "A": [".#.", "#.#", "###", "#.#", "#.#"], "B": ["##.", "#.#", "##.", "#.#", "##."],
        "I": ["###", ".#.", ".#.", ".#.", "###"], "S": [".##", "#..", ".#.", "..#", "##."],
        "$": [".#.", "###", "##.", ".##", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"],
        ".": ["...", "...", "...", "...", ".#."], "0": ["###", "#.#", "#.#", "#.#", "###"],
        "U": ["#.#", "#.#", "#.#", "#.#", "###"], "P": ["##.", "#.#", "##.", "#..", "#.."],
        " ": ["...", "...", "...", "...", "..."]}
    def sign(text, x0, z_top, cell):
        x = x0
        for ch in text:
            for r, row in enumerate(FONT[ch]):
                for c, px in enumerate(row):
                    if px == "#":
                        s.box(x + c * cell, x + (c + 1) * cell - 0.015, -5.97, -5.87,
                              z_top - (r + 1) * cell, z_top - r * cell - 0.015, "accent")
            x += 4 * cell
    sign("NEW", -4.05, 4.92, 0.17)
    sign("CABINS", -5.25, 3.98, 0.17)
    sign("$1.00 UP", -2.75, 3.02, 0.085)

    # Black corner boards / parapet cap; peach-orange siding via WALL.
    for x in (-5.6, 1.2):
        s.box(x - 0.11, x + 0.11, -5.92, -5.38, 0, 5.0, "accent")
    s.box(-5.72, 1.32, -5.92, -5.38, 4.9, 5.05, "accent")
    s.band(-5.6, 1.2, -5.7, 5.2, 0, 0.28, mat="accent", off=0.05)
    s.band(1.2, 3.8, -5.6, 0.3, 2.22, 2.4, mat="accent", off=0.06)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Matched (office) building: eave 3.1 m, false-front parapet 5.0 m, blank east annex leg 2.4 m (2022 Wikimedia photo proportions; Overture height 3.59 m).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                 "heldReason":"stage-3 judge HELD; stage-5 fix round pending rejudge; anchor unverified (see README/JUDGE)"}))
