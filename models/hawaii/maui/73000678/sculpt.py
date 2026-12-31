#!/usr/bin/env python3
"""Old Bailey House (73000678). Evidence read/seen: combination of four lava-stone structures 1833-1850: Green portion 30x20 ft two-story, 20-in walls, splayed openings, high-pitched wood-shingle gable, south stone porch + second-level wood deck on square posts to eave, third-level gable bedroom with small wood porch; cookhouse with fireplace/oven mass; Ogden section; Bailey joining section. Match: nearest a9440214 (9.1x7.4 m, 67 m2) rejected - only the original Green portion's size, far smaller than the joined four-structure complex in Photos 1-2; reassigned to fb43d455 (22.1x10.0 m, 219 m2, 20.5 m) whose long axis/south porch side fit the complex. Frame u 25 deg NE, v NW.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "73000678"; NAME = "Old Bailey House"
GERS = "fb43d455-c225-40ea-8ccb-f4409c0ff24b"
FOOTPRINTS=[
 {'gersId': 'fb43d455-c225-40ea-8ccb-f4409c0ff24b', 'version': 4, 'outline': [[-156.507893, 20.887494], [-156.507853, 20.887412], [-156.50766, 20.887495], [-156.5077, 20.887576], [-156.507893, 20.887494]]},
]
ANG = 25; EAVE = 6.2; TOTAL = 9.0
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.36, 0.28, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-156.5077765, 20.88749425)
WKB = "01030000000100000005000000c11bd2a8409063c06f6589ce32e334409e45ef54409063c0f513ce6e2de33440982f2fc03e9063c0105d50df32e33440bc0512143f9063c0e9b6442e38e33440c11bd2a8409063c06f6589ce32e33440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

# Panelize large wall planes (<=1.8 m): single-quad walls mis-sort in
# centroid/painter renderers, drawing blank triangular facets over
# openings (stage-4 judge defect).
install_panelization(Builder, [True, 1.8])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.6)
    # Joined complex stepped along u: single-storey west cookhouse/Ogden
    # section, Bailey joining section centre, 1833 Green portion east.
    # Dining-hall annex west is outside the chosen footprint, not modelled;
    # identity/footprint flag retained (see README).
    s.walls(-11.0, -6.0, -3.8, 5.0, 0, 4.2, sides="NESW")
    s.roof_gable(-11.0, -6.0, -3.8, 5.0, 4.2, 6.6, axis="u", over=0.35, gable="wall")
    s.walls(-6.0, 4.0, -3.8, 5.0, 0, 5.6, sides="NESW")
    s.roof_gable(-6.0, 4.0, -3.8, 5.0, 5.6, 8.4, axis="u", over=0.35, gable="wall")
    s.walls(4.0, 11.0, -3.8, 5.0, 0, EAVE, sides="NESW")
    s.roof_gable(4.0, 11.0, -3.8, 5.0, EAVE, TOTAL, axis="u", over=0.4, gable="wall")
    s.box(1.5, 11.0, -5.0, -3.8, 2.95, 3.15, "trim")      # second-level wood deck
    s.box(1.5, 11.0, -5.0, -3.8, 0, 0.3, "wall")          # stone porch below
    # Regular small openings. Upper front windows only where the eave
    # clears them (centre/east); the single-storey cookhouse gets lower
    # windows and a small west gable window, nothing poking into its roof.
    front = ((-11.0, -3.8), (11.0, -3.8))
    for u in (-4.8, -2.2, 0.4, 3.0, 5.8, 8.6):
        s.win(front, (u + 11.0) / 22.0, 0.8, 3.9, 5.15)
    for u in (-9.0, -4.6, -1.2, 2.6, 8.8):
        s.win(front, (u + 11.0) / 22.0, 0.8, 1.1, 2.45)
    for u in (-6.6, 5.6):
        s.win(front, (u + 11.0) / 22.0, 1.0, 0.3, 2.45, "door")
    east = ((11.0, -3.8), (11.0, 5.0))
    for t in (0.3, 0.7):
        s.win(east, t, 0.8, 3.9, 5.15)
        s.win(east, t, 0.8, 1.1, 2.45)
    s.win(east, 0.5, 0.75, 6.6, 7.75)                     # third-level gable window
    west = ((-11.0, 5.0), (-11.0, -3.8))
    s.win(west, 0.5, 1.0, 0.3, 2.4, "door")               # cookhouse door
    s.box(-11.14, -10.92, 0.25, 0.95, 4.55, 5.35, "accent")  # cookhouse gable window
    back = ((11.0, 5.0), (-11.0, 5.0))
    for u in (-4.0, -0.5, 3.0, 6.5, 9.5):
        s.win(back, (11.0 - u) / 22.0, 0.8, 3.6, 4.9)
    for u in (-8.5, -3.5, 1.5, 7.0):
        s.win(back, (11.0 - u) / 22.0, 0.8, 1.1, 2.4)
    # Deck posts to the eave and a lattice railing (rails + balusters).
    for u in (2.0, 4.6, 7.2, 9.8, 10.85):
        s.column(u, -4.85, 0.3, EAVE, r=0.08, mat="accent")
    s.box(1.5, 11.0, -4.94, -4.8, 3.95, 4.06, "accent")
    s.box(1.5, 11.0, -4.94, -4.8, 3.48, 3.56, "accent")
    u = 1.8
    while u < 10.9:
        s.box(u, u + 0.06, -4.92, -4.82, 3.15, 3.95, "accent")
        u += 0.65
    # Cookhouse chimney at the west gable end on the ridge line; oven mass
    # kept inside the footprint, flush with the north wall.
    s.chimney(-10.35, 0.6, 5.2, 7.7, w=0.9, mat="wall")
    s.box(-11.0, -9.75, 3.4, 5.0, 0, 3.2, "wall")
    s.box(-10.9, -9.85, 3.6, 4.95, 3.2, 3.45, "trim")
    # Third-level gable porch, pulled inside the footprint east edge.
    s.box(9.7, 11.0, -1.5, 0.5, 6.35, 6.5, "accent")
    for v in (-1.3, 0.3):
        s.column(10.85, v, 6.5, 7.65, r=0.06, mat="accent")
    s.roof_shed_u(9.65, 11.0, -1.65, 0.65, 7.9, 7.65, over=0.0)
    s.band(-11.0, 11.0, -3.8, 5.0, 0, 0.45, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.2 m / ridge 9.0 m from Photos 2-3 proportion (two levels + gable room); no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "PENDING-JUDGE; reassigned from nearest candidate, anchor unverified; dining-hall annex west not in chosen footprint"}))
