#!/usr/bin/env python3
"""Cambria Casino, N of Newcastle, Newcastle (80004058).
Evidence: 1927 two-story sandstone Tudor/medieval lodge (Flying V Cambria Inn), irregular L plan: north-south wing 32 x 106 ft, east-west wing 60 x 106 ft, wings joined over only 16 ft with notch at SW corner of L, semi-circular towered stairwell flanking east-west breezeway, random ashlar sandstone walls, dark half-timbering with stucco nogging, prominent ashlar chimney stacks, first-floor segmental-arch arcades, ballroom on second floor of east-west wing with gable roof ridge ~20 ft above dance floor and small upper windows, chapel/museum at north end with nine stained-glass windows and steeply gabled open-timber roof, turret with neon V, asbestos shingle roofs replacing wood.
Match: Candidate 58843799 'Cambria Casino' v1 accepted: exact name, 1.9 m from NRHP point, 976 m2 vs documented L wings ~906 m2. In 18-degree frame N-S wing 11.7 x 32.8 m (documented 9.8 x 32.3 m) and E-W wing 30.5 m long (documented 32.3 m). footprintProblem: E-W wing footprint depth ~20-28 m exceeds documented 60 ft (18.3 m), likely including enclosed veranda/additions; modelled main wing at 20 m depth; SW footprint excess left unfilled after stage 5 (documented notch), anchor unverified. Bath house/stables (contributing) not in this footprint, not modelled.
Local frame u at 18 deg from east; coordinates are metres in that frame
relative to the footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '58843799-0766-483b-8b27-9dd7d4ce4b00', 'version': 1, 'outline': [[-104.1932542, 43.9558722], [-104.1933724, 43.9558501], [-104.1932677, 43.9555603], [-104.1932208, 43.9555691], [-104.1931345, 43.9553302], [-104.1930263, 43.9553505], [-104.1930546, 43.9554289], [-104.1928083, 43.955475], [-104.1928701, 43.9556461], [-104.1931533, 43.955593], [-104.1932542, 43.9558722]]},
]
import math, sys
from pathlib import Path
REF = "80004058"; NAME = "Cambria Casino"
GERS = "58843799-0766-483b-8b27-9dd7d4ce4b00"
ANG = 18; EAVE = 6.2; TOTAL = 12.4
WALL = [0.68, 0.58, 0.45, 1]; ROOF = [0.38, 0.34, 0.30, 1]; ACCENT = [0.25, 0.18, 0.12, 1]; TEXTURE = "stone"
ANCHOR = (-104.19312876363637, 43.95559523636364)
WKB = "0103000000010000000b0000002334dd465e0c5ac0ea132f055afa4540bd7ca136600c5ac06db0cb4b59fa4540e2b77c7f5e0c5ac090edc6cc4ffa45400c3ac6ba5d0c5ac0b9c8981650fa4540ad4ece505c0c5ac0c9f08e4248fa45402571fb8a5a0c5ac0cfdbd8ec48fa4540e955ae015b0c5ac09e93837e4bfa45406eb99ff8560c5ac0a3923a014dfa454014f8d4fb570c5ac06506859c52fa454054a7a89f5c0c5ac0ada415df50fa45402334dd465e0c5ac0ea132f055afa4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    # Massing. Stage-5 largest-discrepancy fix: the invented SW gabled
    # block that filled the footprint excess south of the west end is
    # REMOVED (restoring the documented SW notch / 16-ft wing contact;
    # the footprint excess stays flagged as footprintProblem, not filled
    # with unevidenced massing), and the semi-circular tower is moved to
    # flank the east-west breezeway on the south face, as photographed.

    s.walls(-9.0, 21.0, -20.0, 0.0, 0, 6.2)              # east-west ballroom wing 106 x 60 ft
    s.roof_gable(-9.0, 21.0, -20.0, 0.0, 6.2, 10.6, axis="u", over=0.4, gable="wall")
    s.walls(-11.0, -1.0, 0.0, 32.0, 0, 5.6)              # north-south wing 32 x 106 ft
    s.roof_gable(-11.0, -1.0, 0.0, 32.0, 5.6, 8.9, axis="v", over=0.4, gable="wall")
    s.cyl(-4.5, -21.2, 2.4, 0, 9.3, "wall", seg=16)      # semi-circular tower flanking breezeway, protruding south
    s.cyl(-4.5, -21.2, 2.65, 9.3, 9.55, "trim", seg=16)  # tower eave ring
    s.cone(-4.5, -21.2, 2.8, 9.55, 12.0, "accent", seg=16)  # conical turret cap, dark shingle
    # Chapel/museum north end: distinct, steeper-gabled volume
    s.walls(-11.0, -1.0, 23.0, 32.0, 0, 6.3)
    s.roof_gable(-11.0, -1.0, 23.0, 32.0, 6.3, 10.4, axis="v", over=0.4, gable="wall")

    # Openings/features.

    for u in (-0.5, 4.0, 8.5, 13.0, 17.5):                # south arcade: regular segmental arches east of tower
        t = (u + 9.0) / 30.0
        s.win(((-9.0, -20.0), (21.0, -20.0)), t, 2.1, 0.9, 3.9, "arch")
    for u in (-7.5, -1.5, 3.0, 10.5, 16.5, 19.5):    # small regular ballroom upper windows
        t = (u + 9.0) / 30.0
        s.win(((-9.0, -20.0), (21.0, -20.0)), t, 1.05, 4.85, 5.85)
    s.win(((-5.7, -23.65), (-3.3, -23.65)), 0.5, 0.85, 4.6, 6.4, "arch")  # tower window, south
    s.win(((-5.7, -23.65), (-3.3, -23.65)), 0.5, 0.7, 1.4, 3.0, "arch")   # tower window, lower
    s.win(((-9.0, -20.0), (-7.6, -20.0)), 0.5, 1.3, 0.15, 3.1, "door")    # breezeway gateway west of tower
    s.win(((-9.0, -14.0), (-9.0, -6.0)), 0.5, 1.6, 1.4, 4.2, "arch")      # west gable-end window
    for v in (6, 12, 18, 27):                            # N-S wing west windows
        t = v / 32.0
        s.win(((-11.0, 0.0), (-11.0, 32.0)), t, 1.3, 1.4, 3.9, "arch")
    for v in (8, 16, 24):                                # N-S wing east windows
        s.win(((-1.0, 32.0), (-1.0, 0.0)), 1 - v / 32.0, 1.3, 1.4, 3.9, "arch")
    s.win(((21.0, -20.0), (21.0, 0.0)), 0.5, 1.8, 1.2, 4.2, "arch")  # east gable end
    for u in (-8.6, -6.0, -3.4):                          # chapel: nine stained-glass windows (3 north)
        s.win(((u - 1.2, 32.0), (u + 1.2, 32.0)), 0.5, 1.35, 1.6, 4.9, "arch")
    for v in (25.0, 27.5, 30.0):                          # chapel 3 west + 3 east
        s.win(((-11.0, v - 1.1), (-11.0, v + 1.1)), 0.5, 1.15, 1.8, 4.6, "arch")
        s.win(((-1.0, v + 1.1), (-1.0, v - 1.1)), 0.5, 1.15, 1.8, 4.6, "arch")

    # Materials/refinement.

    s.chimney(2.0, -10.0, 7.0, 12.4, 2.7, "wall")        # massive ashlar chimney stacks
    s.chimney(16.0, -10.0, 7.0, 12.4, 2.7, "wall")
    s.chimney(-6.0, 18.0, 6.5, 10.2, 1.6, "wall")
    for _u in (0.5, 7.0, 13.5):                          # half-timber gable dormers, plural, south slope
        s.box(_u - 1.5, _u + 1.5, -20.3, -18.6, 6.0, 7.7, "trim")
        s.roof_gable(_u - 1.5, _u + 1.5, -20.3, -18.6, 7.7, 8.9, axis="v", over=0.15, gable="trim")
        s.win(((_u - 1.5, -20.3), (_u + 1.5, -20.3)), 0.5, 1.5, 6.3, 7.45, mat="accent")
        for _du in (-1.35, 0.0, 1.35):                   # dark timber studs on dormer face
            s.box(_u + _du - 0.09, _u + _du + 0.09, -20.45, -20.28, 6.05, 7.65, "accent")
    # Half-timbering proper: stucco upper band + dark studs/rails, south face
    s.box(-9.0, 21.0, -20.14, -19.98, 4.45, 6.2, "trim")
    for _u in [x * 1.5 - 8.25 for x in range(20)]:
        s.box(_u - 0.1, _u + 0.1, -20.3, -20.12, 4.45, 6.2, "accent")
    s.box(-9.0, 21.0, -20.3, -20.12, 4.45, 4.68, "accent")
    s.box(-9.0, 21.0, -20.3, -20.12, 5.98, 6.2, "accent")
    s.band(-9.0, 21.0, -20.0, 0.0, 4.15, 4.45, mat="accent", off=0.09)  # dark half-timber band
    s.band(-11.0, -1.0, 0.0, 32.0, 4.15, 4.45, mat="accent", off=0.09)
    s.band(-9.0, 21.0, -20.0, 0.0, 0, 0.6, mat="trim", off=0.07)  # stone plinth
    # Neon V finial on turret: two slanted accent bars meeting at cap apex
    for _sgn in (-1, 1):
        _p = [s.T(-4.5 + _sgn * 0.55, -21.2), s.T(-4.5, -21.2)]
        s.B.g.quad("accent", [_p[0][0], 12.75, -_p[0][1]], [_p[1][0], 11.95, -_p[1][1]],
                   [_p[1][0], 12.12, -_p[1][1]], [_p[0][0], 12.92, -_p[0][1]])

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Random ashlar sandstone, cream stucco/half-timber dormer with dark timber band, dark shingle gable roofs, massive stone chimneys. Eave 6.2 m, ballroom ridge 10.6 m, chimneys 12.4 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; see README"}))
