#!/usr/bin/env python3
"""St. Nicholas Chapel, Igiugig (80004579). Evidence: Section 7 item 7 p.16 + photo looking NNE. Smallest Iliamna-area Russian Orthodox chapel c.1930: rectangular 18' x 12', low-angle gable, shed-roof vestibule at west entrance, three horizontal six-pane windows each north/south wall, two crosses on ridge pedestals, five-bell free-standing tower on four posts near west end of south wall. Nearest footprint (13.4 m) is 69.7 m2, far larger than documented 20 m2 - unsure-match/too-big; documented chapel modelled centred in footprint, identity flagged for judge.
Local frame u at 72.7 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (2026-12-30): identity re-checked in alaska-matches.json
(Overture 2026-12-16.0): candidates 69.7 m2/13.4 m, 87.3 m2/31.1 m, rest
>86 m2 -- no ~20 m2 chapel footprint, identity remains unsure-match, held.
Horizontal 6-pane side windows, lower roof pitch, small ridge crosses on
pedestals, tower cross removed, open four-post bell frame with five bells.
PENDING RE-JUDGE."""
import math, sys
from pathlib import Path

REF = "80004579"; NAME = "St. Nicholas Chapel"
GERS = "497fe0a6-b20a-498b-b5f4-f618219a6edd"
ANG = 72.7; EAVE = 2.6; TOTAL = 3.35
WALL = [0.86, 0.85, 0.8, 1]; ROOF = [0.62, 0.63, 0.6, 1]
ACCENT = [0.2, 0.18, 0.16, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.889758125, 59.32764205)
WKB = "010300000001000000050000008f238c55797c63c09666a9abf1a94d407138f3ab797c63c03e833c71efa94d40cec29e76787c63c0c724c8adeea94d4007fe0120787c63c0200835e8f0a94d408f238c55797c63c09666a9abf1a94d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '497fe0a6-b20a-498b-b5f4-f618219a6edd', 'version': 1, 'outline': [[-155.8898113, 59.3276877], [-155.8898525, 59.3276197], [-155.889705, 59.3275964], [-155.8896637, 59.3276644], [-155.8898113, 59.3276877]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: documented 5.5 x 3.7 m chapel + west vestibule, centred in footprint.
    s.walls(-2.75, 2.75, -1.85, 1.85, 0.2, EAVE)
    s.roof_gable(-2.75, 2.75, -1.85, 1.85, EAVE, TOTAL, axis="u", over=0.35)
    s.walls(-4.15, -2.75, -1.15, 1.15, 0.2, 2.25, sides="NSW")  # shed vestibule
    s.roof_shed_u(-4.15, -2.7, -1.15, 1.15, 2.2, 2.75, over=0.18)
    # === stage 2: openings/features ===
    for t in (0.22, 0.5, 0.78):                            # three horizontal 6-pane windows each long wall
        s.win(((-2.75, 1.85), (2.75, 1.85)), t, 1.15, 1.45, 1.95)
        s.win(((2.75, -1.85), (-2.75, -1.85)), t, 1.15, 1.45, 1.95)
    s.win(((-4.15, 1.15), (-4.15, -1.15)), 0.5, 0.9, 0.2, 2.1, "door")
    for du, dv in ((-3.6, -3.4), (-2.2, -3.4), (-3.6, -2.2), (-2.2, -2.2)):
        s.column(du, dv, 0, 3.0, 0.09, "trim")             # open four-post bell tower
    s.box(-3.75, -2.05, -3.5, -3.32, 2.88, 3.02, "trim")  # top beams (no cap, no cross)
    s.box(-3.75, -2.05, -2.28, -2.1, 2.88, 3.02, "trim")
    s.box(-3.72, -3.54, -3.5, -2.1, 2.88, 3.02, "trim")
    s.box(-2.26, -2.08, -3.5, -2.1, 2.88, 3.02, "trim")
    for i in range(5):                                     # five bells on the frame
        s.cone(-3.45 + i * 0.28, -2.8, 0.13, 2.52, 2.88, mat="accent", seg=8)
    # === stage 3: materials/refinement ===
    s.band(-2.75, 2.75, -1.85, 1.85, 0, 0.25, mat="trim", off=0.05)
    for u in (-2.0, 2.0):                                  # two small ridge crosses on pedestals
        s.box(u - 0.14, u + 0.14, -0.14, 0.14, TOTAL - 0.04, TOTAL + 0.1, "trim")
        s.box(u - 0.035, u + 0.035, -0.035, 0.035, TOTAL + 0.08, TOTAL + 0.52, "accent")
        s.box(u - 0.17, u + 0.17, -0.03, 0.03, TOTAL + 0.32, TOTAL + 0.4, "accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 2.6 m / total 3.35 m (low-angle gable per Section 7/photo) from nomination dimensions and photo proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; identity unsure-match"}))
