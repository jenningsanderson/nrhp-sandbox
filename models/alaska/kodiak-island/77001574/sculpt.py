#!/usr/bin/env python3
"""Sculpt Holy Resurrection Church (77001574), Kodiak, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
assumptive nearest footprint, merged polygon; footprintProblem=one-of-several (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at -57.9 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "77001574"; NAME = 'Holy Resurrection Church'
GERS = "ee58f1fb-a73f-4820-9e00-70a9f5eccde0"
ANG = -57.9; EAVE = 5.2; TOTAL = 13.5
WALL = [0.94, 0.93, 0.9, 1]; ROOF = [0.33, 0.33, 0.34, 1]
ACCENT = [0.2, 0.28, 0.3, 1]; TEXTURE = "clapboard"
ANCHOR = (-152.40221000000003, 57.78905208)
WKB = "010300000001000000060000004002356bdf0c63c043e7902ffce44c4053149e86de0c63c02cbf677ffbe44c4060837467dc0c63c0c5bf74fffde44c40f9556fc3de0c63c0987ed30506e54c40f2a3d068e10c63c04c35b39602e54c404002356bdf0c63c043e7902ffce44c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'ee58f1fb-a73f-4820-9e00-70a9f5eccde0', 'version': 1, 'outline': [[-152.402273, 57.788946], [-152.402164, 57.788925], [-152.401905, 57.789001], [-152.402193, 57.789246], [-152.402516, 57.789141], [-152.402273, 57.788946]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: entry tower at u- end, nave, narrower sanctuary/apse at u+.
    # Placed in SE part of merged church+school polygon (position within
    # the merged polygon unverified; one-of-several kept).
    s.walls(-13.5, -8.5, -3.2, 3.2, 0, 9.5)                    # tower
    s.walls(-8.5, 3.5, -4.6, 4.6, 0, EAVE)                     # nave
    s.roof_gable(-8.5, 3.5, -4.6, 4.6, EAVE, 8.6, axis="u", over=0.35)
    s.walls(3.5, 7.0, -3.4, 3.4, 0, 4.6, sides="NES")          # sanctuary
    s.roof_hip(3.5, 7.0, -3.4, 3.4, 4.6, 7.2, inset=1.8, over=0.3)
    s.box(-15.6, -13.5, -2.6, 2.6, 0, 0.5, "trim")              # entry porch deck
    s.roof_hip(-15.8, -13.3, -2.9, 2.9, 3.4, 4.5, inset=1.1, over=0.25)
    # Openings/features: paired arched tower windows (front and sides),
    # double entry door, nave and sanctuary arched side windows.
    s.win(((-13.5, -3.2), (-13.5, 3.2)), 0.38, 0.75, 5.6, 7.3, "arch")
    s.win(((-13.5, -3.2), (-13.5, 3.2)), 0.62, 0.75, 5.6, 7.3, "arch")
    s.win(((-13.5, -3.2), (-13.5, 3.2)), 0.5, 1.7, 0.5, 2.9, "door")
    for seg in (((-13.5, -3.2), (-8.5, -3.2)), ((-8.5, 3.2), (-13.5, 3.2))):
        s.win(seg, 0.5, 0.9, 5.6, 7.3, "arch")
        s.win(seg, 0.5, 0.9, 1.6, 3.8, "arch")
    for t in (0.2, 0.5, 0.8):
        s.win(((-8.5, -4.6), (3.5, -4.6)), t, 1.0, 1.6, 4.0, "arch")
        s.win(((3.5, 4.6), (-8.5, 4.6)), t, 1.0, 1.6, 4.0, "arch")
    s.win(((3.5, -3.4), (7.0, -3.4)), 0.5, 0.95, 1.6, 3.8, "arch")
    s.win(((7.0, 3.4), (3.5, 3.4)), 0.5, 0.95, 1.6, 3.8, "arch")
    s.win(((7.0, -3.4), (7.0, 3.4)), 0.5, 1.0, 1.6, 3.8, "arch")
    for v in (-2.5, 2.5):
        s.column(-15.4, v, 0.5, 3.4, 0.11, "trim")
    s.steps(((-15.6, -2.6), (-15.6, 2.6)), 0.5, w=3.2, top=0.5, n=3)
    # Tower octagonal drum + large onion dome + three-bar cross.
    s.cyl(-11.0, 0.0, 2.15, 9.5, 11.0, "wall", seg=8)
    s.win(((-13.5, -1.2), (-13.5, 1.2)), 0.5, 0.9, 9.9, 10.9, "arch")
    s.cone(-11.0, 0.0, 2.55, 10.9, 12.2, "accent", seg=12)
    s.cone(-11.0, 0.0, 1.55, 12.2, TOTAL, "accent", seg=12)
    s.box(-11.07, -10.93, -0.07, 0.07, TOTAL, TOTAL + 1.5, "trim")
    s.box(-11.45, -10.55, -0.06, 0.06, TOTAL + 1.05, TOTAL + 1.17, "trim")
    s.box(-11.3, -10.7, -0.06, 0.06, TOTAL + 0.55, TOTAL + 0.65, "trim")
    # Stage-5 fix: second, smaller onion dome over the sanctuary/apse
    # (judge: present in photos, missing in stage 3, which had a bare
    # nave cross -- now removed). Octagonal drum emerging from the
    # sanctuary hip roof, onion profile, three-bar cross.
    s.cyl(5.0, 0.0, 1.05, 6.8, 7.8, "wall", seg=8)
    s.win(((4.45, -1.05), (5.55, -1.05)), 0.5, 0.6, 7.05, 7.65, "arch")
    s.win(((5.55, 1.05), (4.45, 1.05)), 0.5, 0.6, 7.05, 7.65, "arch")
    s.cone(5.0, 0.0, 1.32, 7.8, 8.6, "accent", seg=12)
    s.cone(5.0, 0.0, 0.82, 8.6, 9.4, "accent", seg=12)
    s.box(4.94, 5.06, -0.06, 0.06, 9.4, 10.6, "trim")
    s.box(4.68, 5.32, -0.05, 0.05, 10.23, 10.33, "trim")
    s.box(4.8, 5.2, -0.05, 0.05, 9.8, 9.89, "trim")
    # Materials/refinement: tower cornice bands, foundation skirts.
    s.band(-13.5, -8.5, -3.2, 3.2, 9.15, 9.5, mat="trim", off=0.09)
    s.band(-13.5, -8.5, -3.2, 3.2, 4.9, 5.15, mat="trim", off=0.07)
    s.band(-8.5, 3.5, -4.6, 4.6, 0, 0.5, mat="accent", off=0.06)
    s.band(3.5, 7.0, -3.4, 3.4, 0, 0.5, mat="accent", off=0.06)
    s.band(-13.5, -8.5, -3.2, 3.2, 0, 0.5, mat="accent", off=0.06)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.2 m / total 13.5 m. White siding, verdigris/grey-green onion domes (tower + smaller sanctuary dome) and roofs, dark trim. Nave eave 5.2 m, tower 9.5 m, dome top 13.5 m + cross.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint one-of-several"}))
