#!/usr/bin/env python3
"""Hale Pa'i (76000662). Evidence read/seen: rectilinear 22 x 60 ft, coral/lava-rubble bearing walls ~2 ft cement-plastered, two-story with full basement, high-pitched gable clipped eaves wood shingles, NE front five first-floor windows + entry by wood bridge, SW six, SE end two + attic louvers, NW end one + louver and lattice gabled basement projection, basement smaller windows. Match: only candidate 78caa0a7 (250 m2 merged blob 34.8 m from point); its straight NE edge is 16.5 m, close to documented 60 ft (18.3 m), so body modelled 16.5x6.7 m along that edge, rest of footprint treated as merged neighbour. Frame u 101 deg NNW, v WSW rear.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "76000662"; NAME = "Hale Pa'i"
GERS = "78caa0a7-09a3-4742-b607-d5a935ff724e"
FOOTPRINTS=[
 {'gersId': '78caa0a7-09a3-4742-b607-d5a935ff724e', 'version': 1, 'outline': [[-156.6592937, 20.8911217], [-156.6593021, 20.8911532], [-156.6592941, 20.8911551], [-156.6593243, 20.8912687], [-156.6594532, 20.8912384], [-156.6594457, 20.89121], [-156.6594716, 20.891204], [-156.6594515, 20.8911283], [-156.6594255, 20.8911344], [-156.6594146, 20.8910933], [-156.6592937, 20.8911217]]},
]
ANG = 101; EAVE = 4.6; TOTAL = 7.4
WALL = [0.91, 0.89, 0.83, 1]; ROOF = [0.42, 0.38, 0.33, 1]
ACCENT = [0.28, 0.23, 0.18, 1]; TEXTURE = "stucco"
ANCHOR = (-156.65938763, 20.89117071)
WKB = "0103000000010000000b000000affe19ef189563c084413e8d20e43440e4b5b700199563c0cbb9b99d22e4344044bef0ef189563c0e2299abd22e43440a93e462f199563c0cd727e2f2ae43440c3e7983d1a9563c07af0243328e434409c5fde2d1a9563c040deab5626e4344081542f641a9563c07b1002f225e434408a39083a1a9563c0420af9fb20e43440c09481031a9563c03057506221e4344028b0a5ec199563c04a2fc5b01ee43440affe19ef189563c084413e8d20e43440"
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
    # Rectilinear coral/lava-rubble block along the merged footprint's NE
    # edge; documented 22 x 60 ft, modelled 16.5 x 6.7 m inside it. The
    # rest of the footprint is treated as merged neighbour (flag retained).
    s.walls(-7.5, 9.0, -8.6, -1.9, 0, EAVE, sides="NESW")
    s.roof_gable(-7.5, 9.0, -8.6, -1.9, EAVE, TOTAL, axis="u", over=0.3, gable="wall")
    # Section 7 counts at regular rhythm, small double-hung sash; basement
    # smaller windows in the same placement on every side.
    front = ((-7.5, -8.6), (9.0, -8.6))                   # NE: five + entry
    for t in (0.10, 0.27, 0.62, 0.79, 0.93):
        u = -7.5 + 16.5 * t
        s.box(u - 0.43, u + 0.43, -8.72, -8.5, 2.6, 4.0, "accent")
        s.box(u - 0.35, u + 0.35, -8.72, -8.5, 0.55, 1.35, "accent")
    s.win(front, 0.45, 1.05, 1.55, 3.75, "door")          # main entry (bridge level)
    back = ((9.0, -1.9), (-7.5, -1.9))                    # SW: six + basement
    for t in (0.08, 0.24, 0.40, 0.56, 0.72, 0.88):
        s.win(back, t, 0.85, 2.6, 4.0)
        s.win(back, t, 0.7, 0.55, 1.35)
    se = ((-7.5, -1.9), (-7.5, -8.6))                     # SE end: two + louvers
    for t in (0.3, 0.7):
        s.win(se, t, 0.85, 2.6, 4.0)
        s.win(se, t, 0.7, 0.55, 1.35)
        s.box(-7.68, -7.42, -8.6 + 6.7 * t - 0.38, -8.6 + 6.7 * t + 0.38,
              5.0, 5.8, "accent")
    nw = ((9.0, -8.6), (9.0, -1.9))                       # NW end: one + louver
    s.win(nw, 0.5, 0.85, 2.6, 4.0)
    s.win(nw, 0.22, 0.7, 0.55, 1.35)
    s.box(8.92, 9.18, -5.63, -4.87, 5.0, 5.8, "accent")
    # Wood entry bridge at entry level: deck on four posts, side rails
    # with balusters, steps down at the far end.
    s.box(-1.8, 0.6, -10.4, -8.6, 1.28, 1.5, "accent")
    for u in (-1.6, 0.4):
        for v in (-10.2, -8.85):
            s.column(u, v, 0, 1.28, r=0.08, mat="accent")
    for u0, u1 in ((-1.8, -1.68), (0.48, 0.6)):
        s.box(u0, u1, -10.4, -8.6, 2.25, 2.36, "accent")
        v = -10.3
        while v < -8.7:
            s.box(u0, u1, v, v + 0.06, 1.5, 2.25, "accent")
            v += 0.45
    for i in range(3):
        s.box(-1.2, 0.0, -10.4 - (i + 1) * 0.3, -10.4 - i * 0.3,
              0, 1.05 - i * 0.35, "trim")
    # NW lattice gabled projection inside the footprint edge (u <= 9.4):
    # open lattice frame, not a solid block, with concrete steps inside.
    for v in (-6.2, -4.3):
        s.column(9.32, v, 0, 2.1, r=0.07, mat="accent")
        for u in (9.0, 9.15, 9.3):
            s.box(u, u + 0.06, v - 0.06, v + 0.06, 0, 2.1, "accent")
        s.box(8.95, 9.4, v - 0.06, v + 0.06, 1.95, 2.1, "accent")
    v = -6.1
    while v < -4.4:
        s.box(9.28, 9.4, v, v + 0.06, 0, 2.1, "accent")
        v += 0.32
    s.box(9.28, 9.4, -6.2, -4.3, 1.95, 2.1, "accent")
    s.box(8.95, 9.35, -5.7, -4.8, 0, 0.35, "trim")        # concrete steps
    s.box(8.95, 9.2, -5.7, -4.8, 0.35, 0.7, "trim")
    s.roof_gable(8.8, 9.35, -6.45, -4.05, 2.1, 2.85, axis="u", over=0.03, gable="accent")
    s.band(-7.5, 9.0, -8.6, -1.9, 0, 0.5, mat="trim", off=0.06)
    s.band(-7.5, 9.0, -8.6, -1.9, 1.95, 2.15, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.6 m / ridge 7.4 m from HABS photos proportion (basement+first floor, steep gable); no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "PENDING-JUDGE; merged/oversize footprint, modelled body follows documented 22-ft width inside it; anchor unverified"}))
