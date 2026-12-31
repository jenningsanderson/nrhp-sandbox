#!/usr/bin/env python3
"""Sculpt Church of the Holy Ascension (70000112), Unalaska, Alaska. Evidence read/seen:
nomination Section 7 text + Photos PDF (see README evidence quotes).
confident point-in-footprint, merged polygon; complex; footprintProblem=one-of-several (judge-confirmed; stage-5 fix, pending re-judge).
Local frame u at -72.4 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "70000112"; NAME = 'Church of the Holy Ascension'
GERS = "5dfe8f5b-61e7-4ca1-9851-bbae2b623772"
ANG = -72.4; EAVE = 5.4; TOTAL = 15.9
WALL = [0.94, 0.93, 0.9, 1]; ROOF = [0.62, 0.3, 0.24, 1]
ACCENT = [0.25, 0.42, 0.34, 1]; TEXTURE = "clapboard"
ANCHOR = (-166.538242125, 53.8768117875)
WKB = "010300000001000000110000002e89586937d164c09316d3f13df04a408a21399938d164c0c132dbba40f04a402d8320f638d164c0d9603cde3ff04a40dd61139939d164c062e2ea5b41f04a40655c27e439d164c0790a140c42f04a40c76c24643bd164c0aa10ea7d3ef04a40cd2cf8233bd164c0045cebe63df04a40f7c54a713ad164c0e7ec53443cf04a401718682d3bd164c02f8be4863af04a40e5d022db39d164c03197546d37f04a403b67b04e3ad164c014e0055b36f04a400c14c2b439d164c0151450f234f04a407ecfa33d39d164c00247020d36f04a40ae7081ba37d164c0f28b5c8132f04a40087d9f6035d164c078431a1538f04a4090fbb1a437d164c0e75ce5643df04a402e89586937d164c09316d3f13df04a40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '5dfe8f5b-61e7-4ca1-9851-bbae2b623772', 'version': 1, 'outline': [[-166.538014, 53.87689], [-166.538159, 53.876975], [-166.538203, 53.876949], [-166.538281, 53.876995], [-166.538317, 53.877016], [-166.5385, 53.876907], [-166.538469, 53.876889], [-166.538384, 53.876839], [-166.538474, 53.876786], [-166.538312, 53.876691], [-166.538368, 53.876659], [-166.538294, 53.876616], [-166.538237, 53.876649], [-166.538053, 53.876541], [-166.537766, 53.876711], [-166.538042, 53.876874], [-166.538014, 53.87689]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing (documented dims): tower W, narthex, nave with pyramidal
    # roof, N/S chapel wings, E apse. Stage-5 fix: chapels set to the
    # documented 21 ft extension from the nave and 32'4.5" depth
    # (6.4 x 9.87 m), giving the documented 79'8" (24.3 m) facade width;
    # stage-3 chapels were 5.75 x 6.0 m. Church offset within the merged
    # polygon remains unverified (one-of-several kept, no shift invented).
    s.walls(-17.5, -13.1, -2.25, 2.25, 0, 13.2)                # bell tower
    s.walls(-13.1, -9.0, -5.75, 5.75, 0, EAVE)                 # narthex
    s.roof_gable(-13.1, -9.0, -5.75, 5.75, EAVE, 8.2, axis="u", over=0.35)
    s.walls(-9.0, 5.0, -5.75, 5.75, 0, EAVE)                   # nave
    s.pyramid(-2.0, 0.0, 7.4, 6.15, EAVE, 9.6)                 # pyramidal nave roof
    s.walls(-4.87, 5.0, -12.15, -5.75, 0, 4.9, sides="SEW")    # south chapel
    s.roof_hip(-4.87, 5.0, -12.15, -5.75, 4.9, EAVE + 0.6, inset=2.6, over=0.3)
    s.walls(-4.87, 5.0, 5.75, 12.15, 0, 4.9, sides="NEW")      # north chapel
    s.roof_hip(-4.87, 5.0, 5.75, 12.15, 4.9, EAVE + 0.6, inset=2.6, over=0.3)
    s.walls(5.0, 8.0, -5.75, 5.75, 0, 4.9, sides="NES")        # apse
    s.roof_hip(5.0, 8.0, -5.75, 5.75, 4.9, EAVE + 0.6, inset=1.6, over=0.3)
    # Openings: regular arched windows throughout (tower, narthex, nave,
    # chapels, apse); tower circle motif; chapel doors on outer walls.
    s.win(((-17.5, -2.25), (-17.5, 2.25)), 0.5, 1.7, 0.3, 2.9, "door")
    s.win(((-17.5, -2.25), (-17.5, 2.25)), 0.5, 1.05, 6.4, 8.6, "arch")
    s.win(((-17.5, -2.25), (-17.5, 2.25)), 0.5, 1.5, 10.2, 11.7, "disc")
    s.win(((-17.5, -2.25), (-13.1, -2.25)), 0.5, 1.05, 0.3, 2.7, "door")
    s.win(((-17.5, -2.25), (-13.1, -2.25)), 0.5, 1.05, 6.4, 8.6, "arch")
    s.win(((-13.1, 2.25), (-17.5, 2.25)), 0.5, 1.05, 6.4, 8.6, "arch")
    for t in (0.3, 0.7):
        s.win(((-13.1, -5.75), (-9.0, -5.75)), t, 1.1, 1.5, 3.9, "arch")
        s.win(((-9.0, 5.75), (-13.1, 5.75)), t, 1.1, 1.5, 3.9, "arch")
    s.win(((-9.0, -5.75), (-4.87, -5.75)), 0.5, 1.1, 1.5, 3.9, "arch")
    s.win(((-4.87, 5.75), (-9.0, 5.75)), 0.5, 1.1, 1.5, 3.9, "arch")
    south_ch = ((-4.87, -12.15), (5.0, -12.15))
    s.win(south_ch, 0.25, 1.1, 0.3, 2.6, "door")
    for t in (0.55, 0.82):
        s.win(south_ch, t, 1.1, 1.5, 3.9, "arch")
    north_ch = ((5.0, 12.15), (-4.87, 12.15))
    s.win(north_ch, 0.75, 1.1, 0.3, 2.6, "door")
    for t in (0.18, 0.45):
        s.win(north_ch, t, 1.1, 1.5, 3.9, "arch")
    s.win(((-4.87, -12.15), (-4.87, -5.75)), 0.5, 1.1, 1.5, 3.9, "arch")
    s.win(((-4.87, 5.75), (-4.87, 12.15)), 0.5, 1.1, 1.5, 3.9, "arch")
    s.win(((8.0, -5.75), (8.0, 5.75)), 0.3, 1.1, 1.5, 3.9, "arch")
    s.win(((8.0, -5.75), (8.0, 5.75)), 0.7, 1.1, 1.5, 3.9, "arch")
    # Tower cupola: octagonal drum with arched windows, green onion dome.
    s.cyl(-15.3, 0.0, 1.85, 13.2, 14.4, "wall", seg=8)
    s.win(((-16.15, -1.85), (-14.45, -1.85)), 0.5, 0.8, 13.45, 14.25, "arch")
    s.win(((-17.15, -0.85), (-17.15, 0.85)), 0.5, 0.8, 13.45, 14.25, "arch")
    s.cone(-15.3, 0.0, 2.2, 14.4, 15.2, "accent", seg=12)
    s.cone(-15.3, 0.0, 1.3, 15.2, TOTAL, "accent", seg=12)
    s.box(-15.37, -15.23, -0.07, 0.07, TOTAL, TOTAL + 1.6, "trim")
    s.box(-15.75, -14.85, -0.06, 0.06, TOTAL + 1.15, TOTAL + 1.27, "trim")
    s.box(-15.6, -15.0, -0.06, 0.06, TOTAL + 0.6, TOTAL + 0.7, "trim")
    # Nave cupola: octagonal drum with arched windows, green onion dome.
    s.cyl(-2.0, 0.0, 1.7, 9.3, 10.5, "wall", seg=8)
    s.win(((-2.8, -1.7), (-1.2, -1.7)), 0.5, 0.75, 9.55, 10.3, "arch")
    s.win(((-1.2, 1.7), (-2.8, 1.7)), 0.5, 0.75, 9.55, 10.3, "arch")
    s.cone(-2.0, 0.0, 2.05, 10.5, 11.3, "accent", seg=12)
    s.cone(-2.0, 0.0, 1.2, 11.3, 12.1, "accent", seg=12)
    s.box(-2.07, -1.93, -0.07, 0.07, 12.1, 13.5, "trim")
    s.box(-2.42, -1.58, -0.06, 0.06, 13.05, 13.16, "trim")
    for v in (-8.95, 8.95):
        s.box(0.04, 0.16, v - 0.06, v + 0.06, 6.0, 7.0, "trim")
        s.box(-0.2, 0.4, v - 0.05, v + 0.05, 6.65, 6.74, "trim")
    # Materials: water-table band, tower cornice, corner boards, chapel
    # foundation skirts.
    s.band(-13.1, 5.0, -5.75, 5.75, 0.55, 0.72, mat="trim", off=0.07)
    s.band(-17.5, -13.1, -2.25, 2.25, 12.75, 13.2, mat="trim", off=0.1)
    s.band(-17.5, -13.1, -2.25, 2.25, 0, 0.7, mat="accent", off=0.06)
    s.band(-4.87, 5.0, -12.15, -5.75, 0, 0.55, mat="accent", off=0.06)
    s.band(-4.87, 5.0, 5.75, 12.15, 0, 0.55, mat="accent", off=0.06)
    for u, v in ((-17.5, -2.25), (-17.5, 2.25), (-13.1, -2.25), (-13.1, 2.25)):
        s.box(u - 0.1, u + 0.1, v - 0.1, v + 0.1, 0, 13.2, "trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 5.4 m / total 15.9 m. White shiplap, red wood-shingle roofs, green onion domes, white trim. Chapels at documented 21 ft extension / 32\'4.5" depth (79\'8" facade); tower dome top 15.9 m (52 ft) + cross. One-of-several kept.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint one-of-several"}))
