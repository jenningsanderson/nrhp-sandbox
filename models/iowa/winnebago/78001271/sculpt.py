#!/usr/bin/env python3
"""Thompson, Charles J., House, 336 N. Clark St, Forest City (78001271).
Evidence: nomination Section 7 + Photos 1-8 viewed. 1900 Georgian Revival,
Beauley & Peabody; rectangular, symmetrical front, tiled hipped roof with
deck; east side first-storey rectangular bay surmounted by much smaller
polygonal bay, kitchen-pantry fills angle; pedimented roof dormers two each
side with corner pilasters; frame, narrow clapboards, fluted corner
pilasters; front windows three-stage composition with broad spandrel panel,
entablatures, short pilasters; pedimented portico on pairs of fluted
Corinthian columns, aedicular entrance frame, sidelights, six-light transom,
small oval windows between paired pilasters flanking entrance, fanlight in
portico tympanum; roof-deck balustrade and entrance balcony lost; long
one-storey 1950 addition west side. Match: top candidate 749b0bda point-in-
footprint score 90, 363.7 m2 skewed rectangle 21.0x19.7 m merging main
block + portico + west addition. footprintProblem: merged/skewed outline,
main/addition split estimated from photos; front east to Clark St.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '749b0bda-942a-47a9-b120-42ddfe8b5da5', 'version': 2, 'outline': [[-93.6386985, 43.2663391], [-93.6387152, 43.2661734], [-93.6384729, 43.2661605], [-93.6384563, 43.2663262], [-93.6386985, 43.2663391]]},
]
import math, sys
from pathlib import Path

REF = "78001271"; NAME = "Thompson, Charles J., House"
GERS = "749b0bda-942a-47a9-b120-42ddfe8b5da5"
ANG = 0; EAVE = 8.2; TOTAL = 11.4
WALL = [0.88, 0.85, 0.78, 1]; ROOF = [0.45, 0.26, 0.19, 1]
ACCENT = [0.20, 0.24, 0.28, 1]; TEXTURE = "clapboard"
ANCHOR = (-93.63858572, 43.26624980)
WKB = "010300000001000000050000004660ac6fe06857c0b3124e6617a2454051ddb7b5e06857c0560850f811a24540773870bddc6857c0567e198c11a24540361bd077dc6857c0b38817fa16a245404660ac6fe06857c0b3124e6617a24540"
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
    s.walls(-4.0, 7.8, -8.0, 8.0, 0, EAVE)                     # main block, front east x=7.8
    s.roof_hip(-4.0, 7.8, -8.0, 8.0, EAVE, 11.1, 4.2, over=0.55)  # tiled hip with deck
    s.box(-0.6, 4.4, -3.4, 3.4, 10.85, 11.1, "roof")           # roof deck
    # GIANT pedimented portico east (stage 5: widened/raised to full order,
    # paired columns at each corner, pediment near main eave height)
    s.box(7.8, 10.75, -4.75, 4.75, 0, 0.7, "trim")             # portico podium
    s.box(7.7, 10.9, -4.95, 4.95, 7.85, 8.5, "trim")           # entablature
    s.roof_gable(7.7, 10.9, -4.95, 4.95, 8.5, 10.75, axis="u", over=0.25)
    for v in (-4.35, -3.45, 3.45, 4.35):                       # PAIRS of fluted Corinthian columns
        s.column(10.45, v, 0.7, 7.85, r=0.34)
        s.box(10.45 - 0.45, 10.45 + 0.45, v - 0.45, v + 0.45, 7.35, 7.85, "trim")  # capitals
        s.box(10.45 - 0.42, 10.45 + 0.42, v - 0.42, v + 0.42, 0.7, 1.15, "trim")   # bases
    # east-side (SE) rectangular bay + smaller polygonal bay above
    s.walls(3.8, 7.8, -9.55, -8.0, 0, 3.7)
    s.box(3.65, 7.95, -9.7, -7.9, 3.7, 3.95, "roof")
    poly = [(4.7, -8.0), (6.9, -8.0), (7.35, -8.75), (6.7, -9.45), (4.9, -9.45), (4.25, -8.75)]
    s.prism(poly, 3.95, 7.3, mat="wall")
    s.pyramid(5.8, -8.72, 1.75, 0.95, 7.3, 8.15)
    s.walls(-4.0, 3.8, -9.3, -8.0, 0, 3.7)                     # kitchen-pantry filling angle
    s.box(-4.1, 3.9, -9.45, -7.9, 3.7, 3.92, "roof")
    # long one-storey 1950 west addition, to outline west edge
    s.walls(-10.3, -4.0, -5.5, 5.5, 0, 3.8)
    s.roof_hip(-10.3, -4.0, -5.5, 5.5, 3.8, 5.0, 1.9, over=0.4)
    for u in (3.6, -0.6):                                      # TWO pedimented dormers per side, enlarged
        s.dormer(u, -7.5, "S", 8.1, w=1.55, h=1.95, depth=1.7)
        s.dormer(u, 7.5, "N", 8.1, w=1.55, h=1.95, depth=1.7)
        for du in (-0.85, 0.85):                               # dormer corner pilasters
            s.box(u + du - 0.13, u + du + 0.13, -7.72, -7.42, 8.1, 10.05, "trim")
            s.box(u + du - 0.13, u + du + 0.13, 7.42, 7.72, 8.1, 10.05, "trim")
    s.chimney(-2.2, 5.6, 9.4, 11.4, w=0.85)
    s.chimney(-2.2, -5.6, 9.4, 11.4, w=0.85)

def openings(s):
    E = ((7.8, -8.0), (7.8, 8.0)); N = ((7.8, 8.0), (-4.0, 8.0))
    S = ((-4.0, -8.0), (7.8, -8.0)); W = ((-4.0, 8.0), (-4.0, -8.0))
    # symmetrical front: three-stage windows with spandrel panels flanking portico
    for v in (-6.1, -4.7, 4.7, 6.1):
        t = (v + 8.0) / 16.0
        s.win(E, t, 1.05, 1.05, 3.55)
        s.seg((7.8, v - 0.62), (7.8, v + 0.62), 3.65, 4.55, "trim", 0.09)   # spandrel panel
        s.win(E, t, 1.05, 4.7, 7.2)
        s.seg((7.8, v - 0.68), (7.8, v + 0.68), 7.25, 7.55, "trim", 0.11)   # entablature
    s.win(E, 0.5, 1.5, 0.7, 3.7, "door")                       # aedicular entrance
    for v in (-1.25, 1.25):                                    # sidelights
        s.win(E, (v + 8.0) / 16.0, 0.45, 0.9, 3.4)
    s.win(E, 0.5, 1.5, 3.85, 4.35)                             # six-light transom
    for v in (-2.15, 2.15):                                    # small oval windows flanking entrance
        s.win(E, (v + 8.0) / 16.0, 0.62, 2.15, 2.85, "disc")
    s.win(E, 0.5, 1.05, 5.1, 7.2)
    s.steps(((10.75, -4.75), (10.75, 4.75)), 0.5, w=4.2, top=0.7, n=4)
    # fanlight in portico tympanum (east gable face), enlarged
    s.win(((10.88, -4.95), (10.88, 4.95)), 0.5, 1.7, 8.65, 10.05, "disc")
    for u in (-2.5, 0.5, 3.5, 6.2):                            # north side windows
        t = (7.8 - u) / 11.8
        s.win(N, t, 1.0, 1.05, 3.55); s.win(N, t, 1.0, 4.7, 7.2)
    for u in (-2.5, 0.5):                                      # south side (bay/kitchen below)
        t = (u + 4.0) / 11.8
        s.win(S, t, 1.0, 4.7, 7.2)
    for u in (5.0, 6.6):                                       # SE bay windows
        s.win(((3.8, -9.55), (7.8, -9.55)), (u - 3.8) / 4.0, 0.95, 1.0, 3.2)
    s.win(((4.9, -9.45), (6.7, -9.45)), 0.5, 0.9, 4.7, 6.9)    # polygonal bay window
    for v in (-3.5, 0.0, 3.5):                                 # west addition windows/door
        s.win(((-10.3, 5.5), (-10.3, -5.5)), (5.5 - v) / 11.0, 1.05, 1.0, 3.0)
    s.win(((-10.3, -5.5), (-4.0, -5.5)), 0.5, 1.05, 0.15, 2.6, "door")
    for v in (-6.0, 6.0):                                      # rear main windows above addition
        s.win(W, (8.0 - v) / 16.0, 1.0, 4.7, 7.2)

def refinement(s):
    s.band(-4.0, 7.8, -8.0, 8.0, 0, 0.7, mat="trim", off=0.09)       # plinth
    s.band(-4.0, 7.8, -8.0, 8.0, 7.65, 8.2, mat="trim", off=0.15)    # main cornice
    for u, v in ((7.8, -8.0), (7.8, 8.0), (-4.0, -8.0), (-4.0, 8.0)):  # fluted corner pilasters
        s.box(u - 0.32, u + 0.32, v - 0.32, v + 0.32, 0.7, 7.65, "trim")
        s.box(u - 0.42, u + 0.42, v - 0.42, v + 0.42, 7.3, 7.68, "trim")
    for v in (-1.85, 1.85):                                          # paired entrance pilasters
        s.box(7.72, 8.08, v - 0.24, v + 0.24, 0.7, 4.6, "trim")
    s.band(-10.3, -4.0, -5.5, 5.5, 3.5, 3.82, mat="trim", off=0.1)   # addition cornice

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Georgian Revival clapboard main eave 8.2 m, tiled hip deck 11.1 m, chimneys 11.4 m; portico pediment 10.05 m, west addition 5.0 m (photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "stage-5 fix of judge largest discrepancy (giant-order widened/raised portico, paired columns, enlarged fanlight, two pedimented dormers per side); footprintProblem: too-big skewed rectangle merges main+portico+addition; held pending re-judge"}))
