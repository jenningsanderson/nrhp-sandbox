#!/usr/bin/env python3
"""Carnegie Public Library (Johnson County Library), 90 N. Main, Buffalo (76001949).
Evidence: Section 7 + Photos 1-2 (east front). 1909 Neoclassical native
stone, main floor over finished basement, entry steps to main floor,
quoins of contrasting colour, cut-stone lintels, stucco in east gable.
Photo: inset central portico with two round columns, double door +
transom/sidelights, JOHNSON COUNTY LIBRARY frieze, large diamond-transom
windows flanking, hip roof, semicircular bay on north side toward west.
Match: top candidate fe49043b 'Jim Gatchell Memorial Museum' point-in-
footprint score 90; footprintProblem: 696 m2 merged museum complex -
later museum additions south/east/west are inside the outline and are
NOT modelled; original library block modelled in NE portion (east front
x=6.1, north bay arc in outline), split estimated, anchor unverified.
u east (front), v north. Origin = footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': 'fe49043b-fb1c-41fe-be8f-d8d249bd6f84', 'version': 2, 'outline': [[-106.6998316, 44.3478279], [-106.6998263, 44.3479133], [-106.6999966, 44.3479171], [-106.6999966, 44.3479488], [-106.6999215, 44.3479459], [-106.6999228, 44.3479603], [-106.6998974, 44.3479593], [-106.699892, 44.3480255], [-106.6999121, 44.3480265], [-106.6999094, 44.3480476], [-106.6999657, 44.3480495], [-106.6999738, 44.34806], [-106.6999845, 44.3480725], [-106.7000234, 44.3480802], [-106.7000476, 44.3480744], [-106.700069, 44.3480619], [-106.7000797, 44.3480456], [-106.7001334, 44.3480476], [-106.7001535, 44.3477531], [-106.6999014, 44.3477426], [-106.6998974, 44.3478289], [-106.6998316, 44.3478279]]},
]
import math, sys
from pathlib import Path
REF = "76001949"; NAME = 'Carnegie Public Library'
GERS = "fe49043b-fb1c-41fe-be8f-d8d249bd6f84"
ANG = 0; EAVE = 4.6; TOTAL = 7.1
WALL = [0.66, 0.6, 0.52, 1]; ROOF = [0.43, 0.41, 0.39, 1]; ACCENT = [0.2, 0.23, 0.22, 1]; TEXTURE = "stone"
ANCHOR = (-106.69996836666667, 44.34797088095238)
WKB = "0103000000010000001600000045ad7a0acaac5ac07491e79f852c46405dd83ff4c9ac5ac0f6ab4a6c882c4640eb138abeccac5ac00d1c2b8c882c4640eb138abeccac5ac05a571696892c46401b118c83cbac5ac07ea3c27d892c464062eeff88cbac5ac036678ef6892c46408ce3761ecbac5ac066eb2aee892c4640daaed007cbac5ac047567e198c2c4640c8e41e5ccbac5ac018d2e1218c2c46406ecacb50cbac5ac0c4b9e1d28c2c46409874ef3cccac5ac0d0f1d1e28c2c4640a3c3e85eccac5ac0db85e63a8d2c46403ecdc98bccac5ac08811c2a38d2c4640d35bf22ecdac5ac04cb159e48d2c46402ce97294cdac5ac09449b2b38d2c464061fc34eecdac5ac0e7bdd64a8d2c4640fc05161bceac5ac023c21ac28c2c464096f551fcceac5ac0c4b9e1d28c2c4640842ba050cfac5ac093ca6f2c832c46402ddb3d2fcbac5ac087365bd4822c46408ce3761ecbac5ac0450d4ba8852c464045ad7a0acaac5ac07491e79f852c4640"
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
    # Stage 5: modelled 1909 block shortened (west end -12.5 -> -8.0) so the
    # east front is the hero elevation; later museum additions west/south in
    # the merged 696 m2 outline stay UNMODELLED and flagged, not stretched.
    s.walls(-8.0, 6.1, -2.7, 8.6, 0, 4.6)               # original stone block (split estimated)
    s.roof_hip(-8.0, 6.1, -2.7, 8.6, 4.6, 7.1, inset=4.2, over=0.45)
    s.roof_gable(2.4, 6.5, -0.3, 6.2, 4.55, 6.6, axis="u", over=0.3, gable="trim")  # full central pediment, stucco tympanum
    s.cyl(-4.4, 8.6, 3.0, 0, 3.2, mat="wall", seg=14)    # semicircular north bay (outline arc)
    s.cyl(-4.4, 8.6, 3.18, 3.05, 3.32, mat="trim", seg=14)  # bay cornice ring
    s.cone(-4.4, 8.6, 3.3, 3.32, 4.3, mat="roof", seg=14) # curved bay roof
    # Stage 2 openings/features.
    east = ((6.1, 8.6), (6.1, -2.7))
    for t in (0.16, 0.84):                               # large flanking windows + diamond transoms
        s.win(east, t, 1.8, 1.65, 3.6)
        s.B.poly(s.T(*east[0]), s.T(*east[1]), t, 1.8,
                 [(0, 4.28), (.5, 3.88), (0, 3.62), (-.5, 3.88)], "trim", 0.06)
        s.B.poly(s.T(*east[0]), s.T(*east[1]), t, 1.55,
                 [(0, 4.2), (.5, 3.9), (0, 3.68), (-.5, 3.9)], "accent", 0.09)
    s.box(6.08, 6.18, 1.75, 4.15, 0.7, 4.15, "accent")   # recessed portico shadow, door bay only
    s.win(east, 0.5, 1.9, 0.75, 3.1, "door")             # double entry door
    s.win(east, 0.5, 2.0, 3.28, 4.08)                    # transom over door
    for t in (0.335, 0.665):
        s.win(east, t, 0.6, 1.2, 3.65)                   # sidelights
    for v in (1.05, 4.85):
        s.column(6.75, v, 0.7, 4.35, r=0.28, mat="trim")  # two round portico columns, proud of front
    for t in (0.16, 0.5, 0.84):
        s.win(east, t, 1.1, 0.25, 1.05)                  # basement windows
    north = ((-8.0, 8.6), (6.1, 8.6)); south = ((6.1, -2.7), (-8.0, -2.7))
    for t in (0.82, 0.94):
        s.win(north, t, 1.4, 1.7, 3.9)
    for t in (0.2, 0.48, 0.76):
        s.win(south, t, 1.4, 1.7, 3.9)
    for u in (-6.6, -4.4, -2.2):
        s.win(((u - 0.7, 11.55), (u + 0.7, 11.55)), 0.5, 1.0, 1.6, 3.3)  # bay windows
    # Stage 3 materials/refinement.
    s.band(-8.0, 6.1, -2.7, 8.6, 4.18, 4.6, mat="trim", off=0.18)   # entablature/frieze, continuous
    s.box(6.1, 6.36, -0.6, 6.5, 3.98, 4.38, "trim")      # JOHNSON COUNTY LIBRARY frieze band
    for i in range(17):
        s.box(6.36, 6.44, -0.15 + i * 0.38, 0.05 + i * 0.38, 4.06, 4.3, "accent")  # relief letters
    s.band(-8.0, 6.1, -2.7, 8.6, 0, 1.25, mat="wall", off=0.05)     # raised basement, same native stone
    for u, v in [(6.1, 8.6), (6.1, -2.7), (-8.0, 8.6), (-8.0, -2.7)]:  # cut-stone quoins, near-flush
        for i in range(4):
            s.box(u - 0.23, u + 0.23, v - 0.23, v + 0.23, 1.4 + i * 0.72, 1.78 + i * 0.72, "trim")
    s.steps(east, 0.5, w=3.2, top=0.75, n=4)             # entry steps to main floor
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Native-stone library: raised basement + main floor, eave 4.6 m (Overture 4.64 m), hip ridge 7.1 m, front pediment 6.6 m.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage-5 fix round pending independent re-judge; later museum additions in merged footprint unmodelled/flagged (see README)"}))
