#!/usr/bin/env python3
"""Worland House, 520 Culbertson Ave, Worland (86000310).
Evidence: nomination Section 7 + addendum and Photos 1/3/5 (1984) read/viewed.
One-storey 1917/18 Craftsman bungalow, rectangular plan, low front gable
facing north, full-width enclosed-glass front porch (N) on raised concrete
block basement, paired square Tuscan columns on stick-ornament bases,
clapboard, wide unenclosed eaves/exposed rafters+beams, gable extensions
E (larger) and W, prominent exterior brick chimney E, full-width enclosed
rear porch (S). Match: nearest candidates c883cc12 (61 m2), d31f6561
(103 m2), 98deaf9d (120 m2) REJECTED as too small/fragmented neighbours;
reassigned to 4ea03f9c (195.8 m2, 11.5 x 19.6 m, 13.5 m E of NRHP point):
size fits 1,846 sq ft above-grade record and long side elevation in
Photo 5, easternmost candidate toward published coords 44.01451,-107.961525.
Identity moderate confidence, anchor unverified. u=east, v=north, front +v.
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': '4ea03f9c-8ad9-402b-bbbd-40fd2ccc98d4', 'version': 4, 'outline': [[-107.9619924, 44.0145942], [-107.9621304, 44.0145918], [-107.9621254, 44.014446], [-107.9620627, 44.0144471], [-107.9620616, 44.0144173], [-107.9620029, 44.0144184], [-107.9620038, 44.0144428], [-107.9619873, 44.0144431], [-107.9619924, 44.0145942]]},
]
import math, sys
from pathlib import Path

REF = "86000310"; NAME = "Worland House"
GERS = "4ea03f9c-8ad9-402b-bbbd-40fd2ccc98d4"
ANG = 0; EAVE = 3.7; TOTAL = 5.35
WALL = [0.82, 0.78, 0.68, 1]; ROOF = [0.32, 0.29, 0.26, 1]
ACCENT = [0.55, 0.28, 0.2, 1]; TEXTURE = "clapboard"  # accent=brick chimney, glazing=roof-dark
ANCHOR = (-107.96203987777778, 44.01448832222222)
WKB = "010300000001000000090000000940924891fd5ac00bdb0539de014640329f628b93fd5ac017e5e324de014640a9e9697693fd5ac06dc7d45dd9014640e54c6e6f92fd5ac0d2020f67d9014640322fd16a92fd5ac091ff136dd80146400f8a9c7491fd5ac0f63a4e76d80146402de8627891fd5ac0d2d4fc42d9014640b62a2e3391fd5ac091138145d90146400940924891fd5ac00bdb0539de014640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    s.B.c = s.T(-1.5, 2.0)
    # Stage-5 massing rebuild: house body between two distinct full-width
    # porch volumes, all inside the footprint rectangle (front porch
    # v 8.6..11.6, house v -1.6..8.6, rear porch v -4.7..-1.6, plus the
    # footprint rear leg v -7.9..-4.7 as rear-porch projection/basement).
    s.walls(-7.0, 3.9, -1.6, 8.6, 0, EAVE)                        # house body
    s.roof_gable(-7.0, 3.9, -4.7, 11.6, EAVE, TOTAL, axis="v", over=0.55)  # front gable N, eaves trimmed
    # Front enclosed porch (full width, distinct volume): solid clapboard
    # skirt below sliding glass, plain lintel, stick-ornament bases with
    # paired square Tuscan columns at corners + either side of entrance.
    s.walls(-7.0, 3.9, 8.6, 11.6, 0, 1.05, sides="NEW")           # porch skirt/bases zone
    s.seg((-7.0, 11.6), (3.9, 11.6), 3.28, 3.62, "trim", off=0.06)  # continuous lintel
    s.seg((-7.0, 11.6), (-7.0, 8.6), 3.28, 3.62, "trim", off=0.06)
    s.seg((3.9, 8.6), (3.9, 11.6), 3.28, 3.62, "trim", off=0.06)
    # Offset entrance (west of centre): door + sidelights, 5-light sliding
    # glass east of door, 2-light west (addendum).
    s.win(((-7.0, 11.6), (3.9, 11.6)), 0.42, 1.05, 0.55, 3.2, "door", mat="roof")
    for t in (0.355, 0.485):
        s.win(((-7.0, 11.6), (3.9, 11.6)), t, 0.34, 0.7, 3.1, mat="roof")  # sidelights
    s.win(((-7.0, 11.6), (3.9, 11.6)), 0.72, 3.6, 1.15, 3.25, mat="roof")  # 5-light sliding E
    s.win(((-7.0, 11.6), (3.9, 11.6)), 0.17, 2.2, 1.15, 3.25, mat="roof")  # 2-light sliding W
    for cu in (-6.65, -3.05, -0.95, 3.55):                        # 4 stick-ornament bases
        s.box(cu - 0.34, cu + 0.34, 11.28, 11.92, 0, 1.05, "trim")
        s.box(cu - 0.4, cu + 0.4, 11.24, 11.96, 0.92, 1.08, "trim")  # base cap
        for du in (-0.17, 0.17):                                  # paired square columns
            s.box(cu + du - 0.11, cu + du + 0.11, 11.49, 11.71, 1.05, 3.35, "trim")
    # Porch side glass (3-light sliding E and W ends of porch).
    s.win(((3.9, 8.6), (3.9, 11.6)), 0.5, 2.2, 1.15, 3.25, mat="roof")
    s.win(((-7.0, 11.6), (-7.0, 8.6)), 0.5, 2.2, 1.15, 3.25, mat="roof")
    # Rear full-width enclosed porch: lower shed roof sloping south from
    # house eaves, casement band on south face, rear projection leg.
    s.walls(-7.0, 3.9, -4.7, -1.6, 0, 2.85, sides="SEW")
    s.B.roof_quad("roof", (s.T(-7.35, -5.05), 2.72), (s.T(4.25, -5.05), 2.72),
                  (s.T(4.25, -1.35), 3.55), (s.T(-7.35, -1.35), 3.55))
    s.walls(-1.7, 3.0, -7.9, -4.7, 0, 2.6)                        # rear projection (footprint leg)
    s.roof_shed_v(-1.7, 3.0, -7.9, -4.7, 2.5, 2.95, over=0.35)
    for t in (0.14, 0.32, 0.68, 0.86):                            # rear casements flanking back door
        s.win(((-7.0, -4.7), (3.9, -4.7)), t, 1.25, 1.1, 2.65, mat="roof")
    s.win(((-7.0, -4.7), (3.9, -4.7)), 0.5, 1.05, 0.5, 2.7, "door", mat="roof")  # back door + sidelight zone
    for t in (0.25, 0.55, 0.82):
        s.win(((-1.7, -7.9), (3.0, -7.9)), t, 1.1, 1.05, 2.4, mat="roof")
    # Cross-gable bays deepened (stage 5): east larger (1.5 m projection),
    # west smaller (1.2 m), each with documented windows.
    s.walls(3.9, 5.4, -0.6, 4.6, 0, 3.4)                          # east bay
    s.roof_gable(3.9, 5.4, -0.6, 4.6, 3.4, 4.8, axis="u", over=0.45)
    s.walls(-8.2, -7.0, 0.2, 3.8, 0, 3.4)                         # west bay
    s.roof_gable(-8.2, -7.0, 0.2, 3.8, 3.4, 4.6, axis="u", over=0.45)
    s.win(((5.4, -0.6), (5.4, 4.6)), 0.5, 2.6, 1.25, 3.15, mat="roof")   # east bay large window
    s.win(((3.9, 4.6), (5.4, 4.6)), 0.5, 0.95, 1.35, 3.0, mat="roof")    # bay north window
    s.win(((5.4, -0.6), (3.9, -0.6)), 0.5, 0.95, 1.35, 3.0, mat="roof")  # bay south window
    s.win(((-8.2, 0.2), (-8.2, 3.8)), 0.5, 1.5, 1.3, 3.1, mat="roof")     # west bay window
    # Prominent exterior brick chimney east, flanked by 4-over-1 windows.
    s.box(3.85, 4.8, 6.1, 7.25, 0, 6.0, "accent")
    s.box(3.78, 4.87, 6.03, 7.32, 5.82, 6.05, "trim")             # chimney cap
    s.win(((3.9, -1.6), (3.9, 8.6)), 0.68, 0.95, 1.35, 3.1, mat="roof")  # flanker S of chimney
    s.win(((3.9, -1.6), (3.9, 8.6)), 0.93, 0.95, 1.35, 3.1, mat="roof")  # flanker N (porch side)
    # West elevation sequence: window between porch and bay, two above the
    # shed basement addition, shed addition + secondary basement door.
    s.win(((-7.0, 8.6), (-7.0, -1.6)), 0.22, 0.95, 1.35, 3.1, mat="roof")  # between porch and bay
    s.win(((-7.0, 8.6), (-7.0, -1.6)), 0.82, 0.95, 1.6, 3.15, mat="roof")  # above shed addition
    s.win(((-7.0, 8.6), (-7.0, -1.6)), 0.95, 0.95, 1.6, 3.15, mat="roof")
    s.walls(-7.95, -7.0, -2.9, -0.3, 0, 1.55, sides="NSW")        # west shed-roof basement addition
    s.B.roof_quad("roof", (s.T(-8.15, -3.05), 1.62), (s.T(-6.95, -3.05), 1.95),
                  (s.T(-6.95, -0.15), 1.95), (s.T(-8.15, -0.15), 1.62))
    s.win(((-7.95, -2.9), (-7.95, -0.3)), 0.5, 1.1, 0.55, 1.4, mat="roof")  # shed window W
    s.win(((-7.95, -2.9), (-7.0, -2.9)), 0.5, 0.85, 0.1, 1.45, "door", mat="roof")  # basement door S
    # Raised light concrete-block basement (trim, not near-black), beams, steps.
    s.band(-7.0, 3.9, -4.7, 11.6, 0, 0.9, mat="trim", off=0.09)
    s.band(-1.7, 3.0, -7.9, -4.7, 0, 0.8, mat="trim", off=0.09)
    s.brackets(((-7.0, 11.6), (3.9, 11.6)), EAVE - 0.08, n=6)     # six exposed gable beams N
    s.brackets(((5.4, -0.6), (5.4, 4.6)), 3.38, n=4)              # east bay face-rafter beams
    s.brackets(((-8.2, 0.2), (-8.2, 3.8)), 3.38, n=4)             # west bay beams
    s.brackets(((-7.0, -4.7), (3.9, -4.7)), 2.78, n=6)            # rear porch beams
    s.steps(((-7.0, 11.6), (3.9, 11.6)), 0.42, w=1.9, top=0.55, n=3)  # steps at offset door
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Raised light concrete-block basement 0.9 m, eave 3.7 m, main ridge 5.35 m, brick chimney 6.05 m, distinct full-width front/rear porches, from Photos 1/3/5 proportion and >9 ft ceilings.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; reassigned to 4ea03f9c by size/long-elevation convergence, identity provisional/moderate, anchor unverified"}))
