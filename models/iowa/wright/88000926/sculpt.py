#!/usr/bin/env python3
"""Burlington, Cedar Rapids and Northern Railroad Passenger Station, Clarion (88000926). Evidence: NPS nomination Text + Photos read/viewed
(cache-first, paced). Section 7: 1898 Romanesque brick depot 26x88.5 ft, 18 ft at ridgeline, limestone water table (4 courses ashlar), limestone lintels/springstones at round arches, three large brick/stone chimneys (two 8 ft above roof, east chimney decorative with window through split flue), flat-fronted ticket-office bay 15'4" wide with rounded corners, dormer cap and clerestory, symmetrical window-door-window bays flanking bay, combination hip-and-gable roof with separate ridges over main building and west baggage room, north porch-like link with gable dormer, main block 55x26 ft east, baggage 19'7"x22'6" west. Photo: long low red-brick depot, central bay, big chimneys, hip/gable roof.
Match: Top candidate b28838a8 point-in-footprint score 90, 320 m2; length/width exceed documented plan, documented dimensions modelled inside outline, anchor unverified.
footprintProblem: too-big. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b28838a8-235b-4676-b5b9-09948a3891ca', 'version': 4, 'outline': [[-93.733713, 42.729905], [-93.733711, 42.729809], [-93.733346, 42.729813], [-93.733349, 42.72991], [-93.733713, 42.729905]]},
]
import math, sys
from pathlib import Path

REF = "88000926"; NAME = 'Burlington, Cedar Rapids and Northern Railroad Passenger Station'
GERS = "b28838a8-235b-4676-b5b9-09948a3891ca"
ANG = 0; EAVE = 3.9; TOTAL = 5.5
WALL = [0.56, 0.34, 0.25, 1]; ROOF = [0.4, 0.34, 0.28, 1]
ACCENT = [0.2, 0.25, 0.3, 1]; TEXTURE = "brick"
ANCHOR = (-93.73356646, 42.72986864)
WKB = "010300000001000000050000002fa93528f56e57c03f16478a6d5d4540ca6dfb1ef56e57c035eac6606a5d454020c95125ef6e57c0f3565d876a5d45405064f72eef6e57c0fd82ddb06d5d45402fa93528f56e57c03f16478a6d5d4540"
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
    s.B.c = s.T(3.0, -1.0)
    return s

def massing(s):
    s.walls(-1.0,16.5,-4.95,2.95,0,EAVE)                         # main passenger block, east (55x26 ft)
    s.walls(-10.5,-4.5,-4.6,2.6,0,3.7)                           # baggage room, west
    s.walls(-4.5,-1.0,-3.6,2.95,0,3.55)                          # connecting link / north porch
    s.roof_hip(-1.0,16.5,-4.95,2.95,EAVE,5.5,4.2,over=0.32)      # hip roof, main ridge 18 ft, reduced overhang
    s.roof_gable(-10.5,-4.5,-4.6,2.6,3.7,5.25,axis="u",over=0.5) # separate baggage ridge
    s.box(-4.7,-0.8,-3.8,3.15,3.55,3.8,"roof")                   # link porch roof
    s.walls(5.0,9.7,-6.95,-4.95,0,3.55)                          # flat-fronted ticket bay, S, protruding clear of eave
    s.cyl(5.0,-6.35,0.62,0,3.55,mat="wall",seg=10); s.cyl(9.7,-6.35,0.62,0,3.55,mat="wall",seg=10)  # rounded bay corners
    s.roof_hip(5.0,9.7,-6.95,-4.6,3.9,5.15,1.4,over=0.28)        # raised bay dormer cap over clerestory
    s.chimney(15.6,-1.0,4.4,7.6,w=1.15); s.chimney(2.2,-1.0,4.4,7.6,w=1.15); s.chimney(-7.5,-1.0,4.2,6.6,w=1.0)
def openings(s):
    S=((-1.0,-4.95),(16.5,-4.95)); N=((16.5,2.95),(-1.0,2.95))
    for u in (0.3,10.35):                                         # symmetrical window-door-window flanking bay (bay centre 7.35)
        s.win(S,(u+1.0)/17.5,1.05,1.05,3.15,"arch"); s.win(S,((u+2.05)+1.0)/17.5,1.05,0.2,2.85,"door"); s.win(S,((u+4.05)+1.0)/17.5,1.05,1.05,3.15,"arch")
    for u in (1.0,5.0,10.5,14.0): s.win(N,(16.5-u)/17.5,1.15,1.05,3.15,"arch")
    s.win(((5.0,-6.95),(9.7,-6.95)),0.5,1.8,0.95,3.25,"arch")     # bay window
    s.win(((5.0,-6.95),(9.7,-6.95)),0.5,2.7,3.62,4.28)           # wide clerestory band under dormer cap
    s.win(((9.7,-6.95),(9.7,-4.95)),0.5,0.9,1.05,3.0,"arch"); s.win(((5.0,-4.95),(5.0,-6.95)),0.5,0.9,1.05,3.0,"arch")
    s.win(((-10.5,-4.6),(-4.5,-4.6)),0.5,1.7,0.2,2.9,"door")     # baggage door S
    s.win(((-10.5,-4.6),(-4.5,-4.6)),0.18,1.0,1.05,3.0,"arch"); s.win(((-10.5,-4.6),(-4.5,-4.6)),0.82,1.0,1.05,3.0,"arch")
    s.win(((-4.5,2.95),(-1.0,2.95)),0.5,1.1,0.2,2.8,"door")      # north link entrance
    s.dormer(-2.75,2.95,"N",3.55,w=1.25,h=1.25,depth=1.4)        # north gable dormer
    s.win(((16.5,-4.95),(16.5,2.95)),0.5,0.85,1.35,2.95,"arch")   # east window through split chimney flue
    s.win(((16.5,-4.95),(16.5,2.95)),0.22,0.95,1.05,3.15,"arch"); s.win(((16.5,-4.95),(16.5,2.95)),0.78,0.95,1.05,3.15,"arch")
def refinement(s):
    s.band(-1.0,16.5,-4.95,2.95,0,0.72,mat="trim",off=0.12)      # limestone water table
    s.band(-10.5,-4.5,-4.6,2.6,0,0.72,mat="trim",off=0.12)
    s.band(-1.0,16.5,-4.95,2.95,3.55,3.92,mat="trim",off=0.13)   # eaves band
    s.band(5.0,9.7,-6.95,-4.95,0,0.72,mat="trim",off=0.1)
    s.band(5.0,9.7,-6.95,-4.95,3.38,3.62,mat="trim",off=0.12)    # clerestory sill band

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.9 m, total 5.5 m; stage-5 fix: protruding ticket bay with wide clerestory/raised dormer cap, symmetrical window-door-window rhythm, reduced roof overhang, split-flue east window; held: Outline 30.0x11.2 m (320 m2) vs documented 88.5x26 ft (27.0x7.9 m) plus bay/porch; documented size modelled centred, outline likely includes platform. Held pending independent judge.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
