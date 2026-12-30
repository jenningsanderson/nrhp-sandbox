#!/usr/bin/env python3
"""Kilauea Plantation Head Luna's House, 2457 Kolo Rd (93000775).
Evidence read/seen: nomination Section 7 + Photo p.1. Single-story stone
bungalow (1931), hipped roof, field-stone walls, redwood beams; entry by
curved driveway through porte cochere joining red-concrete front porch;
semi-circular steps through 18-pane French doors to 18x29.5 ft living room
with fireplace at short end; 3 bedrooms off corridor wing; 12/12 and 6/6
casements; hip-roofed stone former garage to the right, converted to guest
house (separate, flagged, not modelled). Pair assignment: see README - this
northern, smaller footprint is assigned to 2457 by address order along Kolo
Rd, flagged identity-questionable against the Bookkeeper house. Porte
cochere modelled as in the 1991 nomination photo (later reported destroyed
by Hurricane Iniki, 1992). Local frame u at -49 deg from east (SE, 16.7 m),
v NE (10.5 m); front/porch/porte cochere on NE long side (v>0). Sculpt
origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "93000775"; NAME = "Kilauea Plantation Head Luna's House"
GERS = "4d6c47ed-a17a-479a-b2d0-bbf18749cc24"
ANG = -49; EAVE = 3.1; TOTAL = 5.3
WALL = [0.44, 0.40, 0.35, 1]; ROOF = [0.33, 0.28, 0.24, 1]
ACCENT = [0.15, 0.19, 0.17, 1]; TEXTURE = "stone"
ANCHOR = (-159.41007625, 22.205299750000002)
WKB = "01030000000100000005000000c05c8b1620ed63c01b0de02d90343640af0b3f381fed63c0ccb6d3d68834364038dbdc981eed63c017b83cd68c3436403d0b42791fed63c00806103e94343640c05c8b1620ed63c01b0de02d90343640"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '4d6c47ed-a17a-479a-b2d0-bbf18749cc24', 'version': 4, 'outline': [[-159.410167, 22.205325], [-159.410061, 22.205213], [-159.409985, 22.205274], [-159.410092, 22.205387], [-159.410167, 22.205325]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: stone body set back from NE porch strip under one hip roof
    # spanning the 16.7 x 10.5 m footprint; porte cochere projects NE at the
    # NW end (u<0) on chunky stone piers, as in the nomination photo.
    s.walls(-8.34, 8.34, -5.22, 2.9, 0, EAVE)
    s.walls(2.5, 8.34, 2.9, 5.22, 0, EAVE, sides="NEW")       # bedroom wing to facade
    s.box(-8.34, 2.5, 2.9, 5.22, 0, 0.5, "trim")              # red concrete porch deck
    s.roof_hip(-8.34, 8.34, -5.22, 5.22, EAVE, TOTAL, inset=4.4, over=0.55)
    s.box(-8.6, -3.4, 5.22, 9.3, 2.85, 3.05, "roof")          # porte cochere roof slab
    s.roof_hip(-8.6, -3.4, 5.22, 9.3, 3.05, 3.75, inset=1.9, over=0.25)
    # === stage 2: openings/features ===
    for u, v in ((-8.3, 8.9), (-3.7, 8.9), (-8.3, 5.6), (-3.7, 5.6)):
        s.box(u - 0.3, u + 0.3, v - 0.3, v + 0.3, 0, 2.9, "wall")  # stone piers
    porch_wall = ((-8.34, 2.9), (2.5, 2.9))
    s.win(porch_wall, 0.42, 1.8, 0.5, 2.7, "door")            # 18-pane French doors
    s.win(porch_wall, 0.14, 1.1, 0.9, 2.55)
    s.win(porch_wall, 0.74, 1.1, 0.9, 2.55)
    for r, h in ((1.25, 0.18), (0.95, 0.34), (0.65, 0.5)):    # semi-circular steps
        s.cyl(-3.8, 5.22, r, 0, h, mat="trim", seg=14)
    front = ((2.5, 5.22), (8.34, 5.22))
    for t in (0.28, 0.72):                                    # 12/12 casements
        s.win(front, t, 1.15, 0.85, 2.55)
    se = ((8.34, 5.22), (8.34, -5.22))
    for t in (0.35, 0.7):
        s.win(se, t, 1.05, 0.85, 2.5)
    back = ((8.34, -5.22), (-8.34, -5.22))
    for t in (0.16, 0.4, 0.64, 0.88):
        s.win(back, t, 1.05, 0.85, 2.5)
    nw = ((-8.34, -5.22), (-8.34, 2.9))
    s.win(nw, 0.5, 1.05, 0.85, 2.5)
    # === stage 3: materials/refinement ===
    s.band(-8.34, 8.34, -5.22, 5.22, 0, 0.42, mat="trim", off=0.05)
    s.band(-8.34, 8.34, -5.22, 5.22, EAVE - 0.28, EAVE, mat="trim", off=0.09)
    s.chimney(-6.4, -0.6, 4.5, 5.95, 0.8, mat="wall")          # fireplace, living-room short end
    for u in (-6.0, -1.0):                                    # porch stone piers
        s.box(u - 0.24, u + 0.24, 4.85, 5.3, 0.5, EAVE, "wall")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.1 m / hip ridge 5.3 m from photo proportion; Overture ML height 5.14 m, close. Chimney to 5.95 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "provisional pending judge; pair identity-questionable vs 93000774, garage/guest house not modelled"}))
