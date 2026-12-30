#!/usr/bin/env python3
"""Mayflower School, Douglas (88002534). Evidence: Section 7 + Photos
pp.1-2. Two-and-one-half story wood-frame Colonial Revival school, long NW-SE
axis, rectangular plan, corrugated metal gable roof with extended eaves,
concrete foundation, 8-inch bevel siding, 6/6 double-hung windows, Palladian
window centre of south gable, entry doors with fluted pilasters and pediments
(swan's neck west, half-round arch north with sunburst elliptical window).
Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "88002534"; NAME = 'Mayflower School'
GERS = "1db83236-1056-4c37-b3a2-98776ca3c0b1"
ANG = 109; EAVE = 6.9; TOTAL = 10.2
WALL = [0.89, 0.87, 0.82, 1]; ROOF = [0.48, 0.5, 0.52, 1]; ACCENT = [0.24, 0.27, 0.3, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.392333675, 58.275275225)
WKB = "01030000000100000005000000a924fc9c8ccc60c0b35593f139234d401aac938e8dcc60c00feac7cb3f234d400ad39c618fcc60c0aa10ea7d3e234d407ffb3a708ecc60c0e33b8ca438234d40a924fc9c8ccc60c0b35593f139234d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '1db83236-1056-4c37-b3a2-98776ca3c0b1', 'version': 2, 'outline': [[-134.3921647, 58.2752058], [-134.3922799, 58.2753844], [-134.3925026, 58.2753446], [-134.3923875, 58.2751661], [-134.3921647, 58.2752058]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)


def build():
    s = UVSculptor(PTS, T, _th)
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -10.5, 10.5, -6.9, 6.9, 0, EAVE)
    s.roof_gable(-10.5, 10.5, -6.9, 6.9, EAVE, TOTAL, axis="u", over=0.55)
    seg_walls(s, 2.0, 6.5, 6.9, 8.6, 0, 3.2, sides="NEW")              # east storage shed addition
    s.roof_shed_v(2.0, 6.5, 6.9, 8.6, 3.55, 3.2, over=0.25)
    # === stage 2: openings/features ===
    for seg in (((-10.5, -6.9), (10.5, -6.9)), ((10.5, 6.9), (-10.5, 6.9))):
        for f in (1.3, 4.3):
            for t in (0.10, 0.24, 0.38, 0.52, 0.66, 0.80, 0.93):
                s.win(seg, t, 1.1, f, f + 1.9)                    # 6/6 double-hung rows
    south = ((-10.5, -6.9), (-10.5, 6.9))                         # south gable end
    s.win(south, 0.5, 1.3, 7.3, 9.3, "arch")                      # Palladian window
    for t in (0.3, 0.7):
        s.win(south, t, 1.1, 4.3, 6.2)
        s.win(south, t, 1.1, 1.3, 3.2)
    s.win(south, 0.5, 1.15, 4.3, 6.4, "door")                     # fire escape door, 2nd floor
    north = ((10.5, 6.9), (10.5, -6.9))
    s.win(north, 0.5, 1.3, 0.9, 3.4, "door")                      # north entry
    s.win(north, 0.5, 1.5, 3.7, 4.9, "arch")                      # sunburst elliptical window
    for t in (0.22, 0.78):
        s.win(north, t, 1.1, 4.3, 6.2)
    s.win(((-10.5, -6.9), (10.5, -6.9)), 0.5, 1.3, 2.6, 5.1, "door")  # west main door (banked entry)
    # === stage 3: materials/refinement ===
    s.band(-10.5, 10.5, -6.9, 6.9, 0, 0.8, mat="accent", off=0.07)  # concrete foundation
    s.band(-10.5, 10.5, -6.9, 6.9, 6.35, 6.9, mat="trim", off=0.12) # enclosed-soffit cornice
    for u in (-0.85, 0.85):                                       # west door pilasters + pediment
        s.box(u - 0.16, u + 0.16, -7.15, -6.9, 2.6, 5.3, "trim")
    s.roof_gable(-1.25, 1.25, -7.7, -6.85, 5.3, 5.95, axis="v", over=0.18)
    for v in (-0.85, 0.85):                                       # north door pilasters
        s.box(10.5, 10.75, v - 0.16, v + 0.16, 0.9, 3.7, "trim")
    s.steps(((10.5, 6.9), (10.5, -6.9)), 0.5, w=2.2, top=0.9, n=4)
    s.box(-11.6, -10.5, -1.1, 1.1, 4.15, 4.35, "trim")            # fire escape landing, south
    s.rail(((-11.6, -1.1), (-11.6, 1.1)), 4.35, 5.25, n=5)
    s.chimney(5.5, 0.0, 8.6, 11.0, 0.75, mat="accent")
    s.cyl(-2.0, 0.0, 0.4, TOTAL - 0.2, TOTAL + 0.7, mat="trim", seg=8)  # roof vent/cupola
    s.cone(-2.0, 0.0, 0.58, TOTAL + 0.7, TOTAL + 1.25, mat="roof", seg=8)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '2.5 stories: eave 6.9m, gable ridge 10.2m; Overture height 5.82m (slope reading).')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
