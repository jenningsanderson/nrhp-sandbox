#!/usr/bin/env python3
"""Worth County Courthouse (81000705). 1893 H.R.P. Hamilton, simplified Victorian Romanesque, solid brick on limestone base, small clockless tower primary embellishment; tall tower roof and gables removed, 2/2 sash replaced 1/1, some side/rear windows bricked in. Photo (nomination era, tower roof already gone/flat with flag): raised stone basement, 2 floors, central projecting gabled bay with large round-arched entrance, tower right of centre with paired windows and flat cap, flanking wings with rectangular sash + awnings, hip/gable roofs, large chimney left. Silhouette: flat-capped tower, NOT spire/statue.
Match: Top/named candidate kept: 'Worth County Courthouse', point-in, score 115; but outline far exceeds 1893 core in photo (annexes merged) = too-big. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '91815702-14f3-4271-8682-220e164d7c8e', 'version': 2, 'outline': [[-93.2179182, 43.4445511], [-93.2178699, 43.4445509], [-93.2178712, 43.4443932], [-93.2177025, 43.4443925], [-93.2177021, 43.4444407], [-93.2176009, 43.4444402], [-93.2175992, 43.4446484], [-93.2177643, 43.4446491], [-93.2177645, 43.4446231], [-93.2178829, 43.4446237], [-93.2178828, 43.4446362], [-93.217919, 43.4446364], [-93.2179182, 43.4447315], [-93.218136, 43.4447325], [-93.2181363, 43.4446862], [-93.2182302, 43.4446866], [-93.218231, 43.4445927], [-93.2181251, 43.4445922], [-93.2181255, 43.4445381], [-93.2179183, 43.4445372], [-93.2179182, 43.4445511]]},
]
import math, sys
from pathlib import Path
REF = "81000705"; NAME = 'Worth County Courthouse'
GERS = "91815702-14f3-4271-8682-220e164d7c8e"
ANG = 0; EAVE = 9.2; TOTAL = 15.0
WALL = [0.5, 0.29, 0.21, 1]; ROOF = [0.3, 0.28, 0.26, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-93.21791491, 43.44458412)
WKB = "01030000000100000015000000018d2d5ff24d57c04ef3e90ce7b8454019d29794f14d57c025743c0be7b8454061af0b9af14d57c04b485ae0e1b845407a7077d6ee4d57c0390b7bdae1b8454050f1c9d4ee4d57c074c1cf6ee3b845402145532ced4d57c08c039e6ae3b84540b0e83125ed4d57c0ff1b203deab8454020afacd9ef4d57c01159ff42eab84540b56e83daef4d57c0e8c5e468e9b84540e4761ecbf14d57c06543ed6de9b845401917b3caf14d57c011cfc8d6e9b84540548b8862f24d57c03b4e76d8e9b84540018d2d5ff24d57c0220038f6ecb845402385b2f0f54d57c0f27b9bfeecb8454082a4f4f1f54d57c0c3fd367aebb84540f8ffcc7bf74d57c016fc917debb845404cfe277ff74d57c02a45e169e8b84540f3bbfac2f54d57c04287af65e8b845401d3ba8c4f54d57c0baa9dc9fe6b84540cbec985ff24d57c07eed4f98e6b84540018d2d5ff24d57c04ef3e90ce7b84540"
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
    s.walls(-17.9,12.2,-5.2,7.2,0,EAVE)                     # historic core within merged outline
    s.roof_hip(-17.9,12.2,-5.2,7.2,EAVE,11.6,5.0,over=0.4)
    s.walls(-2.6,2.6,-7.0,-5.2,0,10.4)                      # central projecting entrance bay (south front)
    s.roof_gable(-2.6,2.6,-7.0,-5.2,10.4,12.6,axis="v",over=0.3)
    s.walls(2.6,7.6,-6.2,-1.0,0,13.2)                       # clockless tower, flat cap (roof removed)
    s.band(2.6,7.6,-6.2,-1.0,12.65,13.2,mat="trim",off=0.20)  # stage-5 tower cornice (cap no longer a tray)
    s.box(2.45,7.75,-6.35,-0.85,13.2,13.55,"roof")          # flat cap slab (roof-grey, not a tray)
    s.box(2.45,7.75,-6.35,-6.05,13.55,13.95,"wall"); s.box(2.45,7.75,-1.15,-0.85,13.55,13.95,"wall")  # parapet rim
    s.box(2.45,2.75,-6.35,-0.85,13.55,13.95,"wall"); s.box(7.45,7.75,-6.35,-0.85,13.55,13.95,"wall")
    s.walls(12.2,25.5,-15.9,7.1,0,5.6)                      # stage-5 DEMOTED east/south annex (was 7.6, dwarfed core)
    s.box(12.2,25.5,-15.9,7.1,5.6,5.85,"roof")
    s.walls(-25.5,-17.9,0.9,11.3,0,5.6)                     # west annex, demoted likewise
    s.box(-25.5,-17.9,0.9,11.3,5.6,5.85,"roof")
    s.walls(3.5,17.2,-21.2,-15.9,0,4.8)                     # far south annex strip, lowest
    s.box(3.5,17.2,-21.2,-15.9,4.8,5.05,"roof")
def openings(s):
    S=((-17.9,-5.2),(12.2,-5.2)); N=((12.2,7.2),(-17.9,7.2))
    for u in (-15,-11.5,-8,-5,9.5):
        t=(u+17.9)/30.1; s.win(S,t,1.25,1.8,4.6); s.win(S,t,1.25,5.6,8.4); s.win(S,t,0.9,0.3,1.3)
    for u in (-14,-9,-4,1,6,10):
        t=(12.2-u)/30.1; s.win(N,t,1.2,1.8,4.6); s.win(N,t,1.2,5.6,8.4)
    s.win(((-2.6,-7.0),(2.6,-7.0)),0.5,2.6,0.9,5.2,"arch")  # large Romanesque entrance arch
    s.win(((-2.6,-7.0),(2.6,-7.0)),0.5,1.0,7.2,9.6); s.steps(((-2.6,-7.0),(2.6,-7.0)),0.5,w=3.4,top=0.9,n=5)
    for u in (3.95,6.25): s.win(((2.6,-6.2),(7.6,-6.2)),(u-2.6)/5.0,0.9,9.8,12.4)  # stage-5 tower PAIRED windows
    for v in (-4.6,-2.6): s.win(((7.6,-6.2),(7.6,-1.0)),(v+6.2)/5.2,0.9,9.8,12.4)
    s.win(((2.6,-6.2),(7.6,-6.2)),0.5,1.1,2.2,4.2,"arch")   # small round-arch near tower base
    for u in (14.4,16.9,19.4,21.9,24.2):  # stage-5 annex: dense REGULAR windows, subdivided not blank
        s.win(((12.2,-15.9),(25.5,-15.9)),(u-12.2)/13.3,1.1,1.3,3.1); s.win(((12.2,-15.9),(25.5,-15.9)),(u-12.2)/13.3,1.1,3.7,5.2)
    for v in (-13,-9.5,-6,-2.5,1,4.5):
        s.win(((25.5,-15.9),(25.5,7.1)),(v+15.9)/23.0,1.1,1.3,3.1); s.win(((25.5,-15.9),(25.5,7.1)),(v+15.9)/23.0,1.1,3.7,5.2)
    for u in (-23.6,-21.7,-19.8):
        s.win(((-25.5,0.9),(-17.9,0.9)),(u+25.5)/7.6,1.1,1.3,3.1); s.win(((-25.5,0.9),(-17.9,0.9)),(u+25.5)/7.6,1.1,3.7,5.2)
    for u in (5.5,8.5,11.5,14.5):
        s.win(((3.5,-21.2),(17.2,-21.2)),(u-3.5)/13.7,1.1,1.2,3.4)
    s.cyl(5.1,-3.6,0.06,13.55,TOTAL,mat="trim",seg=6)       # flagpole on flat tower cap (photo flag)
def refinement(s):
    s.band(-17.9,12.2,-5.2,7.2,0,1.55,mat="trim",off=0.11)  # limestone base
    s.band(-17.9,12.2,-5.2,7.2,5.15,5.42,off=0.09)
    s.band(2.6,7.6,-6.2,-1.0,9.3,9.6,off=0.09)
    s.band(12.2,25.5,-15.9,7.1,0,1.0,mat="trim",off=0.09); s.band(12.2,25.5,-15.9,7.1,3.3,3.55,off=0.08)  # annex subdivision
    s.band(-25.5,-17.9,0.9,11.3,0,1.0,mat="trim",off=0.09); s.band(-25.5,-17.9,0.9,11.3,3.3,3.55,off=0.08)
    s.box(-3.05,-2.6,-7.15,-6.9,0.9,5.2,"trim"); s.box(2.6,3.05,-7.15,-6.9,0.9,5.2,"trim")  # entrance arch surround
    s.chimney(-13.5,3.5,10.8,13.4,w=1.15)                   # large chimney, photo left
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '1893 H.R.P. Hamilton, simplified Victorian Romanesque, solid brick on limestone base, small clockless tower primary embellishment; tall tower roof and gables removed, 2/2 sash repl')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held pending re-judge"}))
