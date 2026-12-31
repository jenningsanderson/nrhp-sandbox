#!/usr/bin/env python3
"""Sculpt Nativity of Our Lord Chapel (80004582), Ouzinkie, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
confident name match; footprintProblem=too-small (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at 12.5 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "80004582"; NAME = 'Nativity of Our Lord Chapel'
GERS = "c80356fa-27a6-4f1e-aa1a-9b97433dac8c"
ANG = 12.5; EAVE = 3.6; TOTAL = 8.8
WALL = [0.93, 0.92, 0.88, 1]; ROOF = [0.28, 0.25, 0.22, 1]
ACCENT = [0.18, 0.16, 0.14, 1]; TEXTURE = "clapboard"
ANCHOR = (-152.500131825, 57.9231482)
WKB = "0103000000010000000500000071a13c3d001063c01a5245f12af64c408e55ef15021063c04ac274102af64c40973ac8eb011063c0620a7b7f28f64c4095d6df12001063c0329a4b6029f64c4071a13c3d001063c01a5245f12af64c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c80356fa-27a6-4f1e-aa1a-9b97433dac8c', 'version': 1, 'outline': [[-152.500029, 57.923186], [-152.500255, 57.923159], [-152.500235, 57.923111], [-152.500009, 57.923138], [-152.500029, 57.923186]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Stage-5 fix: stretched from footprint-compressed 13.6 m to the
    # documented segment lengths W->E 10'4" / 33'6" / 11'7" (3.15 /
    # 10.21 / 3.53 m, total 16.9 m) and widths 11'3" / 18' / 13'4"
    # (3.43 / 5.49 / 4.06 m). The 13.7 m footprint is too small, so the
    # ends overhang it deliberately. Relocated bell gateway at the front
    # gate is outside the footprint and remains unmodelled (noted).
    s.walls(-8.45, -5.30, -1.72, 1.72, 0, 3.1, sides="NSW")    # vestibule
    s.roof_gable(-8.45, -5.30, -1.72, 1.72, 3.1, 5.2, axis="u", over=0.3)
    s.walls(-5.30, 4.91, -2.74, 2.74, 0, EAVE)                 # nave
    s.roof_gable(-5.30, 4.91, -2.74, 2.74, EAVE, 6.4, axis="u", over=0.35)
    s.walls(4.91, 8.44, -2.03, 2.03, 0, 3.3, sides="NES")      # altar
    s.roof_gable(4.91, 8.44, -2.03, 2.03, 3.3, 5.6, axis="u", over=0.3)
    # Octagonal oriel + onion dome + three-bar cross over the nave.
    s.cyl(-0.2, 0.0, 1.55, 5.6, 7.0, "wall", seg=8)
    s.win(((-0.95, -1.55), (0.55, -1.55)), 0.5, 0.75, 5.95, 6.8, "arch")
    s.win(((0.55, 1.55), (-0.95, 1.55)), 0.5, 0.75, 5.95, 6.8, "arch")
    s.cone(-0.2, 0.0, 1.85, 7.0, 7.9, "roof", seg=12)
    s.cone(-0.2, 0.0, 1.05, 7.9, TOTAL, "roof", seg=12)
    s.box(-0.26, -0.14, -0.06, 0.06, TOTAL, TOTAL + 1.3, "trim")
    s.box(-0.55, 0.15, -0.05, 0.05, TOTAL + 0.9, TOTAL + 1.0, "trim")
    s.box(-0.42, 0.02, -0.05, 0.05, TOTAL + 0.45, TOTAL + 0.54, "trim")
    # Openings: entry door, vestibule side windows, four regular nave
    # windows per side on the lengthened nave, altar windows.
    s.win(((-8.45, -1.72), (-8.45, 1.72)), 0.5, 1.1, 0.2, 2.3, "door")
    s.win(((-8.45, -1.72), (-5.30, -1.72)), 0.5, 0.85, 1.1, 2.6)
    s.win(((-5.30, 1.72), (-8.45, 1.72)), 0.5, 0.85, 1.1, 2.6)
    for t in (0.14, 0.38, 0.62, 0.86):
        s.win(((-5.30, -2.74), (4.91, -2.74)), t, 0.95, 1.1, 2.9)
        s.win(((4.91, 2.74), (-5.30, 2.74)), t, 0.95, 1.1, 2.9)
    s.win(((4.91, -2.03), (8.44, -2.03)), 0.5, 0.9, 1.1, 2.7)
    s.win(((8.44, 2.03), (4.91, 2.03)), 0.5, 0.9, 1.1, 2.7)
    s.win(((8.44, -2.03), (8.44, 2.03)), 0.5, 0.9, 1.2, 2.8, "arch")
    # Materials: dark corner boards, foundation skirts all segments, steps.
    for u, v in ((-5.30, -2.74), (-5.30, 2.74), (4.91, -2.74), (4.91, 2.74),
                 (8.44, -2.03), (8.44, 2.03)):
        s.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, 0, EAVE, "accent")
    s.band(-8.45, -5.30, -1.72, 1.72, 0, 0.4, mat="accent", off=0.05)
    s.band(-5.30, 4.91, -2.74, 2.74, 0, 0.4, mat="accent", off=0.05)
    s.band(4.91, 8.44, -2.03, 2.03, 0, 0.4, mat="accent", off=0.05)
    s.steps(((-8.45, -1.72), (-8.45, 1.72)), 0.5, w=1.6, top=0.35, n=2)
    s.chimney(3.4, 0.0, 5.6, 6.9, 0.32, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.6 m / total 8.8 m. White siding, dark trim, dark shingle roofs, dark onion dome. Documented segments 10\'4"/33\'6"/11\'7" (total 16.9 m) overhang the too-small 13.7 m footprint; gate bell tower unmodelled.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-small"}))
