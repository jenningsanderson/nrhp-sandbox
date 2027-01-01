#!/usr/bin/env python3
"""Upper South Hotel (66000336). Nomination is Amana Colonies district: older structures large, at least two stories, sturdy rectangular gable-roofed brick/brownish sandstone/clapboard, little decoration except wooden door hoods/porches, brick hoodmoulds/sills, white wooden trim. Photos are district views, none identified as this hotel. Footprint 464 m2, long N-S block with east notch.
u/v frame ANG=0 deg (u along principal facade/long axis, v north/inward).
Anchor = footprint ring vertex-mean, unverified. No arguments; writes
candidate.gltf beside itself. Bespoke sculpt, no generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'd1fcc9dd-d316-41ba-8cf9-154983c50f32', 'version': 4, 'outline': [[-91.9681558, 41.7656209], [-91.968165, 41.7656211], [-91.9681567, 41.7658141], [-91.9683282, 41.7658182], [-91.9683409, 41.7655225], [-91.9681897, 41.7655188], [-91.9681876, 41.7655668], [-91.9681581, 41.7655661], [-91.9681558, 41.7656209]]},
]
import math, sys
from pathlib import Path
REF="66000336"; NAME='Upper South Hotel'; GERS="d1fcc9dd-d316-41ba-8cf9-154983c50f32"
ANG=0; EAVE=8.6; TOTAL=12.2
WALL=[0.58, 0.36, 0.27, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-91.9682042, 41.76562993333333)
WKB="01030000000100000009000000b29bbe43f6fd56c02a519bddffe144407008556af6fd56c053d048dfffe14440cff98447f6fd56c06828493206e24440dab2d716f9fd56c03ed7ad5406e2444045381c4cf9fd56c014ed2aa4fce14440bd74eed1f6fd56c0913c2185fce1444022991fc9f6fd56c0a273c817fee14440e136644df6fd56c09036e911fee14440b29bbe43f6fd56c02a519bddffe14440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline/manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.walls(-10.3,3.9,-7.0,20.8,0,EAVE)  # north/main long block
    s.walls(-11.3,1.3,-12.3,-7.0,0,7.4)  # south block (footprint step)
    s.roof_gable(-10.3,3.9,-7.0,20.8,EAVE,12.2,axis="v",over=0.4)
    s.roof_gable(-11.3,1.3,-12.3,-7.0,7.4,10.6,axis="v",over=0.35)
def openings(s):
    E=((3.9,-7.0),(3.9,20.8)); W=((-10.3,20.8),(-10.3,-7.0))
    for v in (-4,0,4,8,12,16,19.5):
        for h0,h1 in ((1.2,3.4),(4.2,6.4),(7.0,8.3)): s.win(E,(v+7)/27.8,1.05,h0,h1)
    for v in (-4,0,4,8,12,16,19.5):
        for h0,h1 in ((1.2,3.4),(4.2,6.4)): s.win(W,(20.8-v)/27.8,1.05,h0,h1)
    for u in (-7,-3.5,0.5):
        s.win(((-10.3,20.8),(3.9,20.8)),(u+10.3)/14.2,1.05,1.2,3.4)
        s.win(((-10.3,20.8),(3.9,20.8)),(u+10.3)/14.2,1.05,4.2,6.4)
    s.win(((-10.3,20.8),(3.9,20.8)),0.5,1.0,8.9,10.8)
    s.win(E,0.5,1.3,0.3,3.2,"door"); s.steps(E,0.5,w=2.2,top=0.35,n=2)
    for u in (-8,-4.5,-1): s.win(((1.3,-12.3),(-11.3,-12.3)),(1.3-u)/12.6,1.0,1.2,3.3); s.win(((1.3,-12.3),(-11.3,-12.3)),(1.3-u)/12.6,1.0,4.1,6.2)
def refinement(s):
    s.band(-10.3,3.9,-7.0,20.8,0,0.7,off=0.1); s.band(-10.3,3.9,-7.0,20.8,EAVE-0.35,EAVE,off=0.16)
    s.box(3.9,5.3,5.2,8.8,3.35,3.6,"trim")  # plain wooden door hood/porch
    for v in (5.5,8.5): s.column(5.05,v,0.3,3.35,r=0.1)
    s.chimney(-3.2,14,11.0,12.9,w=0.9); s.chimney(-3.2,-1,11.0,12.9,w=0.9)
def fix(s):
    s.band(-10.3,3.9,-7.0,20.8,3.75,3.95,off=0.07); s.band(-10.3,3.9,-7.0,20.8,6.75,6.95,off=0.07)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m total 12.2 m; Plausible Amana block but generic; no evidenced hotel features, porch/bays conjectural.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held"}))
