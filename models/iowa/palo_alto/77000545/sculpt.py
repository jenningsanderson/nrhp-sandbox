#!/usr/bin/env python3
"""Ormsby-Kelly House, 2403 W. 7th St, Emmetsburg (77000545).
Evidence: nomination Section 7 + Photos 1-4 viewed. 1876 two-storey vernacular
Italianate, red brick stretcher bond, shallow hip roof, wide eaves above wide
wood cornice; double-hung sash + front entrances with heavy stone drip
moulding and keystones; exterior brick chimney west, two interior brick
chimneys; square wood piers, one-storey almost flat-roofed front porch;
rectangular main block, smaller screened porch at west rear; original
one-storey kitchen/servants' quarters east side, modern windows; 1890
two-storey rear wing at right angles (library/bedroom, conforming brick/
windows/cornice) and solarium right of front porch, long rectangular windows
topped with square stained-glass panels. Photos: front (north) elevation with
porch centre, solarium to its right (west), kitchen wing east; NW view.
Match: top candidate 98587d09, 8.4 m from NRHP point, 110.4 m2 rectangle
11.1x10.3 m = main block only. footprintProblem: outline omits porch,
solarium, east kitchen wing, rear wing and screened porch, all modelled
protruding beyond the outline from nomination/photos; identity assumptive
nearest, unverified (next candidates are neighbouring houses; no name/address
convergence available; Mapillary no coverage). u east, v north, front north.
Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '98587d09-acaa-4d8d-bc90-e3658930e16a', 'version': 4, 'outline': [[-94.6843211, 43.1126675], [-94.684187, 43.1126697], [-94.6841899, 43.1127608], [-94.6843239, 43.1127586], [-94.6843211, 43.1126675]]},
]
import math, sys
from pathlib import Path

REF = "77000545"; NAME = "Ormsby-Kelly House"
GERS = "98587d09-acaa-4d8d-bc90-e3658930e16a"
ANG = 0; EAVE = 7.4; TOTAL = 9.6
WALL = [0.55, 0.28, 0.20, 1]; ROOF = [0.32, 0.30, 0.29, 1]
ACCENT = [0.35, 0.45, 0.48, 1]; TEXTURE = "brick"
ANCHOR = (-94.68425548, 43.11271415)
WKB = "010300000001000000050000009e1dbaeacbab57c03ae97de36b8e45404b5645b8c9ab57c00460f2f56b8e45403a306fc4c9ab57c0a92226f26e8e4540c19778f6cbab57c0dfabb1df6e8e45409e1dbaeacbab57c03ae97de36b8e4540"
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
    s.walls(-5.5, 5.5, -5.0, 5.1, 0, EAVE)                     # main block = outline
    s.roof_hip(-5.5, 5.5, -5.0, 5.1, EAVE, 9.6, 3.4, over=0.65)  # shallow hip, wide eaves
    s.walls(-4.2, 1.2, -10.2, -5.0, 0, 6.9)                    # 1890 two-storey rear wing
    s.roof_hip(-4.2, 1.2, -10.2, -5.0, 6.9, 8.8, 1.7, over=0.55)
    s.walls(5.5, 9.4, -0.5, 4.6, 0, 3.9)                       # east 1-storey kitchen wing
    s.roof_hip(5.5, 9.4, -0.5, 4.6, 3.9, 5.1, 1.5, over=0.45)
    # front porch (north, centre-east): deep, almost-flat roof on stout
    # SQUARE piers, sized to read in render (stage 5)
    s.box(-1.3, 4.4, 5.1, 7.95, 0, 0.55, "trim")
    s.box(-1.65, 4.75, 4.95, 8.3, 3.5, 3.9, "roof")          # almost-flat porch roof slab
    s.box(-1.65, 4.75, 8.05, 8.3, 3.15, 3.5, "trim")         # porch frieze beam
    for u in (-1.05, 0.75, 2.55, 4.15):
        s.box(u - 0.27, u + 0.27, 7.45, 7.99, 0.55, 3.5, "trim")  # square piers
        s.box(u - 0.36, u + 0.36, 7.38, 8.06, 3.05, 3.5, "trim")  # pier capitals
    # solarium west of porch: long glazed box, flat slab roof (not hipped block)
    s.walls(-5.7, -1.35, 5.1, 7.55, 0, 3.75)
    s.box(-5.95, -1.1, 4.9, 7.85, 3.75, 4.02, "roof")
    # screened porch, west rear
    s.box(-7.7, -5.5, -5.0, -1.0, 0, 0.4, "trim")
    s.box(-7.85, -5.4, -5.15, -0.85, 3.2, 3.45, "roof")
    for v in (-4.8, -3.0, -1.2):
        s.column(-7.5, v, 0.4, 3.2, r=0.09)
    s.chimney(-5.75, 1.5, 0, 9.3, w=0.85)                      # exterior west chimney
    s.chimney(2.8, -1.5, 6.8, 10.15, w=0.95)                  # interior chimneys: full stacks
    s.chimney(-2.5, -7.5, 6.2, 9.45, w=0.95)                  # rooted in roof, not stubs

def openings(s):
    N = ((5.5, 5.1), (-5.5, 5.1)); E = ((5.5, -5.0), (5.5, 5.1))
    W = ((-5.5, 5.1), (-5.5, -5.0)); S = ((-5.5, -5.0), (5.5, -5.0))
    for u in (-3.6, 0.2, 3.4):                                 # front upper, drip moulds/keystones
        s.win(N, (5.5 - u) / 11.0, 1.0, 4.4, 6.8, "arch")
    s.win(N, (5.5 - 1.6) / 11.0, 1.2, 0.5, 3.2, "door")        # front entrance under porch
    s.win(N, (5.5 - 3.6) / 11.0, 1.0, 0.9, 3.3, "arch")
    s.steps(((-1.3, 7.95), (4.4, 7.95)), 0.52, w=2.6, top=0.55, n=3)
    for v in (-3.2, 0.8, 3.6):                                 # east main windows
        s.win(E, (v + 5.0) / 10.1, 1.0, 4.4, 6.8, "arch")
    for v in (-3.4, 3.8):                                      # west main windows
        s.win(W, (5.1 - v) / 10.1, 1.0, 0.9, 3.3, "arch")
        s.win(W, (5.1 - v) / 10.1, 1.0, 4.4, 6.8, "arch")
    for u in (3.2, 4.8):
        s.win(S, (u + 5.5) / 11.0, 1.0, 4.4, 6.8, "arch")
    # solarium: long rectangular windows + square stained-glass panels above
    SN = ((-1.35, 7.55), (-5.7, 7.55)); SW = ((-5.7, 7.55), (-5.7, 5.1))
    s.seg((-5.65, 7.58), (-1.4, 7.58), 0.4, 3.68, "accent", 0.03)  # continuous solarium glazing
    for t in (0.18, 0.5, 0.82):                                     # long rectangular windows
        s.win(SN, t, 1.2, 0.45, 2.9)
        s.win(SN, t, 1.1, 2.98, 3.68, mat="accent")                 # square stained-glass panels above
    s.seg((-5.73, 7.5), (-5.73, 5.15), 0.4, 3.68, "accent", 0.03)
    s.win(SW, 0.5, 1.5, 0.45, 2.9); s.win(SW, 0.5, 1.3, 2.98, 3.68, mat="accent")
    # kitchen wing modern windows, east + north
    for v in (0.8, 2.8):
        s.win(((9.4, -0.5), (9.4, 4.6)), (v + 0.5) / 5.1, 1.15, 1.0, 2.9)
    s.win(((9.4, 4.6), (5.5, 4.6)), 0.5, 1.15, 1.0, 2.9)
    s.win(((9.4, -0.5), (5.5, -0.5)), 0.5, 1.0, 0.2, 2.6, "door")
    # rear wing windows south + west
    for u in (-3.2, -1.5, 0.2):
        s.win(((-4.2, -10.2), (1.2, -10.2)), (u + 4.2) / 5.4, 0.95, 0.9, 3.2, "arch")
        s.win(((-4.2, -10.2), (1.2, -10.2)), (u + 4.2) / 5.4, 0.95, 4.2, 6.4, "arch")
    for v in (-8.8, -6.4):
        s.win(((-4.2, -5.0), (-4.2, -10.2)), (-5.0 - v) / 5.2, 0.95, 4.2, 6.4, "arch")
    s.seg((-7.5, -5.0), (-7.5, -1.0), 0.55, 3.05, "accent", 0.02)  # screened porch screens

def refinement(s):
    s.band(-5.5, 5.5, -5.0, 5.1, 0, 0.5, mat="trim", off=0.08)       # plinth
    s.band(-5.5, 5.5, -5.0, 5.1, 6.75, 7.4, mat="trim", off=0.16)    # wide wood cornice
    s.band(-4.2, 1.2, -10.2, -5.0, 6.3, 6.9, mat="trim", off=0.14)   # conforming wing cornice
    s.brackets(((5.5, 5.1), (-5.5, 5.1)), 6.75, n=12)
    s.rail(((-1.05, 7.72), (4.15, 7.72)), 0.55, 1.35, n=16)         # porch rail between piers

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey red-brick Italianate eave 7.4 m, shallow hip ridge 9.6 m; porch/solarium ~3.8 m, kitchen wing 5.1 m, rear wing 8.8 m (photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "stage-5 fix of judge largest discrepancy (square-pier porch enlarged, solarium long glazing + stained-glass band, chimney stacks rooted); footprintProblem: too-small outline is main block only, wings beyond outline; orientation/identity unverified; held pending re-judge"}))
