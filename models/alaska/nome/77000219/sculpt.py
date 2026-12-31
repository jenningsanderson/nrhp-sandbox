#!/usr/bin/env python3
"""Sculpt Berger, Jacob, House (77000219), Nome, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
confident nearest footprint; footprintProblem=wrong-shape (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at -83.7 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "77000219"; NAME = 'Berger, Jacob, House'
GERS = "aa42bab2-530c-453b-9209-ea59530e2b37"
ANG = -83.7; EAVE = 6.2; TOTAL = 10.4
WALL = [0.55, 0.48, 0.4, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.16, 0.21, 0.25, 1]; TEXTURE = "clapboard"
ANCHOR = (-165.41166162142855, 64.49983681428571)
WKB = "0103000000010000000f0000006925636b2cad64c09624cff5fd1f50401904560e2dad64c0e97e4e41fe1f5040c2983e852dad64c0bafd4d83fd1f504013ff66182dad64c00db78d50fd1f5040f233e48e2dad64c0a895f892fc1f50408783296f2cad64c03898970dfc1f504060b653292cad64c08b20297dfc1f504096b5a8aa2bad64c0d8bd7042fc1f504043160e292bad64c03df60e12fd1f50407ea1ecd22bad64c019ef7d60fd1f50401938a0a52bad64c0e3aa0da9fd1f5040169dd1fb2bad64c00137e6d0fd1f50404f1d50db2bad64c00d9de804fe1f50403149c0432cad64c0fba42435fe1f50406925636b2cad64c09624cff5fd1f5040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'aa42bab2-530c-453b-9209-ea59530e2b37', 'version': 1, 'outline': [[-165.411672, 64.499876], [-165.41175, 64.499893], [-165.411807, 64.499848], [-165.411755, 64.499836], [-165.411811, 64.499791], [-165.411674, 64.499759], [-165.411641, 64.499786], [-165.41158, 64.499772], [-165.411519, 64.499821], [-165.4116, 64.49984], [-165.411578, 64.499857], [-165.411619, 64.499867], [-165.411604, 64.499879], [-165.411653, 64.499891], [-165.411672, 64.499876]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: two-story block, modified hip roof, extruding massive
    # center gable (front = -v) with pyramidal shingled top, bay window
    # below it, enclosed vestibule to one side. Wrong-shape flag kept.
    s.walls(-6.2, 7.6, -5.6, 5.8, 0, EAVE)
    s.roof_hip(-6.2, 7.6, -5.6, 5.8, EAVE, 9.0, inset=3.4, over=0.45)
    s.walls(-2.4, 2.8, -7.6, -4.6, 0, 7.4, sides="SEW")        # center gable block
    s.pyramid(0.2, -6.1, 3.0, 1.9, 7.4, TOTAL)                 # pyramidal top
    s.walls(-4.6, -2.6, -7.0, -5.2, 0, 3.1, sides="SEW")       # vestibule
    s.roof_hip(-4.6, -2.6, -7.0, -5.2, 3.1, 3.9, inset=0.8, over=0.25)
    # Stage-5 fix: the documented exceptional glass. Accent darkened to
    # glass (was white, so windows read blank). Ground floor facade: six
    # windows -- three in the bay (large centre + narrow sides) and three
    # large flanking windows -- plus the enclosed glass-door vestibule.
    # Second floor facade: three extra-large windows, the two flanking
    # ones horizontal, centre one tall in the gable. Circular Captain's
    # windows enlarged on both sides of the centre gable / master bedroom.
    s.box(-1.9, 2.3, -7.85, -7.55, 0.5, 3.3, "accent")         # glazed bay volume
    s.box(-2.05, 2.45, -8.0, -7.45, 3.3, 3.48, "trim")         # bay cap
    s.box(-2.05, 2.45, -8.0, -7.45, 0.25, 0.5, "trim")         # bay base
    bay = ((-1.9, -7.85), (2.3, -7.85))
    s.win(bay, 0.5, 1.9, 0.7, 3.1)
    s.win(bay, 0.13, 0.75, 0.7, 3.1)
    s.win(bay, 0.87, 0.75, 0.7, 3.1)
    front = ((-6.2, -5.6), (7.6, -5.6))
    for u, w in ((-5.2, 1.5), (4.6, 1.6), (6.7, 1.1)):
        s.win(front, (u + 6.2) / 13.8, w, 0.9, 3.0)
    s.win(((-4.6, -7.0), (-2.6, -7.0)), 0.5, 1.05, 0.25, 2.5, "door")
    s.win(((-4.6, -7.0), (-4.6, -5.2)), 0.5, 0.9, 1.1, 2.7)   # vestibule glass
    s.win(((-2.4, -7.6), (2.8, -7.6)), 0.5, 2.0, 4.15, 6.85)  # extra-large centre
    for u in (-4.6, 5.4):
        s.win(front, (u + 6.2) / 13.8, 2.4, 4.55, 6.0)         # extra-large horizontal
    s.win(((-2.4, -7.6), (-2.4, -4.6)), 0.5, 1.35, 5.0, 6.35, "disc")  # Captain's W
    s.win(((2.8, -4.6), (2.8, -7.6)), 0.5, 1.35, 5.0, 6.35, "disc")    # Captain's E
    # Side and rear glass enlarged to the same regular large rhythm.
    for t in (0.2, 0.5, 0.8):
        s.win(((7.6, 5.8), (-6.2, 5.8)), t, 1.6, 0.95, 3.0)
        s.win(((7.6, 5.8), (-6.2, 5.8)), t, 1.6, 4.1, 5.95)
    for seg in (((-6.2, 5.8), (-6.2, -5.6)), ((7.6, -5.6), (7.6, 5.8))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.5, 0.95, 3.0)
            s.win(seg, t, 1.5, 4.1, 5.95)
    # Materials: boxed eave band, floor band, foundation, chimney, steps.
    s.band(-6.2, 7.6, -5.6, 5.8, 5.9, 6.2, mat="trim", off=0.1)
    s.band(-6.2, 7.6, -5.6, 5.8, 3.25, 3.5, mat="trim", off=0.06)
    s.band(-6.2, 7.6, -5.6, 5.8, 0, 0.4, mat="accent", off=0.06)
    s.chimney(-4.8, 2.5, 7.6, 9.6, 0.6, mat="accent")
    s.steps(((-4.6, -7.0), (-2.6, -7.0)), 0.5, w=1.5, top=0.4, n=2)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.2 m / total 10.4 m. Shingle-clad upper story, lighter siding below, dark shingle roofs, white trim, dark plate glass. Exceptional glazing: six ground-floor facade windows, three extra-large second-floor windows, circular Captain's windows both gable sides.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint wrong-shape"}))
