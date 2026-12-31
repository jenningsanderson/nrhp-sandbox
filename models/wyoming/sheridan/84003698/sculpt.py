#!/usr/bin/env python3
"""Clearmont Jail, Water St, Clearmont (84003698).
Evidence: nomination Section 7 + verbal boundary and 1982/83 Photos
(front, view to northwest) viewed. 1922 solid steel/concrete jail,
12 ft wide x 14 ft 4 in long x 9 ft high, walls 5.5 in, rough painted
concrete overall, gable roof, front barred door 2 ft 10 in x 6 ft 8 in
flanked by two barred windows 1 ft 5 in x 2 ft 7 in, hallway + two
cells inside; frame additions demolished 1983.
Match REASSIGNED: nearest 1c9f6abe (184.9 m2) rejected - an order of
magnitude larger than the 16.0 m2 jail. Chosen 820fe7b7 (19.3 m2) is
named 'Clearmont Jail' in Overture/OSM, sits behind/north-east of the
named Clearmont Town Hall footprint as the nomination describes, and
its rotated rectangle is close to the documented plan (outline ~20%
oversize, footprintProblem flagged). Front faces south-east.
u=along front (ESE), v=into building (NNE). No arguments."""
FOOTPRINTS=[
 {'gersId': '820fe7b7-3d8f-4ede-aa72-bd2c9fd21806', 'version': 1, 'outline': [[-106.3800503, 44.6393328], [-106.3801037, 44.6393493], [-106.3801248, 44.6393148], [-106.3800714, 44.6392983], [-106.3800503, 44.6393328]]},
]
import math, sys
from pathlib import Path

REF = "84003698"; NAME = "Clearmont Jail"
GERS = "820fe7b7-3d8f-4ede-aa72-bd2c9fd21806"
ANG = -23.4; EAVE = 2.45; TOTAL = 2.74  # 9 ft documented total
WALL = [0.79, 0.77, 0.72, 1]; ROOF = [0.56, 0.54, 0.51, 1]  # rough light painted concrete
ACCENT = [0.16, 0.16, 0.18, 1]; TEXTURE = "stucco"  # accent=steel bars/door
ANCHOR = (-106.38008755, 44.6393238)
WKB = "0103000000010000000500000070557ebe52985ac04ba13da8d5514640ac25789e53985ac0391ca732d65146408219f8f653985ac0a5ec3e11d55146404749fe1653985ac0b771d586d451464070557ebe52985ac04ba13da8d5514640"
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
    s.B.c = s.T(0, 0)
    # Stage 5 (judge fixes 2-5): EXACT documented plan 12 ft wide x
    # 14 ft 4 in long (3.66 x 4.37 m; stage 3 was 3.8 x 4.1 m) and
    # 9 ft (2.74 m) total height, inside the reassigned oversize
    # outline (footprintProblem too-big kept honest, anchor
    # unverified). Low gable, minimal overhang, so the front reads
    # near-flat/parapet-like as in the 1982/83 photos; vent shrunk
    # to photo scale (small cap just above ridge).
    s.walls(-1.83, 1.83, -2.18, 2.18, 0, EAVE)
    s.roof_gable(-1.83, 1.83, -2.18, 2.18, EAVE, TOTAL, axis="v", over=0.06)
    s.cyl(0.0, 0.9, 0.11, 2.58, 2.88, mat="accent", seg=10)      # roof vent (photo)
    s.cone(0.0, 0.9, 0.17, 2.88, 2.98, mat="accent", seg=10)
    # Front openings: barred door 2'10" x 6'8" (0.86 x 2.03 m) and
    # two barred windows. Stated window size 1'5" x 2'7" conflicts
    # with the photographs, where they read wide and high; modelled
    # 0.62 x 0.55 m high-set per photo aspect, conflict recorded in
    # README. No rear window (stage-3 invention removed); side/rear
    # elevations plain. No base band or steps (unsupported, removed).
    F = ((-1.83, -2.18), (1.83, -2.18))
    s.win(F, 0.5, 0.86, 0.0, 2.03, "door", mat="accent")
    for t in (0.2, 0.8):
        s.win(F, t, 0.62, 1.55, 2.10, mat="roof")
    # Dense barred grilles (front + hinge-detail photos): door
    # verticals + horizontals, window grids, heavy door hinges.
    for du in (-0.36, -0.24, -0.12, 0.0, 0.12, 0.24, 0.36):
        s.box(du - 0.018, du + 0.018, -2.33, -2.28, 0.04, 2.0, "accent")
    for hh in (0.35, 0.75, 1.15, 1.55, 1.92):
        s.box(-0.42, 0.42, -2.33, -2.28, hh - 0.018, hh + 0.018, "accent")
    for hh in (0.55, 1.45):                                      # heavy strap hinges
        s.box(0.30, 0.52, -2.34, -2.27, hh - 0.07, hh + 0.07, "accent")
    for cu in (-1.10, 1.10):
        for du in (-0.24, -0.12, 0.0, 0.12, 0.24):
            s.box(cu + du - 0.015, cu + du + 0.015, -2.33, -2.28, 1.55, 2.10, "accent")
        for hh in (1.70, 1.88):
            s.box(cu - 0.30, cu + 0.30, -2.33, -2.28, hh - 0.015, hh + 0.015, "accent")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Concrete jail 12x14'4 ft, exact 12x14ft4 plan, eave 2.45 m, gable ridge 2.74 m (9 ft documented), small vent to 2.98 m; reassigned to named footprint, outline oversize.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage-3 mean 2.6, stage-5 PENDING-REJUDGE; reassigned to named Clearmont Jail footprint (nearest rejected as oversize), outline ~20% larger than documented plan (footprintProblem too-big), anchor unverified"}))
