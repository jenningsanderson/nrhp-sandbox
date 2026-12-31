#!/usr/bin/env python3
"""Sculpt Steele Creek Roadhouse (80004576), Eagle, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
assumptive nearest footprint (remote, point imprecise); footprintProblem=unsure-match (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at -47.5 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "80004576"; NAME = 'Steele Creek Roadhouse'
GERS = "b24931dc-498c-4836-906d-875cd91bb0d6"
ANG = -47.5; EAVE = 5.4; TOTAL = 7.6
WALL = [0.28, 0.18, 0.10, 1]; ROOF = [0.6, 0.6, 0.58, 1]
ACCENT = [0.13, 0.10, 0.07, 1]; TEXTURE = "clapboard"
ANCHOR = (-141.286197575, 64.27090945)
WKB = "01030000000100000005000000c4060b2729a961c0f7990ef8571150409ab2d30f2aa961c06e15c44057115040bc557ce827a961c0bd5c1f3155115040cb59e9ff26a961c045e169e855115040c4060b2729a961c0f7990ef857115040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'b24931dc-498c-4836-906d-875cd91bb0d6', 'version': 1, 'outline': [[-141.286273, 64.270994], [-141.286384, 64.27095], [-141.286122, 64.270825], [-141.286011, 64.270868], [-141.286273, 64.270994]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Stage-5 fix: documented dimensions throughout -- main block 50x25 ft
    # (15.24x7.62 m), west first-story continuation 15x25 ft (4.57 m),
    # south lean-to 20x12 ft (6.1x3.66 m), east porch 6 ft (1.83 m) wide.
    # Total length exceeds the 18.9 m footprint ring: additions spill
    # beyond it, noted here and in README; unsure-match flag kept.
    s.walls(-5.24, 10.0, -3.81, 3.81, 0, EAVE)                 # main block
    s.roof_gable(-5.24, 10.0, -3.81, 3.81, EAVE, TOTAL, axis="u", over=0.35)
    s.walls(-9.81, -5.24, -3.81, 3.81, 0, 2.7, sides="NSW")    # west continuation
    s.roof_shed_u(-9.81, -5.24, -3.81, 3.81, 2.7, 3.6, over=0.25)
    s.walls(-1.0, 5.1, -7.47, -3.81, 0, 2.5, sides="SEW")      # south lean-to
    s.roof_shed_v(-1.0, 5.1, -7.47, -3.81, 2.45, 3.3, over=0.25)
    s.box(10.0, 11.83, -3.81, 3.81, 0, 0.3, "trim")             # east porch deck
    s.roof_shed_u(10.0, 11.83, -3.81, 3.81, 3.1, 2.7, over=0.2)
    # Openings: east door to porch + gable window; regular uniform sash
    # both floors on the long walls (lean-to covers south ground middle).
    s.win(((10.0, -3.81), (10.0, 3.81)), 0.5, 1.0, 0.3, 2.3, "door")
    s.win(((10.0, -3.81), (10.0, 3.81)), 0.5, 0.8, 3.8, 4.9)
    for t in (0.15, 0.38, 0.62, 0.85):
        s.win(((10.0, 3.81), (-5.24, 3.81)), t, 0.95, 1.1, 2.5)
        s.win(((10.0, 3.81), (-5.24, 3.81)), t, 0.95, 3.6, 5.0)
        s.win(((-5.24, -3.81), (10.0, -3.81)), t, 0.95, 3.6, 5.0)
    for t in (0.08, 0.92):
        s.win(((-5.24, -3.81), (10.0, -3.81)), t, 0.95, 1.1, 2.5)
    s.win(((-9.81, -3.81), (-5.24, -3.81)), 0.5, 0.95, 1.0, 2.2)
    s.win(((-5.24, 3.81), (-9.81, 3.81)), 0.5, 0.95, 1.0, 2.2)
    s.win(((-9.81, 3.81), (-9.81, -3.81)), 0.5, 0.95, 1.0, 2.2)
    s.win(((-1.0, -7.47), (5.1, -7.47)), 0.3, 1.0, 0.2, 2.1, "door")
    s.win(((-1.0, -7.47), (5.1, -7.47)), 0.72, 0.95, 1.0, 2.1)
    s.win(((5.1, -7.47), (5.1, -3.81)), 0.5, 0.9, 1.0, 2.1)
    for v in (-3.5, 0.0, 3.5):
        s.column(11.6, v, 0.3, 2.7, 0.09, "trim")
    # Materials: darkened spruce log (judge: walls pale vs log), log
    # banding extended to continuation and lean-to, stove pipe.
    for h in (1.35, 2.7, 4.05):
        s.band(-5.24, 10.0, -3.81, 3.81, h, h + 0.1, mat="accent", off=0.04)
    s.band(-9.81, -5.24, -3.81, 3.81, 1.35, 1.45, mat="accent", off=0.04)
    s.band(-1.0, 5.1, -7.47, -3.81, 1.25, 1.35, mat="accent", off=0.04)
    s.band(-9.81, 10.0, -3.81, 3.81, 0, 0.3, mat="accent", off=0.05)
    s.chimney(2.4, 0.0, 6.6, 8.1, 0.32, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.4 m / total 7.6 m. Dark spruce log walls, tin roof (light grey). Documented 50x25 ft main block, 15 ft west continuation, 20x12 ft south lean-to, 6 ft east porch; additions exceed the footprint ring (unsure-match).')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint unsure-match"}))
