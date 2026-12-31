#!/usr/bin/env python3
"""Sculpt Rika's Landing Roadhouse (76000364), Big Delta, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
confident name match; footprintProblem=too-big (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at 5.3 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "76000364"; NAME = "Rika's Landing Roadhouse"
GERS = "730a01e2-0320-4b63-bcdf-e397a3207ec5"
ANG = 5.3; EAVE = 6.0; TOTAL = 10.2
WALL = [0.34, 0.23, 0.13, 1]; ROOF = [0.3, 0.26, 0.22, 1]
ACCENT = [0.15, 0.19, 0.23, 1]; TEXTURE = "clapboard"
ANCHOR = (-145.84093062857144, 64.15518664285715)
WKB = "010300000001000000080000002d98f8a3e83a62c01a4e999bef09504094f2ff4fea3a62c0de324c12f0095040a235502aeb3a62c02d1e83baed095040d09a1f7fe93a62c033993b44ed095040a7913b11e93a62c0b6a2cd71ee0950406635b808e73a62c0b6ea84e1ed0950409c4b169ce63a62c0e5f5bb0bef0950402d98f8a3e83a62c01a4e999bef095040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '730a01e2-0320-4b63-bcdf-e397a3207ec5', 'version': 1, 'outline': [[-145.840899, 64.155249], [-145.841103, 64.155278], [-145.841207, 64.155135], [-145.841003, 64.155107], [-145.840951, 64.155179], [-145.840702, 64.155144], [-145.840651, 64.155215], [-145.840899, 64.155249]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Stage-5 fix: wings shrunk from footprint-inflated masses to the
    # documented 40x75 ft (12.2x22.9 m) L inside the polygon: main wing
    # 8.0 m wide x 12.2 m, second wing 14.8x7.0 m, overall 22.8x12.2 m.
    # 48-degree gables: main ridge 10.2 m, second ridge 9.9 m.
    s.walls(-11.4, -3.4, -6.1, 6.1, 0, EAVE)                   # main wing
    s.roof_gable(-11.4, -3.4, -6.1, 6.1, EAVE, TOTAL, axis="v", over=0.35)
    s.walls(-3.4, 11.4, -6.1, 0.9, 0, EAVE, sides="NES")       # second wing
    s.roof_gable(-3.4, 11.4, -6.1, 0.9, EAVE, 9.9, axis="u", over=0.35)
    # Openings: centre door on the main gable facade at the heel of the L
    # (south face, u=-7.4); flat windows, uniform size, two floors, on all
    # six main wall surfaces (main west/north/south, second south/north
    # notch/east). Glass darkened (accent was white, reading as blank).
    south = ((-11.4, -6.1), (11.4, -6.1))
    s.win(south, 0.175, 1.2, 0.2, 2.5, "door")
    for u in (-10.0, -5.0, -1.0, 2.5, 6.0, 9.5):
        t = (u + 11.4) / 22.8
        s.win(south, t, 1.15, 1.15, 2.65)
        s.win(south, t, 1.15, 3.85, 5.35)
    for t in (0.15, 0.38, 0.62, 0.85):
        s.win(((-11.4, -6.1), (-11.4, 6.1)), t, 1.15, 1.15, 2.65)
        s.win(((-11.4, -6.1), (-11.4, 6.1)), t, 1.15, 3.85, 5.35)
        s.win(((11.4, 0.9), (-3.4, 0.9)), t, 1.15, 1.15, 2.65)
        s.win(((11.4, 0.9), (-3.4, 0.9)), t, 1.15, 3.85, 5.35)
    for t in (0.3, 0.7):
        s.win(((-11.4, 6.1), (-3.4, 6.1)), t, 1.15, 1.15, 2.65)
        s.win(((-11.4, 6.1), (-3.4, 6.1)), t, 1.15, 3.85, 5.35)
        s.win(((11.4, -6.1), (11.4, 0.9)), t, 1.15, 1.15, 2.65)
        s.win(((11.4, -6.1), (11.4, 0.9)), t, 1.15, 3.85, 5.35)
    # Midway cross-gable dormers on the outer roof surfaces (text).
    s.dormer(-11.1, 0.0, "W", 6.3, w=1.7, h=1.8, depth=2.4)
    s.dormer(4.0, -5.8, "S", 6.1, w=1.7, h=1.8, depth=2.2)
    # Materials: white trim floor bands, dark log-course lines, stove
    # pipes (no central chimney, per text), entry steps.
    for rect in ((-11.4, -3.4, -6.1, 6.1), (-3.4, 11.4, -6.1, 0.9)):
        for h in (3.0, 6.0):
            s.band(*rect, h - 0.09, h + 0.09, mat="trim", off=0.05)
        for h in (1.5, 4.5):
            s.band(*rect, h, h + 0.12, mat="accent", off=0.04)
    s.chimney(-7.4, 3.0, 9.2, 10.7, 0.3, mat="accent")
    s.chimney(7.0, -2.6, 8.9, 10.3, 0.3, mat="accent")
    s.steps(south, 0.175, w=1.8, top=0.35, n=2)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.0 m / total 10.2 m. Horizontal log walls (dark brown), dark steep gables (~48 deg), white trim, dark glass. Documented 40x75 ft (12.2x22.9 m) L inside the too-big footprint polygon.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
