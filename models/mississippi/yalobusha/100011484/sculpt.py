#!/usr/bin/env python3
"""Walker High School (100011484) - bespoke hand-sculpted NRHP model, stage 5 fix.

Evidence: NPS nomination not digitized (placeholder PDFs, listed 3 Mar 2025); no nomination text/photos obtained - evidence is thin and labelled as such.
MATCH: score 65.5, dist 4.5 m, area 1252.2 m2, margin 18 over gymnasium candidate; outline 17.4x71.5 m long N-S block east of Hwy 51. Campus identity of each footprint not confirmed from nomination.
Frame: u north along long block, v west (front +v away from Hwy 51 east side). Anchor = footprint ring vertex-mean (sculpt origin),
never the NRHP point. Overture release 2026-12-16.0.
Stage 5 fix addressing independent judge largest discrepancy; held awaiting re-judge, no new score claimed.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in [HERE, *HERE.parents]:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

REF = "100011484"; NAME = "Walker High School"; GERS = "a3cc338b-ac1b-482b-958e-9f1e9e67c902"
ANG = 90; EAVE = 4.4; TOTAL = 4.75  # placeholder massing only; no nomination evidence
U0, U1, V0, V1 = -35.9, 35.9, -8.7, 8.7
WALL = [0.6, 0.35, 0.25, 1]; ROOF = [0.42, 0.42, 0.44, 1]; ACCENT = [0.3, 0.3, 0.3, 1]; TEXTURE = "brick"
ANCHOR = (-89.908467, 34.03005125)
FOOTPRINTS = [{"gersId": GERS, "version": 4, "outline": [[-89.90838, 34.029726], [-89.908365, 34.030373], [-89.908554, 34.030376], [-89.908569, 34.02973], [-89.90838, 34.029726]]}]
WKB = "01030000000100000005000000ca15dee5227a56c0a2ebc20fce03414030f5f3a6227a56c038d73043e30341409929adbf257a56c0a94a5b5ce3034140344a97fe257a56c0e4da5031ce034140ca15dee5227a56c0a2ebc20fce034140"
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, _th = uv_transform(ANG)
F = ((U0, V1), (U1, V1)); BK = ((U1, V0), (U0, V0))
LF = ((U0, V0), (U0, V1)); RT = ((U1, V1), (U1, V0))

def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: long 1-story classroom block, low-slope roof
    # Evidence-thin placeholder: footprint-locked long block + flat roof ONLY.
    # Invented gable/entrance/ribbon windows removed (judge regression pass).
    s.walls(U0, U1, V0, V1, 0, EAVE)
    s.box(U0-0.3, U1+0.3, V0-0.3, V1+0.3, EAVE, TOTAL, mat='roof')


    # Openings: ribbon window groups (inferred Equalization-school pattern)
    # No openings modelled: none are documented. Identity/roof/entrances/
    # glazing await nomination or MDAH photos; see README flags.


    # Materials/detail: concrete sill/coping bands
    s.band(U0, U1, V0, V1, EAVE-0.2, EAVE+0.05, mat='trim')  # coping only

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "1-story 1954 classroom/administration block; height inferred, no nomination photos available", photo_credit="MDAH brief / web (NPS not digitized)")

def main():
    print(write_model(SPEC, build().B.g, HERE, "candidate"))

if __name__ == "__main__":
    main()
