#!/usr/bin/env python3
"""Sculpt St. Joseph's Catholic Church, Old (00000149), Nome, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
confident name match; footprintProblem=none (provisional, pending judge).
Local frame u at -24.4 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "00000149"; NAME = "St. Joseph's Catholic Church, Old"
GERS = "3c5f42bf-c420-498c-b45d-fcd972248331"
ANG = -24.4; EAVE = 7.6; TOTAL = 26.8
WALL = [0.94, 0.93, 0.9, 1]; ROOF = [0.3, 0.28, 0.26, 1]
ACCENT = [0.45, 0.48, 0.52, 1]; TEXTURE = "clapboard"
ANCHOR = (-165.4075965, 64.49987825)
WKB = "01030000000100000005000000a395d63a0cad64c0cbd53494ff1f5040d669ee320dad64c0135dbcc4fd1f504010c8cad409ad64c0de077b6efc1f5040def3b2dc08ad64c09680f33dfe1f5040a395d63a0cad64c0cbd53494ff1f5040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '3c5f42bf-c420-498c-b45d-fcd972248331', 'version': 1, 'outline': [[-165.407743, 64.499974], [-165.407861, 64.499864], [-165.40745, 64.499782], [-165.407332, 64.499893], [-165.407743, 64.499974]]},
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
    # Massing: steep-gabled nave; 12x12 ft tower inset at front corner (u-,
    # v- side); octagonal spire. Footprint 21.7 x 13.5 m.
    s.walls(-10.8, 10.8, -6.7, 6.7, 0, EAVE)
    s.roof_gable(-10.8, 10.8, -6.7, 6.7, EAVE, 12.4, axis="u", over=0.4)
    s.walls(-10.8, -7.1, -6.7, -3.0, 0, 15.5)                  # bell tower
    s.band(-10.8, -7.1, -6.7, -3.0, 15.1, 15.5, mat="trim", off=0.12)
    s.cone(-8.95, -4.85, 2.75, 15.5, TOTAL, "roof", seg=8)     # octagonal spire
# === stage 2: openings/features ===
    # Openings/features: rose window, front double doors, tower entry +
    # louvered arched windows, buttressed side bays with arched windows,
    # corner pinnacles, cross.
    s.win(((-10.8, -3.0), (-10.8, 6.7)), 0.52, 3.4, 7.4, 10.8, "disc")
    s.win(((-10.8, -3.0), (-10.8, 6.7)), 0.30, 1.25, 0.3, 3.1, "arch")
    s.win(((-10.8, -3.0), (-10.8, 6.7)), 0.72, 1.25, 0.3, 3.1, "arch")
    s.win(((-10.8, -6.7), (-10.8, -3.0)), 0.5, 1.6, 0.3, 3.2, "door")
    s.win(((-10.8, -6.7), (-10.8, -3.0)), 0.5, 1.1, 8.6, 11.4, "arch")
    s.win(((-10.8, -6.7), (-10.8, -3.0)), 0.5, 1.5, 12.6, 14.6, "arch")
    s.win(((-10.8, -6.7), (-7.1, -6.7)), 0.5, 1.1, 8.6, 11.4, "arch")
    s.win(((-10.8, -6.7), (-7.1, -6.7)), 0.5, 1.5, 12.6, 14.6, "arch")
    for u in (-1.5, 4.6):                                       # buttresses
        for v in (-6.7, 6.7):
            s.box(u - 0.45, u + 0.45, v - 0.55, v + 0.55, 0, 4.6, "wall")
            s.box(u - 0.35, u + 0.35, v - 0.4, v + 0.4, 4.6, 7.0, "wall")
    for t in (0.18, 0.42, 0.66, 0.88):
        s.win(((-7.1, -6.7), (10.8, -6.7)), t, 1.15, 2.6, 6.4, "gothic")
        s.win(((10.8, 6.7), (-10.8, 6.7)), t, 1.15, 2.6, 6.4, "gothic")
    for u, v in ((-10.8, -6.7), (-10.8, -3.0), (-7.1, -6.7), (-7.1, -3.0)):
        s.box(u - 0.28, u + 0.28, v - 0.28, v + 0.28, 15.5, 16.6, "wall")
        s.cone(u, v, 0.42, 16.6, 18.2, "roof", seg=8)           # corner pinnacles
    s.box(-9.02, -8.88, -4.92, -4.78, TOTAL, TOTAL + 2.2, "trim")  # cross
    s.box(-9.65, -8.25, -4.90, -4.80, TOTAL + 1.55, TOTAL + 1.68, "trim")
# === stage 3: materials/refinement (candidate) ===
    # Materials/refinement: skirting (open lower portion noted in text),
    # string courses on tower, entry ramp.
    s.band(-10.8, 10.8, -6.7, 6.7, 0, 0.7, mat="accent", off=0.06)
    for h in (5.2, 11.9):
        s.band(-10.8, -7.1, -6.7, -3.0, h, h + 0.28, mat="accent", off=0.07)
    s.box(-12.6, -10.8, -6.2, -3.5, 0, 0.35, "trim")            # entry ramp deck
    s.rail(((-12.6, -3.55), (-10.8, -3.55)), 0.35, 1.25, n=5)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.6 m / total 26.8 m. White shiplap, dark cedar-shingle steep roof/spire, grey trim. Nave eave 7.6 m, ridge 12.4 m; tower 15.5 m, spire top 26.8 m (88 ft) + cross.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
