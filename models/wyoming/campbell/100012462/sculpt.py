#!/usr/bin/env python3
"""Clinker Stone House, 509 Elk Creek Road, Weston (100012462).
Evidence: NPS Text/Photos 2 KB placeholders; substitute nomination PDF from City of Gillette GHPC (509-elk-creek-road.pdf) read: c.1940 rectangular multi-story Minimal Traditional ranch house facing west to Elk Creek Road, side-gable roof on north-south axis, rubble clinker stone in concrete mortar, raised-seam metal roof, clinker stone chimney through north gable peak, metal lap siding in gable ends/second story, full-width shed-roofed west porch (recent), centered west entrance with 8/8 windows either side plus smaller third, south facade two 8/8 lower + paired 1/1 upper, east shed dormer (1960s) + enclosed clinker-stone porch, poured concrete foundation/basement in hillside.
Match: Candidate 383c2efc v4 accepted: 13.6 m from NRHP point, centroid matches published 44.7996,-105.4935, 9.7 x 12.8 m includes west porch + east enclosed porch, height 3.73 m (eave). Larger candidates bacb4d44 (177 m2, north) and 7b3ae8bb (281 m2) are ranch outbuildings/modern farmhouse per setting description. footprintProblem: ML outline slightly irregular, anchor unverified.
Local frame u at 0 deg from east; coordinates are metres in that frame
relative to the footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '383c2efc-ddbe-4857-9fad-c7d9aebd709e', 'version': 4, 'outline': [[-105.4935892, 44.7996057], [-105.4935743, 44.7994975], [-105.4934829, 44.7995038], [-105.4934897, 44.7995536], [-105.493467, 44.7995552], [-105.493475, 44.7996136], [-105.4935892, 44.7996057]]},
]
import math, sys
from pathlib import Path
REF = "100012462"; NAME = "Clinker Stone House"
GERS = "383c2efc-ddbe-4857-9fad-c7d9aebd709e"
ANG = 0; EAVE = 3.1; TOTAL = 5.9
WALL = [0.48, 0.34, 0.28, 1]; ROOF = [0.28, 0.29, 0.3, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "stone"
ANCHOR = (-105.4935239, 44.79956215714286)
WKB = "010300000001000000070000002aea27f7965f5ac0fc98c57a596646405a29a9b8965f5ac0ecdd1fef55664640a8284d39955f5ac08c03f923566646406c9ad255955f5ac015b3b9c557664640efa99cf6945f5ac062ac25d35766464031992a18955f5ac0eab70abd596646402aea27f7965f5ac0fc98c57a59664640"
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
    # Massing.

    s.walls(-3.2, 2.8, -6.5, 5.8, 0, 3.1)                # stone main body, gable N-S
    s.roof_gable(-3.2, 2.8, -6.5, 5.8, 3.1, 5.0, axis="v", over=0.35, gable="trim")  # pitch lowered toward photos (was ridge 5.6)  # white gable ends
    s.roof_shed_u(-5.3, -3.1, -6.5, 5.8, 2.45, 3.05, over=0.15)  # full-width west shed porch
    s.walls(2.8, 4.4, -0.8, 5.7, 0, 2.6)                 # east enclosed stone porch
    s.roof_shed_u(2.7, 4.55, -0.9, 5.8, 3.0, 2.55, over=0.12)

    # Openings/features.

    seg = ((-3.2, 5.8), (-3.2, -6.5))                    # west facade under porch
    s.win(seg, 0.47, 1.05, 0.25, 2.45, "door")
    for t in (0.22, 0.72):                               # 8/8 symmetrically flanking centred door
        s.win(seg, t, 1.05, 1.15, 2.55)
    s.win(seg, 0.07, 0.8, 1.3, 2.4)                     # smaller third 8/8 near north end
    for t in (0.30, 0.70):                               # south facade lower + upper pair
        s.win(((2.8, -6.5), (-3.2, -6.5)), t, 1.05, 1.15, 2.55)
        s.win(((2.8, -6.5), (-3.2, -6.5)), t, 0.75, 3.55, 4.45)
    for t in (0.11, 0.27):                               # east lower: 6/6 southern end + 1/1 just north
        s.win(((2.8, -6.5), (2.8, 5.8)), t, 1.0, 1.15, 2.55)
    s.win(((4.4, 5.7), (4.4, -0.8)), 0.62, 1.0, 1.1, 2.3)  # enclosed porch window
    s.win(((4.4, 5.7), (4.4, -0.8)), 0.25, 0.95, 0.1, 2.25, "door")  # porch panel door
    s.win(((2.8, 5.7), (4.4, 5.7)), 0.5, 0.9, 1.1, 2.3)    # porch north window in lap siding
    s.win(((-3.2, 5.8), (2.8, 5.8)), 0.72, 1.1, 1.15, 2.55)  # north paired window

    # Materials/refinement.

    s.chimney(-0.2, 5.75, 3.0, 5.9, 0.65, "wall")  # slender stack, small cap        # clinker chimney through north gable peak
    for v in (-6.1, -3.2, -0.2, 2.8, 5.4):
        s.column(-5.15, v, 0, 2.45, 0.09, "wall")        # west porch natural-wood posts
    # Long 1960s east shed dormer: white metal lap siding face at the eave,
    # three full evenly-spaced 1/1 upper windows (Section 7 / Fig. 3-4).
    s.walls(0.4, 2.95, -5.8, -0.6, 3.05, 4.5, mat="trim", sides="NSE")
    s.roof_shed_u(0.3, 3.1, -5.9, -0.5, 4.95, 4.55, over=0.1)
    for t in (0.2, 0.5, 0.8):
        s.win(((2.95, -5.8), (2.95, -0.6)), t, 0.85, 3.35, 4.35)  # full dormer 1/1s
    s.box(2.78, 4.43, -0.83, 5.73, 1.7, 2.48, "trim")    # enclosed-porch upper wood/lap siding over stone partial walls
    s.band(-3.2, 2.8, -6.5, 5.8, 0, 0.45, mat="trim", off=0.06)  # concrete foundation
    s.steps(((-3.2, 5.8), (-3.2, -6.5)), 0.47, w=1.6, top=0.25, n=2)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Dark reddish-brown rubble clinker stone, white metal lap siding gable ends/east dormer/porch upper, dark gray raised-seam metal roof, white window frames. Eave 3.1 m, ridge 5.0 m, chimney 5.9 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix; see README"}))
