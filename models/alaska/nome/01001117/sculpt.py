#!/usr/bin/env python3
"""Sculpt Teller Mission Orphanage (01001117), Brevig Mission, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
assumptive nearest footprint, merged/oversize polygon; footprintProblem=too-big (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at 62.7 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "01001117"; NAME = 'Teller Mission Orphanage'
GERS = "ad4234df-8e2c-4ae0-9818-3ba9c8f1395e"
ANG = 62.7; EAVE = 3.4; TOTAL = 7.4
WALL = [0.62, 0.55, 0.45, 1]; ROOF = [0.55, 0.57, 0.58, 1]
ACCENT = [0.3, 0.26, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-166.48586998000002, 65.33231363)
WKB = "0103000000010000000b00000092b7b7b68bcf64c0551a8c6c425550405d0652188acf64c0183b866c455550408f64a07c8bcf64c0539852f245555040fde0d7a38bcf64c089dcc2a94555504032f499fd8bcf64c0cacb50cb45555040cd14843c8ccf64c0fac5b6564555504026d016c68ccf64c0062cb98a455550402f3c8ace8dcf64c07e20d4a043555040d580f7448dcf64c072bad16c43555040f928c8748dcf64c09cc651144355504092b7b7b68bcf64c0551a8c6c42555040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'ad4234df-8e2c-4ae0-9818-3ba9c8f1395e', 'version': 1, 'outline': [[-166.485805, 65.332179], [-166.485607, 65.332362], [-166.485777, 65.332394], [-166.485796, 65.332377], [-166.485839, 65.332385], [-166.485869, 65.332357], [-166.485934, 65.332369], [-166.48606, 65.332253], [-166.485995, 65.33224], [-166.486018, 65.332219], [-166.485805, 65.332179]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: documented 54x28 ft (16.5x8.5 m) block inside the oversize
    # merged polygon (exact part of polygon unverified; too-big kept),
    # gable roof, shed wall dormers, south arctic entry, north generator
    # shed. Stage-5 fix: dormers shortened to the documented ~one-third
    # of the side wall (5.5 m, centred; stage 3 ran 10 m / 60%).
    s.walls(-11.0, 5.5, -8.2, 0.3, 0, EAVE)
    s.roof_gable(-11.0, 5.5, -8.2, 0.3, EAVE, TOTAL, axis="u", over=0.35)
    s.walls(-5.5, 0.0, -8.35, -6.4, EAVE, 5.6, sides="SEW")    # west shed dormer
    s.roof_shed_v(-5.5, 0.0, -8.35, -6.4, 5.6, 6.7, over=0.2)
    s.walls(-5.5, 0.0, -1.5, 0.45, EAVE, 5.6, sides="NEW")     # east shed dormer
    s.roof_shed_v(-5.5, 0.0, -1.5, 0.45, 6.7, 5.6, over=0.2)
    s.walls(-14.05, -11.0, -3.2, -0.2, 0, 2.6, sides="NSW")    # arctic entry 10x10 ft
    s.roof_gable(-14.05, -11.0, -3.2, -0.2, 2.6, 4.1, axis="u", over=0.25)
    s.walls(5.5, 7.6, -7.8, -0.4, 0, 2.5, sides="NES")         # generator shed
    s.roof_shed_u(5.5, 7.6, -7.8, -0.4, 3.2, 2.45, over=0.2)
    # Openings: dormer windows regularized (three equal sash per dormer,
    # even rhythm); gable-end paired windows both ends; west first-floor
    # double door + picture windows + uniform sash; east rhythm added.
    for t in (0.22, 0.5, 0.78):
        s.win(((-5.5, -8.35), (0.0, -8.35)), t, 1.0, 4.05, 5.35)
        s.win(((0.0, 0.45), (-5.5, 0.45)), t, 1.0, 4.05, 5.35)
    for seg in (((-11.0, -8.2), (-11.0, 0.3)), ((5.5, -8.2), (5.5, 0.3))):
        s.win(seg, 0.42, 1.1, 4.6, 6.0)
        s.win(seg, 0.58, 1.1, 4.6, 6.0)
    s.win(((-11.0, -8.2), (-11.0, 0.3)), 0.25, 1.1, 1.1, 2.7)
    s.win(((-14.05, -3.2), (-14.05, -0.2)), 0.5, 1.0, 0.2, 2.3, "door")
    s.win(((-14.05, -3.2), (-14.05, -0.2)), 0.85, 0.6, 1.3, 2.3)
    west = ((-11.0, -8.2), (5.5, -8.2))
    s.win(west, 0.06, 1.6, 0.2, 2.5, "door")
    for t in (0.22, 0.88):
        s.win(west, t, 1.7, 1.0, 2.8)                          # picture windows
    for t in (0.40, 0.55, 0.70):
        s.win(west, t, 1.05, 1.0, 2.8)
    for t in (0.18, 0.38, 0.58, 0.78):
        s.win(((5.5, 0.3), (-11.0, 0.3)), t, 1.05, 1.0, 2.8)
    s.win(((7.6, -7.8), (7.6, -0.4)), 0.3, 1.0, 0.2, 2.2, "door")
    s.win(((7.6, -7.8), (7.6, -0.4)), 0.7, 0.9, 1.0, 2.2)
    # Materials: plank skirting, post-and-pad hints, corner boards, pipe.
    s.band(-11.0, 5.5, -8.2, 0.3, 0, 0.55, mat="accent", off=0.06)
    for u in (-10.0, -6.0, -2.0, 2.0, 5.0):
        s.box(u - 0.14, u + 0.14, -8.45, -8.2, 0.0, 0.55, "accent")
    for u, v in ((-11.0, -8.2), (-11.0, 0.3), (5.5, -8.2), (5.5, 0.3)):
        s.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, 0, EAVE, "accent")
    s.chimney(3.8, -4.0, 6.6, 8.0, 0.32, mat="accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.4 m / total 7.4 m. Weathered grey-brown shiplap, corrugated metal roof. Documented 54x28 ft block inside oversize merged polygon; shed wall dormers ~1/3 side-wall length, centred.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
