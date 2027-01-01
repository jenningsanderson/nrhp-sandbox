#!/usr/bin/env python3
"""Allee, Jesse J. and Mary F., House (92000271). Nomination: 1891 Queen Anne, 2.5-story wood frame, clapboard+patterned shingle, stone foundation/raised basement, cross-gabled asphalt roof, asymmetrical form, three-story shingle-clad projecting turret with conical roof (NE), cutaway bays, spindle/bracket porch on north (altered deck/posts), stained glass. Photos viewed: white clapboard, shingled gable ends with paired attic sash, polygonal front bay, north porch, tall sash.
u/v frame ANG=0 deg (u along principal facade/long axis, v north/inward).
Anchor = footprint ring vertex-mean, unverified. No arguments; writes
candidate.gltf beside itself. Bespoke sculpt, no generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '0e2d9f64-876f-4bdc-abec-0d500fc4099f', 'version': 4, 'outline': [[-95.009617, 42.589258], [-95.009618, 42.589408], [-95.009764, 42.589407], [-95.009763, 42.589277], [-95.009811, 42.589277], [-95.009811, 42.5892], [-95.009693, 42.5892], [-95.009693, 42.589258], [-95.009617, 42.589258]]},
]
import math, sys
from pathlib import Path
REF="92000271"; NAME='Allee, Jesse J. and Mary F., House'; GERS="0e2d9f64-876f-4bdc-abec-0d500fc4099f"
ANG=0; EAVE=7.0; TOTAL=11.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-95.00970966666667, 42.589282555555556)
WKB="01030000000100000009000000151f9f909dc057c004745fce6c4b4540fddcd0949dc057c01900aab8714b4540672b2ff99fc057c0498446b0714b45407f6dfdf49fc057c07ba4c16d6d4b4540070951bea0c057c07ba4c16d6d4b4540070951bea0c057c0cf66d5e76a4b4540028063cf9ec057c0cf66d5e76a4b4540028063cf9ec057c004745fce6c4b4540151f9f909dc057c004745fce6c4b4540"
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
    s.walls(-4.4,7.6,-2.7,13.9,0,EAVE)  # north main block of footprint
    s.walls(-8.3,1.4,-9.1,-0.6,0,5.6)  # SW wing block
    s.roof_gable(-4.4,7.6,-2.7,13.9,EAVE,10.6,axis="u",over=0.4)
    s.roof_gable(1.8,7.6,6.0,13.9,EAVE,10.9,axis="v",over=0.35)  # cross gable to north front
    s.roof_gable(-8.3,1.4,-9.1,-0.6,5.6,8.4,axis="u",over=0.35)
    s.cyl(6.9,13.1,1.95,0,8.6,seg=8)  # NE three-story turret
    s.cone(6.9,13.1,2.25,8.6,11.6,seg=8)
    s.box(-4.4,1.8,13.9,16.1,0,0.6,"trim"); s.roof_shed_v(-4.4,1.8,13.9,16.1,3.9,3.35,over=0.25)  # north porch
def openings(s):
    N=((-4.4,13.9),(7.6,13.9)); E=((7.6,-2.7),(7.6,13.9)); W=((-4.4,13.9),(-4.4,-2.7)); S=((7.6,-2.7),(-4.4,-2.7))
    for u in (-3.2,-0.6,3.2):
        s.win(N,(u+4.4)/12,1.05,1.15,3.55); s.win(N,(u+4.4)/12,1.05,4.25,6.45)
    s.win(N,0.42,1.25,0.6,3.35,"door"); s.steps(((-4.4,16.1),(1.8,16.1)),0.42,w=1.9,top=0.6,n=3)
    for v in (0.5,4.0,7.5,11.0):
        s.win(E,(v+2.7)/16.6,1.0,1.2,3.5); s.win(E,(v+2.7)/16.6,1.0,4.3,6.4)
    for v in (1.0,5.0,9.0,12.0): s.win(W,(13.9-v)/16.6,1.0,1.2,3.5); s.win(W,(13.9-v)/16.6,1.0,4.3,6.4)
    for u in (-2.0,2.0,5.5): s.win(S,(7.6-u)/12,1.0,1.2,3.5); s.win(S,(7.6-u)/12,1.0,4.3,6.4)
    for u in (-6.5,-3.5,0): s.win(((-8.3,-9.1),(1.4,-9.1)),(u+8.3)/9.7,0.95,1.1,3.2)
    for u in (-4.0,0.2,1.6): s.column(u,15.85,0.6,3.4,r=0.11)
    # paired attic sash in shingled gables
    s.win(((-4.4,-2.7),(-4.4,13.9)),0.5,1.5,7.6,9.4); s.win(((1.8,13.9),(7.6,13.9)),0.5,1.5,7.7,9.6)
def refinement(s):
    s.band(-4.4,7.6,-2.7,13.9,0,0.8,off=0.1); s.band(-8.3,1.4,-9.1,-0.6,0,0.8,off=0.1)
    s.band(-4.4,7.6,-2.7,13.9,3.85,4.05,off=0.08); s.band(-4.4,7.6,-2.7,13.9,EAVE-0.3,EAVE,off=0.14)
    s.chimney(-1.0,5.5,9.2,11.3,w=0.85)
def fix(s):
    for h0,h1 in ((1.2,3.5),(4.3,6.4),(7.0,8.4)):
        s.win(((5.0,14.75),(8.8,14.75)),0.5,1.15,h0,h1)
    s.rail(((-4.4,16.05),(1.8,16.05)),0.65,1.45,n=13)
    s.brackets(((-4.4,15.9),(1.8,15.9)),3.35,n=9)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m total 11.6 m; Cross gables and turret present but turret reads as plain cylinder; porch spindlework absent.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held"}))
