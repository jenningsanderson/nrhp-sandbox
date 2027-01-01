#!/usr/bin/env python3
"""Iowa County Courthouse (81000247). Iowa Site Inventory: 1892-93 Foster & Liebbe, Richardsonian influence, square tower base ending in octagonal top stage and high pointed roof (unique in Iowa), two-story Berea stone, 93x74 ft, tower 137 ft, segmental-arched windows (upper portions filled), glass/aluminum main entrance. Photos viewed: central tall tower with clock, steep spire, hip-roofed stone wings, arched entrance. Named Overture footprint 542 m2.
u/v frame ANG=0 deg (u along principal facade/long axis, v north/inward).
Anchor = footprint ring vertex-mean, unverified. No arguments; writes
candidate.gltf beside itself. Bespoke sculpt, no generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '680d4635-05c7-4dbd-b231-c324942fcb42', 'version': 2, 'outline': [[-92.0704413, 41.7982869], [-92.0706925, 41.798286], [-92.0706912, 41.7980521], [-92.0704399, 41.7980529], [-92.0704413, 41.7982869]]},
]
import math, sys
from pathlib import Path
REF="81000247"; NAME='Iowa County Courthouse'; GERS="680d4635-05c7-4dbd-b231-c324942fcb42"
ANG=0; EAVE=11.0; TOTAL=41.8
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-92.07054124, 41.79819296)
WKB="010300000001000000050000006af2391c820457c0a129e0432ee64440a4e4d539860457c0656d533c2ee644405c076234860457c087003b9226e6444058b55a16820457c02efdf09826e644406af2391c820457c0a129e0432ee64440"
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
    s.walls(-12.5,8.4,-15.5,10.4,0,EAVE)
    s.roof_hip(-12.5,8.4,-15.5,10.4,EAVE,15.2,6.0,over=0.5)
    s.walls(-5.2,1.2,-15.5,-9.3,0,23.5)  # square tower base, south/entrance front
    s.cyl(-2.0,-12.4,3.15,23.5,29.0,seg=8)  # octagonal top stage
    s.cone(-2.0,-12.4,3.55,29.0,41.8,seg=8)  # high pointed roof, 137 ft
    for u,v in ((-12.5,-15.5),(8.4,-15.5),(-12.5,10.4),(8.4,10.4)):
        s.box(u-0.8,u+0.8,v-0.8,v+0.8,0,12.2,"wall")  # corner pavilions/piers
def openings(s):
    S=((-12.5,-15.5),(8.4,-15.5)); N=((8.4,10.4),(-12.5,10.4)); E=((8.4,-15.5),(8.4,10.4)); W=((-12.5,10.4),(-12.5,-15.5))
    for u in (-10.5,-8.0,3.5,6.0):
        s.win(S,(u+12.5)/20.9,1.35,1.4,4.6,"arch"); s.win(S,(u+12.5)/20.9,1.35,6.2,9.8,"arch")
    for u in (-10,-6,-2,2,6):
        s.win(N,(8.4-u)/20.9,1.3,1.4,4.6,"arch"); s.win(N,(8.4-u)/20.9,1.3,6.2,9.8,"arch")
    for v in (-11,-6,-1,4,8):
        s.win(E,(v+15.5)/25.9,1.3,1.4,4.6,"arch"); s.win(E,(v+15.5)/25.9,1.3,6.2,9.8,"arch")
        s.win(W,(10.4-v)/25.9,1.3,1.4,4.6,"arch"); s.win(W,(10.4-v)/25.9,1.3,6.2,9.8,"arch")
    s.win(S,0.502,2.3,0.4,5.2,"arch"); s.steps(S,0.502,w=4.2,top=0.5,n=4)
    for h0,h1 in ((7,10.5),(13,16.5),(18.5,22)): s.win(S,0.502,1.35,h0,h1,"arch")
    s.win(S,0.502,1.7,25.2,27.6,"disc")  # clock
def refinement(s):
    s.band(-12.5,8.4,-15.5,10.4,0,2.0,off=0.14)
    for h in (5.3,10.55): s.band(-12.5,8.4,-15.5,10.4,h,h+0.4,off=0.14)
    s.band(-5.2,1.2,-15.5,-9.3,23.1,23.6,off=0.2)
    s.chimney(5.5,6.0,13.5,16.2,w=0.9)
def fix(s):
    for u in (-5.2,1.2): s.box(u-0.55,u+0.55,-16.05,-14.95,0,23.5,"wall")
    s.win(S:=((-12.5,-15.5),(8.4,-15.5)),0.502,2.0,25.0,27.9,"disc")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0 m total 41.8 m; Tower/spire and stone massing strong; wing roofs plain and entrance arch small.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":False,"stage":5,"status":"finished"}))
