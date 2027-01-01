#!/usr/bin/env python3
"""Pocahontas County Courthouse (81000264). Evidence: Iowa Site Inventory
+ Photos viewed. 1923, Proudfoot, Bird & Rawson, stone, austere neoclassicism,
classical Greco-Roman design, upper window portions blocked in. Photos (south
front + east end): raised basement + two tall floors + attic parapet storey
with slit windows, nine-bay pilastered south front, triple-arched central
entrance, central raised pediment block, heavy cornice, chimney. Match: top
candidate 78724da5 named 'Pocahontas County Courthouse', point-in, 926 m2,
34.7x26.6 m. u E along south front, v N. Anchor = ring vertex-mean.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '78724da5-2887-4d09-89be-f4b538cb9151', 'version': 2, 'outline': [[-94.6686515, 42.7372696], [-94.6690752, 42.7372702], [-94.6690759, 42.7370298], [-94.6686521, 42.7370292], [-94.6686515, 42.7372696]]},
]
import math, sys
from pathlib import Path

REF = "81000264"; NAME = 'Pocahontas County Courthouse'
GERS = "78724da5-2887-4d09-89be-f4b538cb9151"
ANG = 0; EAVE = 13.0; TOTAL = 14.6
WALL = [0.76, 0.71, 0.62, 1]; ROOF = [0.32, 0.32, 0.32, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-94.66886367, 42.73714970)
WKB = "01030000000100000005000000f73aa92fcbaa57c0e12aaad95e5e454023a4c920d2aa57c05ea8b2de5e5e4540ac42b923d2aa57c0b69613fe565e4540b6792d32cbaa57c039190bf9565e4540f73aa92fcbaa57c0e12aaad95e5e4540"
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
    s.walls(-17.35,17.35,-13.3,13.3,0,EAVE)
    for i in range(8): s.box(-17.35+i*4.3375,-17.35+(i+1)*4.3375,-13.3,13.3,EAVE-0.15,EAVE,"roof")  # roof slab in strips (render depth-sort)
    s.box(-5.8,5.8,-13.3,-6.5,EAVE,14.2,"wall")             # low rectangular central raised parapet block (bay-aligned)
    for i in range(6): s.box(-6.0+i*2.0,-4.0+i*2.0,-13.5,-6.3,14.2,14.45,"trim")  # flat cap in segments
def openings(s):
    F=((-17.35,-13.3),(17.35,-13.3)); Bk=((17.35,13.3),(-17.35,13.3))
    E=((17.35,-13.3),(17.35,13.3)); W=((-17.35,13.3),(-17.35,-13.3))
    for u in (-15.4,-11.6,-7.7,-3.85,0.0,3.85,7.7,11.6,15.4):  # nine south bays
        t=(u+17.35)/34.7
        s.win(F,t,1.15,0.6,2.0)
        if abs(u)>1: s.win(F,t,1.45,3.4,6.6); s.win(F,t,1.45,7.8,11.0)
        s.win(F,t,0.75,11.8,12.7)                           # attic slit windows, strengthened
    for du in (-1.9,0.0,1.9):                               # triple-arched entrance
        s.win(F,(du+17.35)/34.7,1.45,0.7,3.6,"arch")
    s.steps(F,0.5,w=7.2,top=0.7,n=4)
    for u in (-2.85,-0.95,0.95,2.85): s.box(u-0.3,u+0.3,-13.62,-13.24,0.7,3.6,"trim")  # triple-arch piers
    s.box(-3.4,3.4,-13.66,-13.2,3.6,3.98,"trim")            # entrance entablature
    for seg in (E,W):
        for t in (0.16,0.36,0.56,0.76,0.92):
            s.win(seg,t,1.35,3.4,6.6); s.win(seg,t,1.35,7.8,11.0); s.win(seg,t,0.6,11.85,12.65)
    for u in (-13.0,-6.5,0.0,6.5,13.0):
        t=(17.35-u)/34.7; s.win(Bk,t,1.4,3.4,6.6); s.win(Bk,t,1.4,7.8,11.0)
def refinement(s):
    s.band(-17.35,17.35,-13.3,13.3,0,2.7,mat="trim",off=0.1)   # rusticated basement
    for h in (2.7,7.05,11.35): s.band(-17.35,17.35,-13.3,13.3,h,h+0.36,off=0.11)
    s.band(-17.35,17.35,-13.3,13.3,12.6,EAVE,off=0.28)      # heavy cornice
    s.band(-17.35,17.35,-13.3,13.3,EAVE,13.45,mat="wall",off=0.1)
    for u in (-17.0,-13.5,-9.65,-5.8,-1.95,1.95,5.8,9.65,13.5,17.0):
        s.box(u-0.36,u+0.36,-13.66,-13.24,2.7,11.35,"trim") # south pilasters
    s.box(-5.8,5.8,-13.56,-13.24,13.35,13.62,"trim")        # raised-block frieze (no wedge/pediment panel)
    for u in (-3.85,0.0,3.85): s.win(((-17.35,-13.3),(17.35,-13.3)),(u+17.35)/34.7,0.7,13.0,13.3)  # block slit windows
    s.chimney(12.5,8.0,EAVE,15.0,w=1.0)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Stone block 34.7x26.6 m, nine-bay pilastered south front, triple-arch entrance, attic parapet, central raised block to 14.6 m.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
