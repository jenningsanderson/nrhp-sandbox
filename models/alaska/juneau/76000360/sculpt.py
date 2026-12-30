#!/usr/bin/env python3
"""Wickersham House, Juneau (76000360). Evidence: Section 7 + Photos p.1.
1.5-story shiplap house painted white, full concrete basement, high shingled
gabled roof enclosing full-length attic with windows at each end, box cornices,
full-length first-floor sun-porch on the true front, entrance at back off 7th
St with centre dormer gable pyramided from the first-story roof slope.
Point-in-footprint match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "76000360"; NAME = 'Wickersham House'
GERS = "c3e94ff7-fb72-4be0-a9b0-06ea0899b2f1"
ANG = 132; EAVE = 4.3; TOTAL = 8.4
WALL = [0.91, 0.9, 0.86, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.24, 0.26, 0.28, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.4122115, 58.303171)
WKB = "010300000001000000050000002e3718ea30cd60c0b5a4a31ccc264d4082c5e1cc2fcd60c0ba2d910bce264d4011ab3fc230cd60c0c573b680d0264d40bd1c76df31cd60c0c0eac891ce264d402e3718ea30cd60c0b5a4a31ccc264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c3e94ff7-fb72-4be0-a9b0-06ea0899b2f1', 'version': 2, 'outline': [[-134.412221, 58.303104], [-134.412085, 58.303163], [-134.412202, 58.303238], [-134.412338, 58.303179], [-134.412221, 58.303104]]},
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
    seg_walls(s, -5.5, 5.5, -5.3, 5.3, 0.8, EAVE)
    s.roof_gable(-5.5, 5.5, -5.3, 5.3, EAVE, TOTAL, axis="u", over=0.5)
    seg_walls(s, -5.5, 5.5, 5.3, 7.1, 0.8, 3.6, sides="NEW")          # front sun-porch
    s.roof_shed_v(-5.5, 5.5, 5.3, 7.1, 3.95, 3.6, over=0.3)
    # === stage 2: openings/features ===
    porch = ((-5.5, 7.1), (5.5, 7.1))                            # sun-porch glass
    for t in (0.14, 0.32, 0.50, 0.68, 0.86):
        s.win(porch, t, 1.5, 1.25, 3.35)
    back = ((5.5, -5.3), (-5.5, -5.3))                            # 7th St entrance side
    s.win(back, 0.5, 1.2, 0.9, 3.3, "door")
    for t in (0.18, 0.82):
        s.win(back, t, 1.1, 1.5, 3.3)
    for seg in (((5.5, 5.3), (5.5, -5.3)), ((-5.5, -5.3), (-5.5, 5.3))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.1, 1.5, 3.3)
        s.win(seg, 0.5, 0.95, 5.2, 6.7)                          # attic gable window
    s.dormer(0.0, -4.1, "S", 4.0, w=2.2, h=2.0, depth=1.8)       # centre dormer gable, back
    # === stage 3: materials/refinement ===
    s.band(-5.5, 5.5, -5.3, 5.3, 0, 0.85, mat="accent", off=0.07) # concrete basement
    s.band(-5.5, 5.5, -5.3, 5.3, 3.95, 4.3, mat="trim", off=0.12) # box cornice
    s.steps(((5.5, -5.3), (-5.5, -5.3)), 0.5, w=1.9, top=0.9, n=4)
    s.chimney(2.8, 0.0, 6.6, 9.2, 0.75, mat="accent")
    for u in (-5.3, 5.3):
        s.box(u - 0.14, u + 0.14, 6.95, 7.23, 0.8, 3.6, "trim")   # sun-porch corner posts
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '1.5 stories, high gable: eave 4.3m, ridge 8.4m; Overture height 4.16m (eave).')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
