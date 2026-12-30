#!/usr/bin/env python3
"""Sculpt St. John the Theologian Church (80000741), Perryville, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
confident name match; footprintProblem=none (provisional, pending judge).
Local frame u at -23.1 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "80000741"; NAME = 'St. John the Theologian Church'
GERS = "27cf2d7c-421e-4888-a1eb-59a835ad6091"
ANG = -23.1; EAVE = 3.5; TOTAL = 7.6
WALL = [0.94, 0.93, 0.89, 1]; ROOF = [0.26, 0.24, 0.22, 1]
ACCENT = [0.4, 0.38, 0.34, 1]; TEXTURE = "clapboard"
ANCHOR = (-159.145170125, 55.911631925)
WKB = "01030000000100000005000000fbc9181fa6e463c0cf9e701bb2f44b40ef045669a6e463c0c99fb998b0f44b40c4dca458a4e463c0b9dedb99aef44b40ebf1310ea4e463c0539d691db0f44b40fbc9181fa6e463c0cf9e701bb2f44b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '27cf2d7c-421e-4888-a1eb-59a835ad6091', 'version': 1, 'outline': [[-159.145278, 55.911685], [-159.145314, 55.911639], [-159.145062, 55.911578], [-159.145026, 55.911625], [-159.145278, 55.911685]]},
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
    # Massing: three segments W->E at documented lengths: vestibule
    # (hip), nave (gable), altar (hip).
    s.walls(-8.55, -6.1, -2.0, 2.0, 0, 3.2, sides="NSW")
    s.roof_hip(-8.55, -6.1, -2.0, 2.0, 3.2, 4.7, inset=1.1, over=0.3)
    s.walls(-6.1, 5.05, -2.8, 2.8, 0, EAVE)
    s.roof_gable(-6.1, 5.05, -2.8, 2.8, EAVE, 6.0, axis="u", over=0.35)
    s.walls(5.05, 8.55, -2.0, 2.0, 0, 3.3, sides="NES")
    s.roof_hip(5.05, 8.55, -2.0, 2.0, 3.3, 5.0, inset=1.5, over=0.3)
# === stage 2: openings/features ===
    # Openings/features: octagonal cupola + low pyramidal roof + cross,
    # vestibule double door, tall narrow nave windows, altar windows.
    s.cyl(-1.6, 0.0, 1.35, 5.7, 6.8, "wall", seg=8)
    s.cone(-1.6, 0.0, 1.65, 6.8, TOTAL, "roof", seg=8)
    s.box(-1.66, -1.54, -0.06, 0.06, TOTAL, TOTAL + 1.4, "trim")
    s.box(-1.95, -1.25, -0.05, 0.05, TOTAL + 0.98, TOTAL + 1.08, "trim")
    s.box(-1.82, -1.38, -0.05, 0.05, TOTAL + 0.5, TOTAL + 0.59, "trim")
    s.win(((-8.55, -2.0), (-8.55, 2.0)), 0.5, 1.5, 0.2, 2.4, "door")
    s.box(-8.68, -8.55, -0.3, 0.3, 2.6, 3.15, "accent")         # icon over door
    for t in (0.16, 0.38, 0.60, 0.82):
        s.win(((-6.1, -2.8), (5.05, -2.8)), t, 0.85, 1.0, 3.1)
        s.win(((5.05, 2.8), (-6.1, 2.8)), t, 0.85, 1.0, 3.1)
    s.win(((5.05, -2.0), (8.55, -2.0)), 0.5, 0.9, 1.1, 2.8)
    s.win(((8.55, 2.0), (5.05, 2.0)), 0.5, 0.9, 1.1, 2.8)
    s.win(((-8.55, -2.0), (-6.1, -2.0)), 0.5, 0.85, 1.1, 2.7)
# === stage 3: materials/refinement (candidate) ===
    # Materials/refinement: foundation skirt, eave trim, stove pipe.
    s.band(-6.1, 5.05, -2.8, 2.8, 0, 0.4, mat="accent", off=0.06)
    s.band(-6.1, 5.05, -2.8, 2.8, 3.3, EAVE, mat="trim", off=0.06)
    s.chimney(2.6, 0.0, 5.5, 6.6, 0.3, mat="accent")
    s.steps(((-8.55, -2.0), (-8.55, 2.0)), 0.5, w=1.8, top=0.35, n=2)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.5 m / total 7.6 m. White novelty siding, dark shingle roofs. Nave eave 3.5 m, ridge 6.0 m; cupola top 7.6 m + cross.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
