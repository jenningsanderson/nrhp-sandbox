#!/usr/bin/env python3
"""Malta Lodge No. 17 AF&AM, 521 Arapahoe St, Thermopolis (100007161).
Evidence: NPS nomination Text/Photos NOT digitized (pdfhost returns a
placeholder PNG, checked in cache 2026-12-30); substitute evidence is the
historic Masonic Temple photograph published by Malta Lodge #17 /
Alliance for Historic Wyoming (maltalodge17.org, historicwyoming.org),
viewed: two-story brick block, ground-floor storefront with two display
windows + central door + side lodge door, upper paired arched windows
flanking a pale stone Masonic cross (MASONIC / 1906), panelled brick
parapet, stone quoins, plain side wall, small rear chimney. Built
1905-06 (cornerstone 1905, cross dated 1906). Mapillary: no panoramas
within 300 m (searched 2026-12-30).
Match: top candidate e32315bf, score 90, NRHP point in footprint.
Footprint is stepped: west block 11.4 m wide (south frontage) x 24.9 m
deep = the lodge; middle/east parts step back north in two stages and
are modelled as a lower annex (identity/height unverified - may be a
merged neighbour/addition). u east, v north, coordinates in metres
about the footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e32315bf-33bc-4874-8a9f-d91ffe26b953', 'version': 2, 'outline': [[-108.2107395, 43.64715], [-108.2110774, 43.647156], [-108.2110849, 43.646933], [-108.2109427, 43.6469305], [-108.2109408, 43.6469853], [-108.2108579, 43.6469838], [-108.2108561, 43.6470368], [-108.2107434, 43.6470348], [-108.2107395, 43.64715]]},
]
import math, sys
from pathlib import Path

REF = "100007161"; NAME = "Malta Lodge No. 17 AF&AM"
GERS = "e32315bf-33bc-4874-8a9f-d91ffe26b953"
ANG = 0; EAVE = 8.4; TOTAL = 9.4
WALL = [0.55, 0.32, 0.24, 1]; ROOF = [0.32, 0.30, 0.28, 1]  # red brick / flat roof
ACCENT = [0.16, 0.19, 0.21, 1]; TEXTURE = "brick"  # dark storefront glass
ANCHOR = (-108.21090534, 43.64702628)
WKB = "010300000001000000090000006d1e87c17c0d5bc09fcdaacfd5d245402e7bc84a820d5bc081b4ff01d6d245407c8b3d6a820d5bc001da56b3ced245401e75cf15800d5bc079245e9eced245401859d70d800d5bc0123f106ad0d245409b2622b27e0d5bc05a057b5dd0d24540606a95aa7e0d5bc07da7131ad2d2454043b6e2d17c0d5bc0dcaf4c09d2d245406d1e87c17c0d5bc09fcdaacfd5d24540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,0.7]  # stage 5: fine panels -> continuous brick, regular rectangular openings (no bowties)
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.7)
    s.B.c = s.T(0, 0)
    # Stage 1 massing: two-story west lodge block (south frontage) +
    # stepped lower annex filling the middle/east footprint, flat roofs
    # behind parapets, rear chimney (historic photo).
    s.walls(-14.4, -3.0, -10.5, 14.2, 0, EAVE)
    for k in range(12):  # flat roof recessed behind parapet, segmented planes
        s.box(-13.9, -3.5, -10.0 + k * 1.975, -10.0 + (k + 1) * 1.975, EAVE - 0.55, EAVE - 0.42, "roof")
    # Stage 5: unverified annex kept visually subordinate (lower, plain,
    # no invented openings) and flagged provisional in README/extras.
    s.walls(-3.0, 3.9, -4.6, 14.0, 0, 3.7)                  # middle annex step
    s.box(-3.0, 3.9, -4.6, 14.0, 3.7, 3.82, "roof")
    s.walls(3.9, 13.2, 1.0, 13.8, 0, 3.7)                   # east annex step
    s.box(3.9, 13.2, 1.0, 13.8, 3.7, 3.82, "roof")
    s.chimney(-6.0, 11.0, 7.8, TOTAL, w=0.95, mat="wall")    # rear chimney
    # Stage 2 openings/features: storefront, paired arched upper windows,
    # pale Masonic cross, side/rear/annex openings (historic photo).
    front = ((-14.4, -10.5), (-3.0, -10.5))
    s.win(front, 0.18, 2.4, 0.55, 3.45)                     # display windows, symmetric
    s.win(front, 0.66, 2.4, 0.55, 3.45)                     # about the central door
    s.win(front, 0.42, 1.25, 0, 2.7, "door")                # central store door
    s.win(front, 0.42, 1.25, 2.8, 3.55)                     # transom
    s.win(front, 0.89, 1.05, 0, 2.9, "door")                # lodge side door
    s.win(front, 0.20, 1.55, 4.85, 7.05, "arch")            # paired arched windows
    s.win(front, 0.80, 1.55, 4.85, 7.05, "arch")            # symmetric about the cross
    # Stage 5: legible raised pale Masonic cross centred between the arches
    # (lettering MASONIC/1906 not modelled as text).
    s.box(-9.01, -8.39, -10.84, -10.5, 4.55, 7.45, "trim")  # Masonic cross, upright
    s.box(-9.55, -7.85, -10.84, -10.5, 6.3, 6.85, "trim")   # Masonic cross, arm
    east = ((-3.0, -10.5), (-3.0, -4.6))                    # exposed east wall
    s.win(east, 0.5, 1.0, 4.9, 6.7)
    # West wall plain in the historic photo: no invented west openings.
    back = ((-3.0, 14.2), (-14.4, 14.2))
    s.win(back, 0.3, 1.1, 0, 2.6, "door"); s.win(back, 0.65, 1.2, 4.9, 6.7)
    # Annex openings removed (stage 5): no evidence; plain subordinate mass
    # only, provisional pending digitized nomination / current imagery.
    # Stage 3 materials/refinement: panelled parapet, stone quoins,
    # storefront cornice, plinth, annex coping (historic photo).
    s.band(-14.4, -3.0, -10.5, 14.2, 7.55, 7.8, mat="trim", off=0.07)
    s.band(-14.4, -3.0, -10.5, 14.2, 3.6, 3.95, mat="trim", off=0.09)
    s.band(-14.4, -3.0, -10.5, 14.2, 0, 0.45, mat="trim", off=0.06)
    s.band(-14.4, -3.0, -10.5, 14.2, 7.8, 8.28, mat="wall", off=0.12)   # parapet proud of roof
    s.band(-14.4, -3.0, -10.5, 14.2, 8.28, EAVE, mat="trim", off=0.16)  # stone coping
    for i in range(6):                                      # parapet panels, front
        u = -13.7 + i * 1.85
        s.box(u, u + 1.25, -10.82, -10.5, 7.92, 8.24, "wall")
    for u in (-14.4, -3.0):                                 # stone quoin blocks, front corners
        for k in range(10):
            s.box(u - 0.34, u + 0.34, -10.8, -10.42, k * 0.84, k * 0.84 + 0.56, "trim")
    s.band(-3.0, 13.2, -4.6, 14.0, 3.45, 3.7, mat="trim", off=0.06)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-story brick lodge parapet 8.4 m, chimney 9.4 m (historic-photo proportion; Overture height 6.21 m); stepped east annex modelled 3.7 m plain/subordinate, unverified/provisional.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True,
                              "heldReason": "pending-rejudge (stage 5 fix round); nomination not digitized, historic-photo substitute; stepped east footprint modelled as lower annex, identity unverified; anchor unverified"}))
