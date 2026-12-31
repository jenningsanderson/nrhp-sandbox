#!/usr/bin/env python3
"""Ainsworth House, Spring Creek Rd, Big Trails (86002321).
Evidence: nomination Section 7 + continuation sheets and Photos 1-10
(1985) read/viewed. Two abutting buildings: 1886 one-storey rough-sawn
frame house (roof already seriously deteriorated in 1985) and, abutting
its southern elevation, a substantial 1.5-storey dovetailed notched-log
house (1890 first storey, 1911 half-storey raised with clapboards),
metal-clad gabled roof with two gabled dormers with fixed windows,
southern-elevation second-storey doorway, eastern-room windows expanded
to doorways, western-room window likewise expanded, gun portal in the
northwestern corner, sill-log foundation. Photos show the log house:
long east/west eave facades with expanded doorways and a dormer each,
south gable with boarded upper door + window and low cellar openings,
lower frame building abutting to the north.
Match: sole candidate within 300 m, 86176a84 (47.0 m2, 5.9 x 8.0 m,
Overture height 4.51 m), score 0.0 / 113.3 m from the matches point --
but that point is the centroid of a circumscribed NRHP boundary polygon,
not a building point. Explicit reassignment on convergence: candidate
centroid (-107.313755, 43.796859) sits ~2 m from the published NRHP
coordinates 43.796858, -107.313731; it is isolated, with the next
Overture buildings 318 m+ north, matching Section 7 ('approximately
300 meters south of the modern buildings of the Greet Ranch', west bank
of Crooked Creek, cottonwoods); size/height fit the 1.5-storey log
house. The 1886 frame portion abutting north is NOT in the footprint
(deteriorated roof / tree cover; ML footprint is the log house only) and
is flagged, not modelled -- complexes model the matched building only.
u=east, v=north; footprint rect u -3.52..2.35, v -3.18..4.78, ridge N-S.
Sculpt origin = footprint ring vertex-mean anchor (incl. closing vertex).
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': '86176a84-dd3c-41cc-8c6e-64c6b07b2a4b', 'version': 4, 'outline': [[-107.313718, 43.796823], [-107.313718, 43.796895], [-107.313791, 43.796895], [-107.313791, 43.796823], [-107.313718, 43.796823]]},
]
import math, sys
from pathlib import Path

REF = "86002321"; NAME = "Ainsworth House"
GERS = "86176a84-dd3c-41cc-8c6e-64c6b07b2a4b"
ANG = 0; EAVE = 2.7; TOTAL = 4.25  # stage 5: lower/shallower per photos (judge fix 1)
WALL = [0.42, 0.32, 0.22, 1]; ROOF = [0.45, 0.46, 0.45, 1]  # hewn logs / metal roof
ACCENT = [0.16, 0.14, 0.12, 1]; TEXTURE = "clapboard"  # horizontal log courses
ANCHOR = (-107.3137472, 43.7968518)
WKB = "01030000000100000005000000a88aa9f413d45ac0aed9ca4bfee54540a88aa9f413d45ac047acc5a700e64540ddb1d82615d45ac047acc5a700e64540ddb1d82615d45ac0aed9ca4bfee54540a88aa9f413d45ac0aed9ca4bfee54540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,0.45]  # stage 5: fine panels -> continuous walls, regular rectangular openings (no bowties)
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
U0, U1, V0, V1 = -3.52, 2.35, -3.18, 4.78  # footprint rect, m about anchor

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.45)
    s.B.c = s.T(-0.6, 0.8)
    # Stage 1 massing: 1.5-storey log house, ridge N-S, metal gable roof.
    s.walls(U0, U1, V0, V1, 0, EAVE)
    s.roof_gable(U0, U1, V0, V1, EAVE, TOTAL, axis="v", over=0.35)
    # STAGE2-BEGIN
    # Openings/features from Section 7 + photos.
    east = ((U1, V0), (U1, V1)); west = ((U0, V1), (U0, V0))
    south = ((U1, V0), (U0, V0)); north = ((U0, V1), (U1, V1))
    for t in (0.28, 0.58):  # eastern room windows expanded to doorways (photo 5)
        s.win(east, t, 0.95, 0, 2.15, "door")
    s.win(west, 0.55, 0.95, 0, 2.15, "door")   # western room window expanded (photo 7)
    s.win(west, 0.85, 0.8, 0.9, 2.0)           # west boarded opening, south end (photo 7)
    s.win(west, 0.06, 0.22, 1.5, 1.95)         # gun portal, NW corner
    s.win(south, 0.58, 0.9, 2.3, 3.8, mat="trim")  # boarded 2nd-storey south door: pale boards, distinct from gable window
    s.win(south, 0.38, 0.75, 2.7, 3.55)        # south gable window
    for t in (0.25, 0.75):                     # low cellar openings, south
        s.win(south, t, 0.6, 0.15, 0.65)
    s.win(north, 0.5, 0.95, 0, 2.15, "door")   # doorway into 1886 frame house
    s.win(north, 0.82, 0.7, 2.7, 3.5)          # north gable window
    s.dormer(U1 - 0.45, -0.6, "E", 2.95, w=0.8, h=0.75, depth=1.0)  # east dormer, small/low in slope
    s.dormer(U0 + 0.45, -1.4, "W", 2.95, w=0.8, h=0.75, depth=1.0)  # west dormer, offset as photographed
    # STAGE2-END
    # STAGE3-BEGIN
    # Materials/refinement (stage 5): sill-log foundation; 1911 clapboard
    # half-storey as a proud log-brown course only under the eaves (no pale
    # eave band), dovetailed log corner ends in wall material (no cream posts).
    s.band(U0, U1, V0, V1, 0, 0.26, mat="accent", off=0.08)
    s.band(U0, U1, V0, V1, 2.3, EAVE, mat="wall", off=0.05)
    for cu in (U0, U1):
        for cv in (V0, V1):
            s.box(cu - 0.13, cu + 0.13, cv - 0.13, cv + 0.13, 0, EAVE, "wall")
    # STAGE3-END
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Log house eave 2.7 m, ridge 4.25 m (stage 5, shallower per 1985 photos; Overture height 4.51 m); 1.5 storeys per Section 7/photos.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True,
                              "heldReason": "pending-rejudge (stage 5 fix round); explicit reassignment to sole candidate 86176a84 (published NRHP coords on centroid, ~300 m south of modern Greet Ranch per Section 7); footprint is log house only, 1886 frame portion north not in footprint and not modelled; anchor unverified"}))
