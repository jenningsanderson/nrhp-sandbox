#!/usr/bin/env python3
"""Emmetsburg Public Library, 10th St on Courthouse Sq (83000397).
Evidence: Iowa Site Inventory (Section 7 equivalent) + Photos 1-2 viewed.
1911-12 Carnegie library, A. T. Simmons; brick side-gable-end type with
projecting entrance vestibule in centre of long side; stepped stone corner
buttresses (quoin-like) on centre pavilion; stone stringcourse around entire
building engaging window lintels; raised basement, tall main floor, tile
gable roof, round window in vestibule gable, arched entrance, front stoop
altered 1970s; grouping with courthouse+jail on square, behind courthouse.
Match: top candidate 9d1cbd60, 14.3 m from NRHP point, 181 m2 rectangle
12.1 (E-W) x 15.5 m (N-S): long axis N-S, so long/front side faces east
(Carnegie address 804 Monroe St; NRHP point east of footprint) -- modelled
front east, gable ends north+south. footprintProblem: plain rectangle
merges vestibule projection into outline (no projection in polygon);
identity assumptive nearest of only two candidates, unverified; Mapillary
no coverage. u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9d1cbd60-e41c-4513-b7c2-50b88d130813', 'version': 4, 'outline': [[-94.6983474, 43.0887746], [-94.6984922, 43.0887727], [-94.6984887, 43.0886345], [-94.6983439, 43.0886365], [-94.6983474, 43.0887746]]},
]
import math, sys
from pathlib import Path

REF = "83000397"; NAME = "Emmetsburg Public Library"
GERS = "9d1cbd60-e41c-4513-b7c2-50b88d130813"
ANG = 0; EAVE = 5.8; TOTAL = 9.0
WALL = [0.48, 0.27, 0.20, 1]; ROOF = [0.45, 0.28, 0.20, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-94.69841805, 43.08870458)
WKB = "01030000000100000005000000c90f4bb9b1ac57c095db51f75c8b4540b6e0a018b4ac57c089a361e75c8b454009c8f209b4ac57c00e661360588b45401cf79caab1ac57c0af5dda70588b4540c90f4bb9b1ac57c095db51f75c8b4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    return s

def massing(s):
    # main block west of vestibule; outline x -6..6, y -7.7..7.7
    s.walls(-5.9, 4.2, -7.6, 7.6, 0, EAVE)
    s.roof_gable(-5.9, 4.2, -7.6, 7.6, EAVE, TOTAL, axis="v", over=0.5)  # side gable, ridge N-S
    # projecting entrance PAVILION, centre of east long side: taller and
    # deeper than stage 3, shaped parapet/gable (stage 5; chimney removed --
    # not evident in photo per judge)
    s.walls(4.2, 6.45, -2.65, 2.65, 0, 6.45)
    s.roof_gable(4.2, 6.45, -2.65, 2.65, 6.45, 8.65, axis="u", over=0.4)
    s.box(6.3, 6.58, -1.15, 1.15, 6.45, 7.3, "wall")           # shaped parapet block, east face
    s.box(6.3, 6.58, -0.62, 0.62, 7.3, 7.9, "wall")
    # stepped stone corner buttresses/quoins on pavilion corners
    for v in (-2.65, 2.65):
        s.box(5.85, 6.85, v - 0.5, v + 0.5, 0, 1.75, "trim")
        s.box(6.0, 6.78, v - 0.43, v + 0.43, 1.75, 3.4, "trim")
        s.box(6.14, 6.7, v - 0.36, v + 0.36, 3.4, 4.9, "trim")
        s.box(6.26, 6.62, v - 0.29, v + 0.29, 4.9, 6.45, "trim")
    s.box(6.45, 7.7, -1.7, 1.7, 0, 0.85, "trim")               # entrance stoop/platform

def openings(s):
    E = ((4.2, -7.6), (4.2, 7.6)); W = ((-5.9, 7.6), (-5.9, -7.6))
    VE = ((6.45, -2.65), (6.45, 2.65))
    s.seg((6.48, -1.35), (6.48, 1.35), 0.85, 5.15, "accent", 0.02)  # large arched entrance recess
    s.win(VE, 0.5, 2.05, 0.85, 5.0, "arch")                    # arched entrance (round window removed)
    s.steps(((7.7, -1.7), (7.7, 1.7)), 0.5, w=3.0, top=0.85, n=5)
    for v in (-6.2, -4.3, 4.3, 6.2):                           # tall front windows flanking vestibule
        s.win(E, (v + 7.6) / 15.2, 1.25, 1.95, 5.15)          # tall RECTANGULAR sash
        s.win(E, (v + 7.6) / 15.2, 0.95, 0.45, 1.45)           # basement windows
    for v in (-5.5, -2.8, 0.0, 2.8, 5.5):                      # rear (west) windows
        s.win(W, (7.6 - v) / 15.2, 1.2, 1.95, 5.15)
        s.win(W, (7.6 - v) / 15.2, 0.9, 0.45, 1.45)
    for seg in (((4.2, 7.6), (-5.9, 7.6)), ((-5.9, -7.6), (4.2, -7.6))):  # gable ends, 3 windows
        for t in (0.22, 0.5, 0.78):
            s.win(seg, t, 1.15, 1.95, 5.15)
            s.win(seg, t, 0.85, 0.45, 1.45)
    for seg in (((4.2, 2.65), (6.45, 2.65)), ((6.45, -2.65), (4.2, -2.65))):  # pavilion side windows
        s.win(seg, 0.5, 1.0, 2.2, 5.15)

def refinement(s):
    s.band(-5.9, 4.2, -7.6, 7.6, 0, 1.75, mat="trim", off=0.09)      # raised stone basement
    s.band(4.2, 6.45, -2.65, 2.65, 0, 1.75, mat="trim", off=0.09)
    s.band(-5.9, 4.2, -7.6, 7.6, 5.15, 5.5, mat="trim", off=0.13)    # stone stringcourse at lintels
    s.band(4.2, 6.45, -2.65, 2.65, 5.15, 5.5, mat="trim", off=0.13)  # stringcourse engages lintels
    s.band(-5.9, 4.2, -7.6, 7.6, 1.75, 2.0, mat="trim", off=0.12)    # water table
    s.brackets(((4.2, -7.6), (4.2, 7.6)), 5.8, n=12)                # eaves brackets, front
    s.brackets(((-5.9, 7.6), (-5.9, -7.6)), 5.8, n=12)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Brick Carnegie library, raised basement + tall floor, eave 5.8 m, side-gable tile ridge 9.0 m; vestibule gable 7.7 m (photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "stage-5 fix of judge largest discrepancy (taller/deeper entrance pavilion, arched recess, stepped buttresses, rectangular sash, round window + chimney removed); footprintProblem: too-big plain rectangle merges vestibule; orientation inferred; held pending re-judge"}))
