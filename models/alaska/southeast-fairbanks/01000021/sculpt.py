#!/usr/bin/env python3
"""Sculpt Rapids Roadhouse (01000021), Delta, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
assumptive nearest footprint; footprintProblem=too-small (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at -79.0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "01000021"; NAME = 'Rapids Roadhouse'
GERS = "b6a262bb-0e07-4da5-829d-61b0172e85ec"
ANG = -79.0; EAVE = 5.6; TOTAL = 7.8
WALL = [0.30, 0.20, 0.12, 1]; ROOF = [0.55, 0.56, 0.55, 1]
ACCENT = [0.12, 0.09, 0.06, 1]; TEXTURE = "clapboard"
ANCHOR = (-145.858689875, 63.529428949999996)
WKB = "01030000000100000005000000d90b60257a3b62c0bd7383fcc7c34f40c45e28607b3b62c0bee94c90c7c34f401b6e1ba17a3b62c0805a56abc0c34f404b6b1d66793b62c07fe48c17c1c34f40d90b60257a3b62c0bd7383fcc7c34f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'b6a262bb-0e07-4da5-829d-61b0172e85ec', 'version': 1, 'outline': [[-145.85866, 63.529541], [-145.858811, 63.529528], [-145.858719, 63.529317], [-145.858569, 63.52933], [-145.85866, 63.529541]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Stage-5 fix: full documented L restored. Original 19x25 ft (5.8x7.6 m)
    # two-story block at the SOUTH end (u+; u axis runs north->south), the
    # 82 ft (25.6 m) series of one-story north additions (sections
    # 15+16+14+19+20 ft), collapsed 10x12 ft south stub, and the three
    # east-side rooms. Overall ~36.2 m vs documented ~120 ft (36.6 m) long
    # leg; the 23.7 m footprint is too small, so the range overhangs it
    # deliberately (footprintProblem stays too-small, anchor unverified).
    s.walls(5.0, 12.6, -2.9, 2.9, 0, EAVE)                      # original block
    s.roof_gable(5.0, 12.6, -2.9, 2.9, EAVE, TOTAL, axis="u", over=0.35)
    s.walls(-20.6, 5.0, -2.7, 2.7, 0, 2.8, sides="NSW")        # north range
    s.roof_gable(-20.6, 5.0, -2.7, 2.7, 2.8, 4.3, axis="u", over=0.3)
    s.walls(5.5, 11.5, 2.9, 6.5, 0, 2.5, sides="NEW")          # east rooms
    s.roof_gable(5.5, 11.5, 2.9, 6.5, 2.5, 3.9, axis="v", over=0.25)
    s.walls(12.6, 15.6, -1.8, 1.8, 0, 1.6, sides="NES")        # south stub
    s.roof_shed_u(12.6, 15.6, -1.8, 1.8, 2.0, 1.5, over=0.2)
    # Openings: low centred facade door + gable window (text); range
    # fenestration regularized to the documented counts (8 front / 8 rear
    # small sash, enlarged slightly for legibility, uniform size/rhythm).
    s.win(((5.0, -2.9), (12.6, -2.9)), 0.5, 1.0, 0.2, 2.1, "door")
    s.win(((5.0, -2.9), (12.6, -2.9)), 0.5, 0.8, 3.9, 4.9)
    for t in (0.22, 0.78):
        s.win(((5.0, -2.9), (12.6, -2.9)), t, 0.9, 3.4, 4.7)
        s.win(((5.0, -2.9), (12.6, -2.9)), t, 0.9, 1.1, 2.4)
        s.win(((12.6, 2.9), (5.0, 2.9)), t, 0.9, 3.4, 4.7)
    for i in range(8):
        t = (i + 0.5) / 8
        s.win(((-20.6, -2.7), (5.0, -2.7)), t, 0.9, 1.0, 2.25)
        s.win(((5.0, 2.7), (-20.6, 2.7)), t, 0.9, 1.0, 2.25)
    s.win(((-20.6, 2.7), (-20.6, -2.7)), 0.5, 1.0, 0.2, 2.1, "door")
    s.win(((5.5, 6.5), (11.5, 6.5)), 0.5, 1.6, 0.2, 2.1, "door")
    for t in (0.2, 0.8):
        s.win(((5.5, 6.5), (11.5, 6.5)), t, 0.9, 1.0, 2.1)
    s.win(((11.5, 2.9), (11.5, 6.5)), 0.5, 0.9, 1.0, 2.1)
    # Materials: darkened unpeeled spruce log, log-course banding on all
    # ranges, foundation skirts, centre stovepipe + range stovepipe.
    for h in (1.4, 2.8, 4.2):
        s.band(5.0, 12.6, -2.9, 2.9, h, h + 0.12, mat="accent", off=0.04)
    s.band(-20.6, 5.0, -2.7, 2.7, 1.4, 1.52, mat="accent", off=0.04)
    s.band(5.0, 12.6, -2.9, 2.9, 0, 0.35, mat="accent", off=0.05)
    s.band(-20.6, 5.0, -2.7, 2.7, 0, 0.35, mat="accent", off=0.05)
    s.band(5.5, 11.5, 2.9, 6.5, 0, 0.35, mat="accent", off=0.05)
    s.chimney(8.8, 0.0, 6.4, 8.3, 0.35, mat="accent")
    s.chimney(-12.0, 0.0, 3.8, 5.0, 0.3, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.6 m / total 7.8 m. Dark unpeeled spruce log, galvanized metal gable roofs. Original 19x25 ft block + 82 ft north range + east rooms, ~36.2 m overall (documented ~120 ft L); footprint too-small, range overhangs ring.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-small"}))
