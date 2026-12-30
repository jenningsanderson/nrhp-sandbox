#!/usr/bin/env python3
"""Sculpt Solomon Roadhouse (80000760), Solomon, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
name-convergence reassignment, oversize polygon; footprintProblem=too-big (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at 45.5 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "80000760"; NAME = 'Solomon Roadhouse'
GERS = "c7a83032-e849-4ed7-98ef-80ca5899a27a"
ANG = 45.5; EAVE = 5.6; TOTAL = 8.2
WALL = [0.93, 0.92, 0.88, 1]; ROOF = [0.32, 0.3, 0.28, 1]
ACCENT = [0.35, 0.32, 0.28, 1]; TEXTURE = "clapboard"
ANCHOR = (-164.442636325, 64.55982235)
WKB = "010300000001000000050000001b47acc5278e64c0e063b0e2d4235040d968ef42298e64c004650921d623504054da87612c8e64c011058e5fd32350407c687ae42a8e64c0ee033521d22350401b47acc5278e64c0e063b0e2d4235040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c7a83032-e849-4ed7-98ef-80ca5899a27a', 'version': 1, 'outline': [[-164.442355, 64.559868], [-164.442537, 64.559944], [-164.442918, 64.559776], [-164.442736, 64.5597], [-164.442355, 64.559868]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: documented 20x35 ft (6.1x10.7 m) two-story block centred
    # in the oversize named polygon (centred placement kept; too-big
    # flag kept, siting within polygon unverified); front = u- gable
    # end; enclosed porch across the southern two-thirds of the front.
    s.walls(-5.3, 5.3, -3.05, 3.05, 0, EAVE)
    s.roof_gable(-5.3, 5.3, -3.05, 3.05, EAVE, TOTAL, axis="u", over=0.35)
    s.walls(-7.3, -5.3, -3.05, 1.0, 0, 2.7, sides="NSW")       # enclosed porch
    s.roof_shed_u(-7.3, -5.3, -3.05, 1.0, 2.65, 3.25, over=0.25)
    # Openings: porch door flanked on either side by two sets of
    # six-paned windows (text); front second-floor windows flanking the
    # boarded doorway; three evenly spaced sash per long side upstairs.
    porch = ((-7.3, -3.05), (-7.3, 1.0))
    s.win(porch, 0.5, 1.1, 0.2, 2.3, "door")
    for t in (0.12, 0.28, 0.72, 0.88):
        s.win(porch, t, 0.55, 1.0, 2.2)
    s.win(((-5.3, -3.05), (-5.3, 3.05)), 0.22, 1.0, 3.9, 5.4)
    s.win(((-5.3, -3.05), (-5.3, 3.05)), 0.78, 1.0, 3.9, 5.4)
    s.win(((-5.3, -3.05), (-5.3, 3.05)), 0.5, 0.95, 3.6, 5.6, "door")  # boarded door
    for t in (0.22, 0.5, 0.78):
        s.win(((-5.3, -3.05), (5.3, -3.05)), t, 1.05, 3.9, 5.4)
        s.win(((5.3, 3.05), (-5.3, 3.05)), t, 1.05, 3.9, 5.4)
    for t in (0.3, 0.7):
        s.win(((-5.3, -3.05), (5.3, -3.05)), t, 1.3, 1.1, 2.7)
        s.win(((5.3, 3.05), (-5.3, 3.05)), t, 1.3, 1.1, 2.7)
    s.win(((5.3, -3.05), (5.3, 3.05)), 0.5, 1.0, 1.1, 2.7)
    s.win(((5.3, -3.05), (5.3, 3.05)), 0.5, 0.9, 3.9, 5.3)
    # Stage-5 fix: low shed-roof dormer (text) in the southwest roof
    # corner, replacing the stage-3 gabled dormer approximation.
    s.walls(-5.0, -3.6, -3.05, -1.55, 5.35, 6.55, sides="SEW")
    s.roof_shed_v(-5.0, -3.6, -3.05, -1.55, 6.55, 7.25, over=0.18)
    s.win(((-5.0, -3.05), (-3.6, -3.05)), 0.5, 0.85, 5.65, 6.4)
    # Materials: foundation + eave bands, white corner boards, porch
    # post projecting above the former front door (text), stove pipe.
    s.band(-5.3, 5.3, -3.05, 3.05, 0, 0.4, mat="accent", off=0.06)
    s.band(-5.3, 5.3, -3.05, 3.05, 5.35, 5.6, mat="trim", off=0.06)
    s.band(-7.3, -5.3, -3.05, 1.0, 0, 0.35, mat="accent", off=0.05)
    for u, v in ((-5.3, -3.05), (-5.3, 3.05), (5.3, -3.05), (5.3, 3.05)):
        s.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, 0, EAVE, "trim")
    s.box(-5.55, -5.35, -0.1, 0.1, 5.6, 7.0, "accent")
    s.chimney(3.6, 0.0, 7.4, 8.9, 0.32, mat="accent")
    s.steps(porch, 0.5, w=1.6, top=0.35, n=2)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.6 m / total 8.2 m. White shiplap, dark tar-paper gable roof. Documented 20x35 ft block centred in oversize polygon (too-big kept); porch 2.7 m, SW shed dormer.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
