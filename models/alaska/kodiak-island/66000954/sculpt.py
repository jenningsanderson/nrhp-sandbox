#!/usr/bin/env python3
"""Sculpt Russian-American Company Magazin (66000954), Kodiak, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
confident point-in-footprint; footprintProblem=none (provisional, pending judge).
Local frame u at 37.3 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "66000954"; NAME = 'Russian-American Company Magazin'
GERS = "29eedc2b-0519-47a9-b8bb-3086d4ff4c05"
ANG = 37.3; EAVE = 5.8; TOTAL = 10.6
WALL = [0.92, 0.9, 0.85, 1]; ROOF = [0.45, 0.42, 0.38, 1]
ACCENT = [0.25, 0.22, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-152.40341, 57.787681925)
WKB = "01030000000100000005000000ca501553e90c63c0609ad832cfe44c40abed26f8e60c63c0a6684018d3e44c407de71725e80c63c0e64b5e53d6e44c409d4a0680ea0c63c00bbe1f6dd2e44c40ca501553e90c63c0609ad832cfe44c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '29eedc2b-0519-47a9-b8bb-3086d4ff4c05', 'version': 1, 'outline': [[-152.403482, 57.787573], [-152.403195, 57.787692], [-152.403338, 57.787791], [-152.403626, 57.787672], [-152.403482, 57.787573]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
# === stage 1: footprint lock + massing ===
    # Massing: 36x72 ft two-story block; SE porch strip along -v side
    # (front faces southeast); NE heating shed at u+ end.
    s.walls(-10.8, 10.8, -4.4, 6.9, 0, EAVE)
    s.roof_gable(-10.8, 10.8, -4.4, 6.9, EAVE, TOTAL, axis="u", over=0.4)
    s.box(-10.8, 10.8, -7.0, -4.4, 0, 0.35, "trim")       # porch deck
    s.roof_shed_v(-10.8, 10.8, -7.0, -4.4, 2.7, 3.35, over=0.25)  # porch roof
    s.walls(8.6, 10.8, 6.9, 8.6, 0, 2.6, sides="NEW")     # heating shed (stub)
    s.roof_shed_v(8.6, 10.8, 6.9, 8.6, 3.0, 2.55, over=0.2)
# === stage 2: openings/features ===
    # Openings: center front facade gable with paired window, six first-
    # floor front windows/doors, rear dormer, SW bay window, end windows.
    s.walls(-2.6, 2.6, -7.0, -4.4, 3.3, 6.2, sides="SEW")
    s.roof_gable(-2.6, 2.6, -7.0, -4.4, 6.2, 9.6, axis="v", over=0.3)
    s.win(((-2.6, -7.0), (2.6, -7.0)), 0.5, 1.7, 4.6, 6.0)
    for t in (0.08, 0.24, 0.40, 0.60, 0.76, 0.92):
        s.win(((-10.8, -4.4), (10.8, -4.4)), t, 1.05, 1.0, 2.6)
    s.win(((-10.8, -4.4), (10.8, -4.4)), 0.50, 1.15, 0.35, 2.5, "door")
    for u in (-9.5, -6.3, -3.2, 3.2, 6.3, 9.5):
        s.column(u, -6.8, 0.35, 2.75, 0.11, "trim")
    s.box(-10.6, -6.4, -6.95, -4.5, 0.35, 2.7, "accent")  # glass-enclosed porch bay
    for t in (0.15, 0.38, 0.62, 0.85):
        s.win(((10.8, 6.9), (-10.8, 6.9)), t, 1.05, 1.0, 2.6)
    s.dormer(7.5, 6.6, "N", 6.6, w=1.2, h=1.4, depth=1.8)  # single rear dormer
    s.win(((10.8, -4.4), (10.8, 6.9)), 0.5, 1.0, 1.0, 2.6)
    s.win(((10.8, -4.4), (10.8, 6.9)), 0.5, 1.0, 4.2, 5.6)
    s.box(-11.5, -10.8, -1.6, 1.6, 0.4, 2.9, "wall")       # SW bay window
    s.win(((-11.5, -1.6), (-11.5, 1.6)), 0.5, 1.6, 1.0, 2.6)
    s.roof_hip(-11.5, -10.8, -1.6, 1.6, 2.9, 3.5, inset=0.35, over=0.15)
# === stage 3: materials/refinement (candidate) ===
    # Materials/refinement: foundation band, eave trim, chimney.
    s.band(-10.8, 10.8, -4.4, 6.9, 0, 0.45, mat="accent", off=0.06)
    s.band(-10.8, 10.8, -4.4, 6.9, 5.55, 5.8, mat="trim", off=0.07)
    s.chimney(-5.0, 1.2, 8.8, 11.1, 0.7, mat="accent")
    s.steps(((-10.8, -7.0), (10.8, -7.0)), 0.5, w=2.0, top=0.35, n=2)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.8 m / total 10.6 m. White-painted lap siding over log, grey-brown shingle roof, dark trim. Eave 5.8 m (roof rises from first-floor ceiling per text), ridge 10.6 m.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
