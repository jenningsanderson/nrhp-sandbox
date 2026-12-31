#!/usr/bin/env python3
"""Thomsen Round Barn, Armstrong vic. (86001426). Evidence: Iowa Site
Inventory + Photos viewed. 1911-12 true-round Illinois/Crouch dairy barn,
diameter 65 ft, concrete foundation, 1st floor cement block, board-and-batten
above, single-hip gambrel roof, wood shingles, central wood-stave silo 16 ft
(interior), stalls facing silo; large metal cupola taken down after windstorm
(preserved in loft) -- modelled WITHOUT cupola, small cap only. Photos: white
board walls over block base, big sliding door, small square windows, low-pitch
conical gambrel roof. Match: top candidate 098967fc point-in-footprint but
only a 103.8 m2 rectangle fragment of the 308 m2 round plan; model is the
true 19.8 m-diameter round barn centred on the anchor. Anchor unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '098967fc-e189-4791-bde8-0143642c3530', 'version': 4, 'outline': [[-94.497987, 43.346058], [-94.497987, 43.346171], [-94.498089, 43.346171], [-94.498089, 43.346058], [-94.497987, 43.346058]]},
]
import math, sys
from pathlib import Path

REF = "86001426"; NAME = 'Thomsen Round Barn'
GERS = "098967fc-e189-4791-bde8-0143642c3530"
ANG = 0; EAVE = 7.5; TOTAL = 12.2
WALL = [0.9, 0.88, 0.84, 1]; ROOF = [0.32, 0.3, 0.28, 1]
ACCENT = [0.25, 0.22, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-94.49803800, 43.34611450)
WKB = "0103000000010000000500000052b5dd04df9f57c07442e8a04bac454052b5dd04df9f57c06ce9d1544fac4540d45fafb0e09f57c06ce9d1544fac4540d45fafb0e09f57c07442e8a04bac454052b5dd04df9f57c07442e8a04bac4540"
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

def _tangent(deg):
    a=math.radians(deg); cx,cy=9.9*math.cos(a),9.9*math.sin(a)
    tx,ty=-math.sin(a),math.cos(a)
    return ((cx-1.6*tx,cy-1.6*ty),(cx+1.6*tx,cy+1.6*ty))
def massing(s):
    s.cyl(0,0,9.9,0,3.0,mat="trim",seg=28)                  # cement-block first floor
    s.cyl(0,0,9.9,3.0,EAVE,mat="wall",seg=28)               # board-and-batten drum
    s.cone(0,0,10.5,EAVE,10.6,seg=28)                       # gambrel hip, lower steep pitch
    s.cone(0,0,5.2,10.0,TOTAL,seg=28)                       # upper low pitch, sharp two-pitch break; NO cupola stub (removed after windstorm)
def openings(s):
    s.win(_tangent(-90),0.5,3.4,0.15,3.6,"door")            # big sliding door, south (photo)
    s.win(_tangent(-90),0.5,1.9,4.4,6.6,"door")             # enlarged hay door above sliding door
    for deg in (-150,-120,-60,-30,0,30,60,90,120,150,180):
        s.win(_tangent(deg),0.5,0.85,1.5,2.45)              # small square windows, block level
    for deg in (-135,-45,45,135):
        s.win(_tangent(deg),0.5,0.8,4.4,5.5)
def refinement(s):
    s.cyl(0,0,10.02,2.85,3.15,mat="trim",seg=28)            # block/board junction band
    s.cyl(0,0,10.05,EAVE-0.28,EAVE,mat="trim",seg=28)       # eave band
    for i in range(28):                                     # board-and-batten battens
        a=2*math.pi*i/28; x,y=9.96*math.cos(a),9.96*math.sin(a)
        s.box(x-0.07,x+0.07,y-0.07,y+0.07,3.15,EAVE-0.28,"trim")

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'True-round drum r=9.9 m, block base + white board-and-batten, two-pitch conical gambrel roof to 12.2 m, no cupola.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
