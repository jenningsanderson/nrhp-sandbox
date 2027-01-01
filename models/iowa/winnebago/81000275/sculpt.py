#!/usr/bin/env python3
"""Winnebago County Courthouse, J St / 126 S. Clark St, Forest City (81000275).
Evidence: Iowa Site Inventory (Section 7 equivalent) + Photos 1-2 viewed.
1894-96, Kinney & Orth, Victorian/Richardsonian Romanesque; brick + stone,
raised coarse-stone basement, two tall floors, hipped roof, pyramid roofs on
projecting corner pavilions, large square five-storey clock tower on NE
corner (tower roof lowered), main entrance recessed within arcade of three
round arches; aluminum sash/doors, glass brick added. Secondary check:
faces east, 2002 addition west/south side. Match: top candidate b4a6e6c7
point-in-footprint score 90, 880 m2 polygon merging historic block with the
2002 SW addition lobe. footprintProblem: merged outline, historic/addition
split estimated; addition modelled plain and labelled, historic block
dominant. u east (front), v north. Anchor = footprint ring vertex-mean,
unverified. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b4a6e6c7-fccf-45d5-a33a-4b30747bbf79', 'version': 2, 'outline': [[-93.6390047, 43.2629176], [-93.6388715, 43.2629094], [-93.6388468, 43.2631233], [-93.6391702, 43.2631432], [-93.6392118, 43.2627833], [-93.6390215, 43.2627717], [-93.6390047, 43.2629176]]},
]
import math, sys
from pathlib import Path

REF = "81000275"; NAME = "Winnebago County Courthouse"
GERS = "b4a6e6c7-fccf-45d5-a33a-4b30747bbf79"
ANG = 0; EAVE = 11.0; TOTAL = 20.4
WALL = [0.62, 0.42, 0.30, 1]; ROOF = [0.34, 0.32, 0.31, 1]
ACCENT = [0.20, 0.24, 0.28, 1]; TEXTURE = "brick"
ANCHOR = (-93.63902108, 43.26294142)
WKB = "01030000000100000007000000611ff873e56857c07bc5ae48a7a145402cb64945e36857c0ce67e503a7a14540df49b0dde26857c065283806aea14540fa64202ae86857c0181527adaea14540e80d9cd8e86857c0adb717e2a2a1454037fc6ebae56857c03ce8c880a2a14540611ff873e56857c07bc5ae48a7a14540"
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
    # historic block: front east x=11, y=-3..20.5, depth west to x=-12
    s.walls(-12.0, 11.0, -3.0, 20.5, 0, EAVE)
    s.roof_hip(-12.0, 11.0, -3.0, 20.5, EAVE, 14.4, 6.5, over=0.55)
    # NE clock tower, five storeys, integrated into NE corner (stage 5:
    # narrower/steeper lowered pyramid so it reads as a tower, not a cap)
    s.walls(6.8, 13.6, 14.2, 21.4, 0, 17.4)
    s.pyramid(10.2, 17.8, 3.55, 3.75, 17.4, TOTAL)
    # projecting corner pavilions with pyramid roofs (SE, NW, SW of historic block)
    for u0, u1, v0, v1 in ((8.6, 12.4, -3.8, 1.6), (-13.2, -9.4, 16.4, 21.6), (-13.2, -9.4, -3.8, 1.6)):
        s.walls(u0, u1, v0, v1, 0, 11.6)
        s.pyramid((u0 + u1) / 2, (v0 + v1) / 2, (u1 - u0) / 2 + 0.35, (v1 - v0) / 2 + 0.35, 11.6, 13.6)
    # CENTRAL GABLED PAVILION, east centre (stage 5: was absent): full-height
    # projection carrying the three-arch arcade below and a large arched
    # window in its gable above
    s.walls(11.0, 12.85, 5.1, 12.4, 0, 12.1)
    s.roof_gable(10.6, 12.85, 5.1, 12.4, 12.1, 14.9, axis="u", over=0.4)
    s.box(12.85, 14.35, 6.1, 11.4, 0, 0.9, "trim")             # entrance platform
    # 2002 SW addition: demoted/shrunk and lowered so historic block dominates
    s.walls(-14.6, -1.2, -17.6, -3.4, 0, 7.1)
    s.box(-14.75, -1.05, -17.75, -3.25, 7.1, 7.42, "roof")
    s.chimney(-8.5, 15.5, 12.6, 14.9, w=0.95)

def openings(s):
    E = ((11.0, -3.0), (11.0, 20.5)); N = ((11.0, 20.5), (-12.0, 20.5))
    S = ((-12.0, -3.0), (11.0, -3.0)); W = ((-12.0, 20.5), (-12.0, -3.0))
    AE = ((12.85, 5.1), (12.85, 12.4))
    s.seg((12.88, 5.7), (12.88, 11.8), 0.9, 6.1, "accent", 0.02)  # recessed arcade field
    for v in (6.75, 8.75, 10.75):                              # three LARGE round entrance arches
        s.win(AE, (v - 5.1) / 7.3, 1.7, 0.9, 5.9, "arch")
    s.win(AE, 0.5, 2.3, 7.6, 11.7, "arch")                     # pavilion large arched window
    s.win(AE, 0.5, 1.15, 12.35, 13.9, "arch")                  # gable arched window
    s.steps(((14.35, 6.1), (14.35, 11.4)), 0.5, w=4.4, top=0.9, n=5)
    for v in (-1.1, 2.6, 13.2):                                # east front tall arched windows
        t = (v + 3.0) / 23.5
        s.win(E, t, 1.25, 0.6, 2.2)
        s.win(E, t, 1.35, 3.1, 6.3, "arch"); s.win(E, t, 1.35, 7.2, 10.3, "arch")
    for u in (-7.5, -3.5, 0.5, 4.5):                           # north + south elevations
        s.win(N, (11.0 - u) / 23.0, 1.3, 3.1, 6.3, "arch")
        s.win(N, (11.0 - u) / 23.0, 1.3, 7.2, 10.3, "arch")
        s.win(S, (u + 12.0) / 23.0, 1.3, 3.1, 6.3, "arch")
        s.win(S, (u + 12.0) / 23.0, 1.3, 7.2, 10.3, "arch")
        s.win(N, (11.0 - u) / 23.0, 1.1, 0.6, 2.2)
    for v in (3.0, 8.0, 13.0):                                 # west elevation
        t = (20.5 - v) / 23.5
        s.win(W, t, 1.25, 3.1, 6.3, "arch"); s.win(W, t, 1.25, 7.2, 10.3, "arch")
    # tower: paired arched windows, belfry arches, clock discs east+north
    TE = ((13.6, 14.2), (13.6, 21.4)); TN = ((13.6, 21.4), (6.8, 21.4))
    for h0, h1 in ((3.1, 6.3), (7.2, 10.3), (11.4, 13.8)):
        s.win(TE, 0.5, 1.5, h0, h1, "arch"); s.win(TN, 0.5, 1.5, h0, h1, "arch")
    for t in (0.32, 0.68):                                     # paired belfry arches per face
        s.win(TE, t, 1.15, 15.55, 17.15, "arch"); s.win(TN, t, 1.15, 15.55, 17.15, "arch")
    s.win(TE, 0.5, 2.15, 13.95, 15.45, "disc")                 # large clock faces below belfry
    s.win(TN, 0.5, 2.15, 13.95, 15.45, "disc")
    # addition windows, regular and plain
    for u in (-12.6, -9.6, -6.6, -3.6):
        s.win(((-14.6, -17.6), (-1.2, -17.6)), (u + 14.6) / 13.4, 1.3, 1.2, 3.1)
        s.win(((-14.6, -17.6), (-1.2, -17.6)), (u + 14.6) / 13.4, 1.3, 4.3, 6.4)
    for v in (-15.0, -11.0, -7.0):
        s.win(((-14.6, -3.4), (-14.6, -17.6)), (-3.4 - v) / 14.2, 1.3, 4.3, 6.4)

def refinement(s):
    s.band(-12.0, 11.0, -3.0, 20.5, 0, 2.5, mat="trim", off=0.11)     # coarse stone basement
    s.band(6.8, 13.6, 14.2, 21.4, 0, 2.5, mat="trim", off=0.11)
    for h in (6.55, 10.55):                                          # stone banding
        s.band(-12.0, 11.0, -3.0, 20.5, h, h + 0.42, mat="trim", off=0.13)
        s.band(6.8, 13.6, 14.2, 21.4, h, h + 0.42, mat="trim", off=0.13)
    s.band(6.8, 13.6, 14.2, 21.4, 14.15, 14.55, mat="trim", off=0.15)  # tower band
    s.band(6.8, 13.6, 14.2, 21.4, 17.05, 17.45, mat="trim", off=0.17)  # tower cornice
    s.band(-14.6, -1.2, -17.6, -3.4, 6.7, 7.12, mat="trim", off=0.1)  # addition cornice
    s.band(11.0, 12.85, 5.1, 12.4, 6.35, 6.75, mat="trim", off=0.14)   # pavilion stone band
    s.band(11.0, 12.85, 5.1, 12.4, 11.65, 12.12, mat="trim", off=0.15) # pavilion cornice

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Romanesque brick courthouse eave 11.0 m, hip ridge 14.4 m, central gabled pavilion 14.9 m, NE clock tower 17.4 m + lowered pyramid roof 20.4 m; demoted 2002 SW addition 7.42 m (photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "stage-5 fix of judge largest discrepancy (central gabled pavilion + arched window added, tower belfry/clock enlarged, three-arch arcade enlarged, 2002 addition demoted); footprintProblem: too-big outline merges historic + addition, split estimated; held pending re-judge"}))
