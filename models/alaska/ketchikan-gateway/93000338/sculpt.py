#!/usr/bin/env python3
"""Chief Kashakes House, Saxman (93000338). Evidence: Section 7 + Photos
p.1 (house + eagle totem pole). Square two-story balloon-framed clan house,
approx 28x28 ft, log pile foundation, hipped roof, shiplap siding with
cornerboards, 6/6 sash, front porch partly removed, non-contributing flat-roof
garage abutting left elevation, totem poles flanking. Footprint (313m2) covers
house+garage+porch, flagged too-big. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "93000338"; NAME = 'Chief Kashakes House'
GERS = "c8a09dd2-dfa7-41d1-b4f0-1db73de507ef"
ANG = 142; EAVE = 5.6; TOTAL = 8.2
WALL = [0.68, 0.62, 0.55, 1]; ROOF = [0.32, 0.29, 0.27, 1]; ACCENT = [0.2, 0.21, 0.23, 1]; TEXTURE = "clapboard"
ANCHOR = (-131.59744320000001, 55.31864186666667)
WKB = "01030000000100000007000000cc0de1f31e7360c0bbd7a436cca84b400d3fee11207360c04b3ca06ccaa84b402967de601e7360c0cbb7e3f2c4a84b4065cd7e931c7360c06a4716d5c7a84b40ee7fdb6e1d7360c0da249a9bcaa84b4071e82d1e1e7360c0ab306c83c9a84b40cc0de1f31e7360c0bbd7a436cca84b40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'c8a09dd2-dfa7-41d1-b4f0-1db73de507ef', 'version': 1, 'outline': [[-131.5975284, 55.3187321], [-131.5976648, 55.3186775], [-131.5974583, 55.3185104], [-131.5972383, 55.3185984], [-131.5973429, 55.3186831], [-131.5974265, 55.3186497], [-131.5975284, 55.3187321]]},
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
    # 8.5x8.5m house + abutting garage inside footprint u[-13.2,13.5] v[-7.5,12].
    seg_walls(s, -9.5, -1.0, -4.0, 4.5, 0.5, EAVE)
    s.roof_hip(-9.5, -1.0, -4.0, 4.5, EAVE, TOTAL, inset=3.6, over=0.55)
    seg_walls(s, -1.0, 5.0, -3.5, 2.5, 0.3, 3.1, sides="NES")         # garage (non-contributing)
    s.box(-1.2, 5.2, -3.7, 2.7, 3.1, 3.35, "roof")
    # === stage 2: openings/features ===
    front = ((-9.5, 4.5), (-1.0, 4.5))                            # SW front, Tongass Hwy
    for t in (0.2, 0.5, 0.8):
        s.win(front, t, 1.0, 3.7, 5.3)                           # three 6/6, second floor
    for t in (0.2, 0.8):
        s.win(front, t, 1.0, 1.4, 3.1)
    s.win(front, 0.5, 1.2, 0.6, 3.1, "door")                      # nine-light door
    for seg in (((-9.5, -4.0), (-9.5, 4.5)), ((-1.0, 4.5), (-1.0, -4.0))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.0, 3.7, 5.3)
            s.win(seg, t, 1.0, 1.4, 3.1)
    back = ((-1.0, -4.0), (-9.5, -4.0))
    s.win(back, 0.5, 1.1, 0.6, 3.0, "door")
    for t in (0.22, 0.78):
        s.win(back, t, 1.0, 3.7, 5.3)
    s.win(((5.0, 2.5), (5.0, -3.5)), 0.5, 3.2, 0.4, 2.7, "door") # garage door
    # === stage 3: materials/refinement ===
    s.box(-9.5, -1.0, 4.5, 6.3, 0.35, 0.6, "trim")                # surviving porch deck
    s.roof_shed_v(-9.5, -1.0, 4.5, 6.3, 3.35, 3.0, over=0.25)
    for u in (-9.2, -5.25, -1.3):
        s.column(u, 6.1, 0.6, 3.05, r=0.09)
    for u in (-9.0, -5.25, -1.5):                                 # log piles
        for v in (-3.6, 4.1):
            s.cyl(u, v, 0.22, 0, 0.55, mat="accent", seg=8)
    s.chimney(-3.6, 1.8, 6.8, 8.9, 0.55, mat="accent")            # firebrick chimney, front roof plane
    for u, h in ((-11.5, 9.5), (1.5, 7.5)):                       # flanking totem poles (photo)
        s.cyl(u, 7.6, 0.32, 0, h, mat="accent", seg=10)
        s.box(u - 0.85, u + 0.85, 7.35, 7.85, h - 0.7, h - 0.25, "accent")  # eagle wings approx
    s.band(-9.5, -1.0, -4.0, 4.5, 0.5, 0.85, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Two stories: eave 5.6m, hipped ridge 8.2m (Photo p.1 proportion). No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
