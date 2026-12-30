#!/usr/bin/env python3
"""Sculpt Protection of the Theotokos Chapel (80004590), Akhiok, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
name-convergence reassignment; footprintProblem=unsure-match (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at -24.7 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "80004590"; NAME = 'Protection of the Theotokos Chapel'
GERS = "4d5310ac-60e3-4f74-82f5-4b97fd618544"
ANG = -24.7; EAVE = 3.7; TOTAL = 9.2
WALL = [0.94, 0.93, 0.9, 1]; ROOF = [0.24, 0.22, 0.2, 1]
ACCENT = [0.3, 0.3, 0.32, 1]; TEXTURE = "clapboard"
ANCHOR = (-154.1681028, 56.9448533)
WKB = "0103000000010000000d0000009930f54e604563c049111956f1784c400a14b188614563c0a8b7f589f2784c40bf5653a3614563c01f78c608f2784c40b6cd9e15624563c072005878f2784c4095a6f743624563c00db1b096f1784c402dd38aca614563c0142c6920f1784c4078d503e6614563c00e6f319af0784c402b6c06b8604563c06802ea72ef784c40e08096ae604563c0cd6b36a0ef784c4049fb7a19604563c0a334400eef784c4002c2e2cb5f4563c0af38e686f0784c40e729615c604563c0f0b1aa14f1784c409930f54e604563c049111956f1784c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '4d5310ac-60e3-4f74-82f5-4b97fd618544', 'version': 1, 'outline': [[-154.168006, 56.944865], [-154.168156, 56.944902], [-154.168169, 56.944886], [-154.168223, 56.9449], [-154.168245, 56.944873], [-154.168187, 56.944859], [-154.168201, 56.944843], [-154.168057, 56.944807], [-154.168052, 56.944813], [-154.167981, 56.944795], [-154.167944, 56.94484], [-154.168013, 56.944857], [-154.168006, 56.944865]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Stage-5 fix: no identity/geometry relocation (judge: reassignment
    # justified, keep unsure-match until position verified). Nave and
    # altar set to documented dimensions: nave 30'4" x 20'5.5"
    # (9.25 x 6.24 m), altar 15'7" x 14'3.5" (4.75 x 4.36 m); cupolas
    # fenestrated on all faces per text ("fenestrated cupola", open
    # arched tower cupola).
    s.walls(-8.8, -5.0, -1.9, 1.9, 0, 5.6, sides="NSW")        # tower tier 1
    s.walls(-5.0, 4.25, -3.12, 3.12, 0, EAVE)                  # nave
    s.roof_gable(-5.0, 4.25, -3.12, 3.12, EAVE, 6.6, axis="u", over=0.35)
    s.walls(4.25, 9.0, -2.18, 2.18, 0, 3.4, sides="NES")       # altar
    s.roof_gable(4.25, 9.0, -2.18, 2.18, 3.4, 5.7, axis="u", over=0.3)
    s.roof_hip(-9.1, -4.7, -2.2, 2.2, 5.6, 6.3, inset=1.5, over=0.25)
    # Tower cupola: open arches on all four faces + pyramidal roof + cross.
    s.walls(-8.2, -5.6, -1.3, 1.3, 6.3, 7.9)
    s.win(((-8.2, -1.3), (-5.6, -1.3)), 0.5, 0.95, 6.55, 7.75, "arch")
    s.win(((-5.6, 1.3), (-8.2, 1.3)), 0.5, 0.95, 6.55, 7.75, "arch")
    s.win(((-8.2, 1.3), (-8.2, -1.3)), 0.5, 0.95, 6.55, 7.75, "arch")
    s.win(((-5.6, -1.3), (-5.6, 1.3)), 0.5, 0.95, 6.55, 7.75, "arch")
    s.pyramid(-6.9, 0.0, 1.75, 1.75, 7.9, TOTAL)
    s.box(-6.96, -6.84, -0.06, 0.06, TOTAL, TOTAL + 1.3, "trim")
    s.box(-7.25, -6.55, -0.05, 0.05, TOTAL + 0.9, TOTAL + 1.0, "trim")
    # Nave cupola: fenestrated all faces + pyramidal roof + R.O. cross.
    s.walls(-0.9, 0.9, -0.9, 0.9, 6.2, 7.6)
    s.win(((-0.9, -0.9), (0.9, -0.9)), 0.5, 0.7, 6.6, 7.4, "arch")
    s.win(((0.9, 0.9), (-0.9, 0.9)), 0.5, 0.7, 6.6, 7.4, "arch")
    s.win(((-0.9, 0.9), (-0.9, -0.9)), 0.5, 0.7, 6.6, 7.4, "arch")
    s.win(((0.9, -0.9), (0.9, 0.9)), 0.5, 0.7, 6.6, 7.4, "arch")
    s.pyramid(0.0, 0.0, 1.25, 1.25, 7.6, 8.7)
    s.box(-0.06, 0.06, -0.06, 0.06, 8.7, 9.8, "trim")
    s.box(-0.32, 0.32, -0.05, 0.05, 9.45, 9.54, "trim")
    s.box(-0.22, 0.22, -0.05, 0.05, 9.05, 9.13, "trim")
    # Openings: south double door + enlarged 6-segment round lights,
    # three 12-pane nave windows per side, one per altar side (text).
    s.win(((-8.8, -1.9), (-5.0, -1.9)), 0.5, 1.5, 0.45, 2.6, "door")
    s.win(((-8.8, -1.9), (-5.0, -1.9)), 0.5, 0.95, 3.45, 4.4, "disc")
    s.win(((-5.0, 1.9), (-8.8, 1.9)), 0.5, 0.95, 3.45, 4.4, "disc")
    for t in (0.2, 0.5, 0.8):
        s.win(((-5.0, -3.12), (4.25, -3.12)), t, 1.05, 1.15, 3.0)
        s.win(((4.25, 3.12), (-5.0, 3.12)), t, 1.05, 1.15, 3.0)
    s.win(((4.25, -2.18), (9.0, -2.18)), 0.5, 1.0, 1.15, 2.9)
    s.win(((9.0, 2.18), (4.25, 2.18)), 0.5, 1.0, 1.15, 2.9)
    s.box(-8.8, -5.0, -3.1, -1.9, 0, 0.45, "trim")             # south porch deck
    s.steps(((-8.8, -3.1), (-5.0, -3.1)), 0.5, w=2.2, top=0.45, n=3)
    s.rail(((-8.8, -3.05), (-5.0, -3.05)), 0.45, 1.3, n=9)
    s.rail(((-8.8, -3.05), (-8.8, -1.95)), 0.45, 1.3, n=4)
    # Materials: foundation skirts, eave bands, stove pipe.
    s.band(-5.0, 4.25, -3.12, 3.12, 0, 0.45, mat="accent", off=0.06)
    s.band(4.25, 9.0, -2.18, 2.18, 0, 0.45, mat="accent", off=0.06)
    s.band(-8.8, -5.0, -1.9, 1.9, 5.35, 5.6, mat="trim", off=0.07)
    s.band(-5.0, 4.25, -3.12, 3.12, 3.45, 3.7, mat="trim", off=0.06)
    s.chimney(3.0, 0.0, 5.9, 7.1, 0.3, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.7 m / total 9.2 m. White siding, near-black shingle roofs, grey trim. Documented nave 30\'4"x20\'5.5", altar 15\'7"x14\'3.5"; tower cupola top 9.2 m + cross. Unsure-match kept.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint unsure-match"}))
