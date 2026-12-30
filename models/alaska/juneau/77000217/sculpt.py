#!/usr/bin/env python3
"""Bergmann Hotel, Juneau (77000217). Evidence: Section 7 + Photos p.1.
Rectangular three-storied shingled hotel (1913), 66 windows, full basement,
severe unembellished facade whose shingle texture is the main feature, dining
wing added 1926 later demolished. Nearest footprint 0.2m. Origin = anchor."""
import math, sys
from pathlib import Path

REF = "77000217"; NAME = 'Bergmann Hotel'
GERS = "723ae7ce-9be7-413d-abd9-9df7a3f54f94"
ANG = 42; EAVE = 9.6; TOTAL = 10.4
WALL = [0.62, 0.56, 0.5, 1]; ROOF = [0.36, 0.34, 0.33, 1]; ACCENT = [0.2, 0.21, 0.23, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.409599, 58.302653)
WKB = "0103000000010000000900000074ce4f711ccd60c006f52d73ba264d4086c613411ccd60c0bf4868cbb9264d407c2766bd18cd60c0b0fecf61be264d40705f07ce19cd60c038328ffcc1264d405da626c11bcd60c0bc783f6ebf264d409301a08a1bcd60c0d4d4b2b5be264d40682096cd1ccd60c022a64412bd264d402d95b7231ccd60c0cac2d7d7ba264d4074ce4f711ccd60c006f52d73ba264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '723ae7ce-9be7-413d-abd9-9df7a3f54f94', 'version': 4, 'outline': [[-134.409722, 58.302565], [-134.409699, 58.302545], [-134.40927, 58.302685], [-134.4094, 58.302795], [-134.409638, 58.302717], [-134.409612, 58.302695], [-134.409766, 58.302645], [-134.409685, 58.302577], [-134.409722, 58.302565]]},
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
    seg_walls(s, -11.5, 17.5, -9.5, 5.8, 0, EAVE)
    s.box(-11.8, 17.8, -9.8, 6.1, EAVE, TOTAL, "roof")            # flat roof/parapet
    # === stage 2: openings/features ===
    front = ((-11.5, 5.8), (17.5, 5.8))
    for f in (1.4, 4.6, 7.8):
        for t in (0.08, 0.20, 0.32, 0.44, 0.56, 0.68, 0.80, 0.92):
            if f == 1.4 and t == 0.44: continue
            s.win(front, t, 1.1, f, f + 1.9)
    s.win(front, 0.44, 1.6, 0.2, 3.2, "door")
    back = ((17.5, -9.5), (-11.5, -9.5))
    for f in (1.4, 4.6, 7.8):
        for t in (0.12, 0.30, 0.48, 0.66, 0.84):
            s.win(back, t, 1.1, f, f + 1.9)
    for seg in (((17.5, 5.8), (17.5, -9.5)), ((-11.5, -9.5), (-11.5, 5.8))):
        for f in (1.4, 4.6, 7.8):
            for t in (0.28, 0.55, 0.82):
                s.win(seg, t, 1.1, f, f + 1.9)
    # === stage 3: materials/refinement ===
    s.band(-11.5, 17.5, -9.5, 5.8, 0, 0.9, mat="accent", off=0.07)  # basement
    s.band(-11.5, 17.5, -9.5, 5.8, 9.05, 9.6, mat="trim", off=0.1)  # plain cornice
    s.box(0.2, 3.4, 5.8, 7.0, 3.45, 3.7, "accent")                # entry canopy
    s.steps(((-1.0, 5.8), (4.6, 5.8)), 0.5, w=2.2, top=0.45, n=3)
    s.chimney(12.0, -2.0, TOTAL, 11.8, 0.8, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Three stories + basement: eave 9.6m, parapet 10.4m; Overture height 5.32m is a slope/partial reading.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
