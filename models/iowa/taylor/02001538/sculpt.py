#!/usr/bin/env python3
"""Lenox Hotel (02001538). 1915-16, three-storey brick masonry hotel with full lower level, first level raised 3.5 ft, set back 13 ft 2 in for one-storey raised concrete/brick entry porch with symmetrical end steps, second-floor front balcony full width, large double-hung windows approx 10 ft on centre all sides, lobby 20x32 ft full width, 1960s one-storey rear addition/garage. Photos: west front 3 bays, flat parapet, porch+balcony, tall sash.
Match: Top candidate kept: southern of two stacked Main-St blocks (northern is Tremont Lodge per nomination), 23.6 m deep east from Main St x 11 m wide matching lobby width/3-bay front; south-east notch in outline = wrong-shape, modelled as rectangular main block with rear addition noted.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f5a88845-4d1e-4e00-9b7b-364b7753b388', 'version': 5, 'outline': [[-94.5591918, 40.8811074], [-94.5594721, 40.881112], [-94.5594749, 40.8810115], [-94.5593461, 40.8810094], [-94.5593448, 40.8810533], [-94.5591934, 40.8810508], [-94.5591918, 40.8811074]]},
]
import math, sys
from pathlib import Path
REF = "02001538"; NAME = 'Lenox Hotel'
GERS = "f5a88845-4d1e-4e00-9b7b-364b7753b388"
ANG = 0; EAVE = 11.6; TOTAL = 12.2
WALL = [0.58, 0.34, 0.26, 1]; ROOF = [0.3, 0.29, 0.28, 1]
ACCENT = [0.17, 0.21, 0.25, 1]; TEXTURE = "brick"
ANCHOR = (-94.55933718, 40.8810574)
WKB = "010300000001000000070000003f4c67ccc9a357c0bda19520c870444090211164cea357c07c0e2c47c8704440b49bcf6fcea357c030f31dfcc47044404aa99553cca357c0fb3b80eac470444003cc214ecca357c035c4c25ac6704440e6481dd3c9a357c0ac0eca45c67044403f4c67ccc9a357c0bda19520c8704440"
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
    s.walls(-11.5,12.2,-5.2,5.8,0,EAVE)
    s.box(-11.5,12.2,-5.2,5.8,EAVE-0.2,EAVE,"roof")
    s.box(-14.6,-11.5,-5.2,5.8,0,1.15,"trim")        # raised entry porch podium
    s.box(-14.6,-11.5,-5.2,5.8,4.55,4.85,"trim")     # porch roof / balcony deck
    s.walls(12.2,15.4,-5.2,-1.2,0,3.2)               # 1960s rear addition tucked SE behind block
    s.box(12.2,15.4,-5.2,-1.2,3.2,3.45,"roof")

def openings(s):
    W=((-11.5,5.8),(-11.5,-5.2)); S=((-11.5,-5.2),(12.2,-5.2)); N=((12.2,5.8),(-11.5,5.8)); E=((12.2,-5.2),(12.2,5.8))
    for v in (-3.4,0.3,4.0):
        t=(5.8-v)/11.0; s.win(W,t,1.25,1.5,4.3); s.win(W,t,1.25,5.4,8.0); s.win(W,t,1.25,8.8,11.0)
    s.win(W,0.473,1.6,1.15,4.3,"door")
    for u in (-8.0,-3.5,1.0,5.5,10.0):              # 5 regular side bays (photo rhythm)
        ts=(u+11.5)/23.7; tn=(12.2-u)/23.7
        for h0,h1 in ((1.5,4.3),(5.4,8.0),(8.8,11.0)):
            s.win(S,ts,1.15,h0,h1); s.win(N,tn,1.15,h0,h1)
        s.win(S,ts,1.0,0.35,1.25); s.win(N,tn,1.0,0.35,1.25)  # lower-level partial windows
    for v in (-2.5,2.5):
        t=(v+5.2)/11.0; s.win(E,t,1.1,5.4,8.0); s.win(E,t,1.1,8.8,11.0)
    for v in (-4.8,-1.6,1.6,4.8):                   # brick porch piers (judge fix)
        s.box(-14.55,-14.0,v-0.28,v+0.28,1.15,4.55,"wall")
        s.box(-14.62,-13.93,v-0.35,v+0.35,1.15,1.45,"trim")
        s.box(-14.62,-13.93,v-0.35,v+0.35,4.25,4.55,"trim")
    s.rail(((-14.55,5.8),(-14.55,-5.2)),4.85,5.85,n=15)       # balcony front
    s.rail(((-14.55,5.75),(-11.5,5.75)),4.85,5.85,n=5)        # railing returns
    s.rail(((-11.5,-5.15),(-14.55,-5.15)),4.85,5.85,n=5)
    for u in (13.2,14.6): s.win(((12.2,-5.2),(15.4,-5.2)),(u-12.2)/3.2,0.95,1.0,2.7)
    s.steps(((-14.6,5.8),(-14.6,-5.2)),0.06,w=2.0,top=1.15,n=5)
    s.steps(((-14.6,5.8),(-14.6,-5.2)),0.94,w=2.0,top=1.15,n=5)

def refinement(s):
    s.band(-11.5,12.2,-5.2,5.8,0,1.35,mat="trim",off=0.08)
    for h in (4.85,8.25): s.band(-11.5,12.2,-5.2,5.8,h,h+0.3,off=0.09)
    s.band(-11.5,12.2,-5.2,5.8,11.15,11.6,off=0.14)
    s.band(-11.5,12.2,-5.2,5.8,EAVE,12.2,mat="wall",off=0.1)  # parapet
    s.chimney(8.5,0.3,11.4,13.0,w=0.85)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Lenox Hotel: eave 11.6 m, total 12.2 m; held pending re-judge (stage-5 fix); footprint_problem wrong-shape.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-rejudge"}))
