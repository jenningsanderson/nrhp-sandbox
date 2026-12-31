#!/usr/bin/env python3
"""Gillette City Hall (1936), 400 S. Gillette Ave., Gillette (100004422).
Evidence: 1936 tall one-story Art Deco brick city hall, original 90 ft E-W x 50 ft N-S, flat roof with brick parapet, symmetrical five-bay east facade, advanced stepped brick entrance pavilion projecting above parapet with four stepped pilasters, lanterns, stone 'CITY HALL' plaque, single door with sidelights/eight-light transom, eight-over-eight windows with rowlock sills/soldier lintels, secondary soldier-course cornice with recessed rectangles; 1967 two-story west addition 33 x 60 ft, about 4 ft higher, lighter brick, north storefront/awning and second-story windows.
Match: Top candidate 944738ce 'City Hall Mall' v2 accepted: point-in-footprint, polygon overlap 0.64, 38.0 x 19.0 m vs documented 90+33 ft E-W (37.5 m) x 60 ft max N-S (18.3 m). Exact size convergence including 1967 addition. footprintProblem: none; anchor unverified.
Local frame u at 0 deg from east; coordinates are metres in that frame
relative to the footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '944738ce-4abe-453d-b5a2-52f36385935a', 'version': 2, 'outline': [[-105.5046173, 44.2909675], [-105.5042747, 44.29097], [-105.5042767, 44.2911105], [-105.5046241, 44.291108], [-105.5046241, 44.2911024], [-105.5047514, 44.2911015], [-105.5047491, 44.2909385], [-105.5046169, 44.2909395], [-105.5046173, 44.2909675]]},
]
import math, sys
from pathlib import Path
REF = "100004422"; NAME = "Gillette City Hall (1936)"
GERS = "944738ce-4abe-453d-b5a2-52f36385935a"
ANG = 0; EAVE = 5.2; TOTAL = 7.2
WALL = [0.64, 0.3, 0.24, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.16, 0.24, 0.2, 1]; TEXTURE = "brick"
ANCHOR = (-105.5045724, 44.291022822222224)
WKB = "01030000000100000009000000bc1f5ca64b605ac075594c6c3e254640d02c640946605ac0fe0e45813e254640a1a8c71146605ac0d882de1b432546408091e1c24b605ac04fcde506432546408091e1c24b605ac0c0e4ebd7422546400ee7d0d84d605ac085285fd042254640de4b2bcf4d605ac0db5207793d25464092a0aea44b605ac0abce6a813d254640bc1f5ca64b605ac075594c6c3e254640"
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
    s.B.c = s.T(5, 0)
    # Stage 1 massing.

    s.walls(-4.0, 23.6, -6.0, 9.5, 0, 5.2)               # 1936 original 90 x 50 ft
    s.box(-4.2, 23.8, -6.2, 9.7, 5.2, 5.45, "roof")     # flat roof/parapet
    s.walls(-14.2, -4.0, -9.3, 8.7, 0, 6.4)             # 1967 west addition 33 x 60 ft, ~4 ft higher
    s.box(-14.4, -3.8, -9.5, 8.9, 6.4, 6.65, "roof")
    s.box(23.6, 24.15, -0.6, 4.1, 0, 7.2, "wall")       # stepped entrance pavilion

    # Stage 2 openings/features.

    seg = ((23.6, 9.5), (23.6, -6.0))                    # east five-bay facade
    for t in (0.10, 0.30, 0.70, 0.90):
        s.win(seg, t, 1.35, 1.5, 4.2)                    # 8/8 windows
    s.win(((24.15, 4.1), (24.15, -0.6)), 0.5, 1.5, 0.3, 3.4, "door")
    for t in (0.18, 0.38, 0.58, 0.78, 0.93):             # north side original
        s.win(((-4.0, 9.5), (23.6, 9.5)), t, 1.3, 1.6, 4.2)
    for t in (0.25, 0.55, 0.85):                         # south side
        s.win(((23.6, -6.0), (-4.0, -6.0)), t, 1.3, 1.6, 4.2)
    for t in (0.22, 0.5, 0.78):                          # addition north storefront + upper
        s.win(((-14.2, 8.7), (-4.0, 8.7)), t, 1.7, 0.7, 3.4)
        s.win(((-14.2, 8.7), (-4.0, 8.7)), t, 1.2, 4.4, 5.8)
    for t in (0.25, 0.55, 0.85):                         # addition west side
        s.win(((-14.2, -9.3), (-14.2, 8.7)), t, 1.3, 1.2, 3.2)
        s.win(((-14.2, -9.3), (-14.2, 8.7)), t, 1.2, 4.4, 5.8)

    # Stage 3 materials/refinement.

    s.band(-4.0, 23.6, -6.0, 9.5, 4.55, 4.85, mat="wall", off=0.10)   # soldier-course secondary cornice
    s.band(-4.0, 23.6, -6.0, 9.5, 0, 0.6, mat="trim", off=0.07)      # water table/foundation
    for v in (-0.6, 0.7, 2.8, 4.1):                                   # stepped pilasters
        s.box(23.6, 24.35, v - 0.28, v + 0.28, 0, 6.7, "wall")
    s.box(24.15, 24.3, 0.7, 2.8, 5.2, 6.1, "trim")                   # CITY HALL plaque
    s.roof_shed_u(23.9, 25.3, 0.2, 3.3, 3.9, 3.35, over=0.05, mat="accent")  # green entry awning
    s.box(-14.2, -4.0, 8.7, 9.9, 3.55, 3.75, "roof")                 # addition north awning
    s.steps(((24.15, 4.1), (24.15, -0.6)), 0.5, w=2.2, top=0.35, n=2)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Red stretcher-bond brick (addition slightly lighter, same material), dark flat membrane roof, dark-green window trim/awning, stone plaque. Original eave 5.2 m (Overture 5.05 m), addition 6.4 m, pavilion 7.2 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-judge; see README match decision"}))
