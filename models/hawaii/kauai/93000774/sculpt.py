#!/usr/bin/env python3
"""Kilauea Plantation Head Bookkeeper's House, 2421 Kolo Rd (93000774).
Evidence read/seen: nomination Section 7 + Photo p.1. One-story hipped-roof
stone bungalow (1930), brown composition shingles, entered through a porte
cochere whose superstructure was destroyed by Hurricane Iwa (1982) leaving
only stone column bases; three steps to pink-tinted concrete porch; French
doors to 16x26 ft living room with fireplace; 4 bedrooms + office/bedroom
off porch; casement windows of 4-15 panes; stone garage west (separate,
flagged, not modelled). Pair assignment: see README - this southern, larger
footprint is assigned to 2421 by address order along Kolo Rd, flagged
identity-questionable against the Luna house. Local frame u at 46 deg from
east (NE, 18.0 m), v NW (12.4 m); front/porch on SE long side (v<0).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "93000774"; NAME = "Kilauea Plantation Head Bookkeeper's House"
GERS = "c86c60a1-6555-4c58-aa37-009629b99fcb"
ANG = 46; EAVE = 3.0; TOTAL = 5.0
WALL = [0.42, 0.38, 0.33, 1]; ROOF = [0.36, 0.26, 0.19, 1]
ACCENT = [0.16, 0.20, 0.18, 1]; TEXTURE = "stone"
ANCHOR = (-159.409946, 22.2050355)
WKB = "01030000000100000005000000df50f86c1ded63c09ce1067c7e343640df3653211eed63c0f25cdf878334364032772d211fed63c02028b7ed7b3436403291d26c1eed63c0c9acdee176343640df50f86c1ded63c09ce1067c7e343640"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c86c60a1-6555-4c58-aa37-009629b99fcb', 'version': 4, 'outline': [[-159.409842, 22.205055], [-159.409928, 22.205132], [-159.41005, 22.205016], [-159.409964, 22.204939], [-159.409842, 22.205055]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: stone body set back from SE porch strip, all under one hip roof
    # spanning the full 18.0 x 12.4 m footprint (photo: porch under main hip).
    s.walls(-9.0, 9.0, -3.9, 6.21, 0, EAVE)
    s.walls(-9.0, -1.0, -6.21, -3.9, 0, EAVE, sides="SEW")   # SW front rooms to facade
    s.box(-1.0, 9.0, -6.21, -3.9, 0, 0.45, "trim")            # pink concrete porch deck
    s.roof_hip(-9.0, 9.0, -6.21, 6.21, EAVE, TOTAL, inset=5.2, over=0.5)
    # === stage 2: openings/features ===
    front = ((-9.0, -6.21), (-1.0, -6.21))
    for t in (0.18, 0.5, 0.82):                               # tall casements (photo left)
        s.win(front, t, 1.15, 0.8, 2.55)
    porch_wall = ((-1.0, -3.9), (9.0, -3.9))
    s.win(porch_wall, 0.30, 1.7, 0.45, 2.6, "door")           # French doors to living room
    s.win(porch_wall, 0.62, 1.1, 0.85, 2.5)
    s.win(porch_wall, 0.88, 1.0, 0.45, 2.5, "door")           # office/bedroom off porch
    for u in (-0.7, 3.2, 6.1, 8.8):                           # porch stone piers
        s.box(u - 0.24, u + 0.24, -6.35, -5.9, 0.45, EAVE, "wall")
    s.steps(((1.5, -6.21), (5.5, -6.21)), 0.5, w=2.4, top=0.45, n=3)  # three steps
    for u in (1.6, 5.4):                                      # destroyed porte cochere:
        s.box(u - 0.35, u + 0.35, -9.6, -8.9, 0, 0.55, "wall")  # stone column bases only
    ne = ((9.0, -3.9), (9.0, 6.21))
    for t in (0.3, 0.65):
        s.win(ne, t, 1.05, 0.85, 2.5)
    back = ((9.0, 6.21), (-9.0, 6.21))
    for t in (0.18, 0.42, 0.66, 0.88):
        s.win(back, t, 1.05, 0.85, 2.5)
    sw = ((-9.0, 6.21), (-9.0, -6.21))
    for t in (0.35, 0.7):
        s.win(sw, t, 1.05, 0.85, 2.5)
    # === stage 3: materials/refinement ===
    s.band(-9.0, 9.0, -6.21, 6.21, 0, 0.42, mat="trim", off=0.05)  # concrete foundation
    s.band(-9.0, 9.0, -6.21, 6.21, EAVE - 0.28, EAVE, mat="trim", off=0.09)  # eave band
    s.chimney(2.2, 0.8, 4.4, 5.75, 0.75, mat="wall")           # living-room fireplace
    for t in (0.18, 0.5, 0.82):                               # casement muntin emphasis
        u = -9.0 + 8.0 * t
        s.box(u - 0.04, u + 0.04, -6.32, -6.24, 0.8, 2.55, "trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.0 m / hip ridge 5.0 m from photo proportion; Overture ML height 4.61 m is lower, flagged. Chimney to 5.75 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "provisional pending judge; pair identity-questionable vs 93000775, garage not modelled"}))
