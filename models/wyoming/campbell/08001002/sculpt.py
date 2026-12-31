#!/usr/bin/env python3
"""Gillette Post Office, 301 S. Gillette Ave., Gillette (08001002).
Evidence: 1935 PWA five-bay red-brick Classical Revival post office, mostly one story with two-story west facade, flat roof, concrete foundation, sandstone trim; rectangular main block approx. 52 x 75 ft, east mailing vestibule 11 x 21 ft and 45 x 10 ft loading dock with cantilevered roof on six beams; asymmetrical entrance at left of facade, six concrete steps, double ten-lite doors, five-lite round-arch transom, triangular sandstone pediment with dentils, eight-over-eight windows with sandstone sills/keystones, four four-over-four second-story windows, sandstone cornice/coping, red brick chimney at rear.
Match: No candidates in matches file: NRHP point (-104.9075, 44.4607) is ~50 km NE of 301 S. Gillette Ave. Rematched in the coordinator's raw Overture 2026-12-16.0 tiles to c1ff7104 named exactly 'Gillette Post Office' v2 at the address: main block 24.0 x 17.4 m (documented 75 x 52 ft = 22.9 x 15.8 m, footprint slightly generous) plus east loading-dock projection, flat roof_shape, height 5.85 m. Name+address+size+plan convergence; footprintProblem: none material beyond ~1.5 m plan generosity, anchor unverified.
Local frame u at 0 deg from east; coordinates are metres in that frame
relative to the footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c1ff7104-595c-4b58-9c43-38106a1af79f', 'version': 2, 'outline': [[-105.5034061, 44.2919721], [-105.5034067, 44.2921069], [-105.5034782, 44.2921068], [-105.503478, 44.2920679], [-105.5035293, 44.2920678], [-105.5035295, 44.2921111], [-105.5038229, 44.2921104], [-105.5038222, 44.291954], [-105.5035213, 44.2919547], [-105.5035216, 44.2920086], [-105.5034846, 44.2920087], [-105.5034844, 44.2919719], [-105.5034061, 44.2919721]]},
]
import math, sys
from pathlib import Path
REF = "08001002"; NAME = "Gillette Post Office"
GERS = "c1ff7104-595c-4b58-9c43-38106a1af79f"
ANG = 0; EAVE = 4.8; TOTAL = 7.4
WALL = [0.62, 0.28, 0.22, 1]; ROOF = [0.35, 0.33, 0.3, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "brick"
ANCHOR = (-105.50353006923076, 44.292031769230775)
WKB = "0103000000010000000d000000d80638ce37605ac0176c7e575f2546409645bcd037605ac0cd3747c263254640efcfa0fc38605ac0387870c1632546405a10cafb38605ac00f5b1f7b62254640fa04f5d239605ac07a9b487a622546408fc4cbd339605ac038a682e563254640759e67a23e605ac02669a3df63254640ecff779f3e605ac0dbf7a8bf5e254640b91567b139605ac0ed3488c55e2546401835a9b239605ac04c93ad896025464089c2781739605ac0e052848a60254640f502a21639605ac0edecd0555f254640d80638ce37605ac0176c7e575f254640"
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
    s.B.c = s.T(-11, 0)
    # Massing.

    s.walls(-23.3, 0.7, -8.6, 8.8, 0, 4.8)              # main block 75ft deep x 52ft facade
    s.box(-23.5, 0.9, -8.8, 9.0, 4.8, 5.05, "roof")     # flat roof/parapet cap
    s.walls(-23.3, -20.4, -8.6, 8.8, 4.8, 7.4)          # two-story west facade strip
    s.box(-23.5, -20.2, -8.8, 9.0, 7.4, 7.55, "roof")    # sandstone coping
    s.walls(0.7, 4.1, -2.35, 4.05, 0, 3.4)              # mailing vestibule 11 x 21 ft (3.4 x 6.4 m)
    s.box(0.5, 4.3, -2.55, 4.25, 3.4, 3.58, "roof")     # vestibule flat roof
    s.box(4.1, 7.1, -6.0, 7.7, 0, 0.9, "trim")          # OPEN concrete dock platform 45 x 10 ft (13.7 x 3.0 m), no side walls
    s.box(0.5, 7.6, -6.4, 8.1, 3.35, 3.58, "roof")      # cantilevered dock canopy on six beams

    # Openings/features.

    seg = ((-23.3, 8.8), (-23.3, -8.6))                  # west facade, entrance left (north)
    s.win(seg, 0.15, 1.9, 0.7, 3.4, "door")
    for t in (0.34, 0.53, 0.72, 0.90):
        s.win(seg, t, 1.25, 1.5, 3.9)                    # 8/8 first-story windows
        s.win(seg, t, 1.1, 5.5, 7.0)                     # 4/4 second-story windows
    for v in (8.8, -8.6):                                # north/south elevations
        sg = ((-23.3, v), (0.7, v)) if v > 0 else ((0.7, v), (-23.3, v))
        for t in (0.07, 0.24, 0.41, 0.58, 0.75, 0.92):  # six documented 8/8 per side
            s.win(sg, t, 1.25, 1.5, 3.9)
        s.win(sg, 0.07 if v > 0 else 0.93, 1.1, 5.5, 7.0)                  # facade-end second-story 4/4
    # East elevation: two double doors + 6/6 on vestibule east face, 6/6 on its
    # side faces and on the exposed main east wall either side (Section 7).
    eseg = ((4.1, 4.05), (4.1, -2.35))
    s.win(eseg, 0.28, 1.9, 0.9, 3.1, "door")
    s.win(eseg, 0.62, 1.9, 0.9, 3.1, "door")            # second set (boarded in 2007 photo)
    s.win(eseg, 0.88, 1.0, 1.5, 2.9)                    # vestibule 6/6
    s.win(((0.7, 4.05), (4.1, 4.05)), 0.5, 1.0, 1.5, 2.9)
    s.win(((4.1, -2.35), (0.7, -2.35)), 0.5, 1.0, 1.5, 2.9)
    s.win(((0.7, 8.8), (0.7, 4.05)), 0.5, 1.0, 1.5, 2.9)   # main east wall 6/6 (north)
    s.win(((0.7, -2.35), (0.7, -8.6)), 0.5, 1.0, 1.5, 2.9) # main east wall 6/6 (south)

    # Materials/refinement (sandstone bands kept narrow/subdued).

    s.band(-23.3, 0.7, -8.6, 8.8, 4.45, 4.65, mat="trim", off=0.05)   # sandstone sill course/cornice
    s.band(-23.3, -20.4, -8.6, 8.8, 5.2, 5.38, mat="trim", off=0.05)
    s.band(-23.3, 0.7, -8.6, 8.8, 0, 0.55, mat="trim", off=0.07)      # concrete foundation
    s.roof_gable(-23.8, -23.25, 4.9, 7.3, 3.55, 4.2, axis="u", over=0.04, mat="trim", gable="trim")  # triangular pediment
    s.box(-23.6, -23.35, 5.1, 7.1, 5.6, 6.7, "trim")                 # 'United States Post Office' plaque
    for v in (-5.6, -3.0, -0.4, 2.2, 4.8, 7.3):
        s.column(7.25, v, 0.9, 3.35, 0.09, "trim")                   # six dock canopy beams/posts, on platform
    s.chimney(-0.6, -7.4, 4.8, 7.2, 0.9, "wall")                    # rear (east, south end) red-brick chimney, per rear photo
    s.steps(((-23.3, 8.8), (-23.3, -8.6)), 0.15, w=2.6, top=0.7, n=6)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Red common-bond brick, sandstone trim/coping, dark flat roof, white door/window trim (accent dark glazing). Eave 4.8 m, facade parapet 7.4 m (Overture height 5.85 m is between the two).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix; see README"}))
