#!/usr/bin/env python3
"""Hancock County Courthouse, 855 State St. Garner (81000240). Evidence: 1899, F.W. Kinney; two storeys, tan brick with limestone/granite accents on exposed rusticated-stone ground level; cupola, tower, roof balustrade and corner-tower roofs removed, upper windows boarded (inventory). Most interesting feature: main entrance recessed beneath triple-arch facade with short thick columns, heavy stone pedestals and balustrade. Photo (1979, looking southeast): west front with flat-topped corner towers, arched tall windows, dormer on north roof slope, entrance walk/lawn. No cupola modelled. Match: **Reassigned**: index match `5e64203a` (162.6 m2 ML rectangle, 7.8 m from NRHP point) rejected as a house-sized fragment far too small for this courthouse. Chosen `20aaa392` (OSM, 1175.7 m2, centroid ~102 m north of NRHP point): 855 State St. place location (43.097342,-93.60147) falls inside its north-east block; outline is the historic courthouse plus the 1977 sheriff/jail facility south of it, connected 1999. Historic block modelled in the NE portion only; expansion not modelled. **footprintProblem: too-big**; sculptor footprint-fit estimate 2.5/5. Anchor unverified. Anchor = footprint ring vertex-mean, unverified. Stage-5 judge fix applied; held pending independent re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '20aaa392-d3d9-4baf-9627-d02a16815adb', 'version': 5, 'outline': [[-93.601182, 43.0974123], [-93.6014694, 43.0974083], [-93.6014646, 43.0972234], [-93.6015121, 43.0972227], [-93.6015111, 43.0971825], [-93.601686, 43.0971801], [-93.6016824, 43.0970451], [-93.6015644, 43.0970467], [-93.6015633, 43.0970058], [-93.6013989, 43.0970081], [-93.6014001, 43.0970536], [-93.6012196, 43.0970561], [-93.6012254, 43.0972762], [-93.6011785, 43.0972769], [-93.601182, 43.0974123]]},
]
import math, sys
from pathlib import Path
REF="81000240"; NAME='Hancock County Courthouse'; GERS="20aaa392-d3d9-4baf-9627-d02a16815adb"
ANG=0; EAVE=12.0; TOTAL=14.2
WALL=[0.62, 0.48, 0.34, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.17, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-93.60143270, 43.09717127); CENTER=(8.85, 16.1)
WKB="0103000000010000000f000000683c11c4796657c0345d9901788c4540dda282797e6657c0f26d0be0778c4540e9ac60657e6657c0f5b3fdd0718c45407d699b2c7f6657c0e4761ecb718c454095ab69287f6657c02c9fe579708c4540821dff05826657c038a9c365708c45400ba5e5f6816657c0585e4df96b8c4540061cf807806657c0a557b9066c8c454053fe5a03806657c0db42a1af6a8c45406dd6cf517d6657c03a79ecc26a8c4540ea53d8567d6657c0c3fa9a406c8c4540b5edc5617a6657c04cb093556c8c454092a1197a7a6657c0efd6e88b738c4540bc2363b5796657c00014c891738c4540683c11c4796657c0345d9901788c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT / "pipeline")); sys.path.insert(0,str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-2.8,20.5,5.7,26.5,0,EAVE)  # historic block, NE part of outline
    s.roof_hip(-2.8,20.5,5.7,26.5,EAVE-0.4,13.4,inset=6.5,over=0.15)
    for v in (5.7,26.5):  # west corner towers, roofs removed: flat caps, no cupola
        s.box(-4.6,0.2,v-2.4,v+2.4,0,13.5,mat="wall")
        s.box(-4.9,0.5,v-2.7,v+2.7,13.5,13.9,mat="trim")
    for v in (5.7,26.5):  # east corner piers
        s.box(18.6,20.9,v-1.8,v+1.8,0,12.9,mat="wall")
    s.box(-5.6,-2.8,12.6,19.6,0,5.4,mat="wall")  # recessed triple-arch entrance block, west
    s.box(-6.0,-2.6,12.2,20.0,5.4,6.0,mat="trim")  # pedestal/balustrade entablature
def openings(s):
    W=((-2.8,26.5),(-2.8,5.7)); N=((-2.8,26.5),(20.5,26.5))
    E=((20.5,5.7),(20.5,26.5)); S=((20.5,5.7),(-2.8,5.7))
    for v in (13.9,16.1,18.3):  # triple arch, short thick columns between (stage-5: enlarged)
        s.win(((-5.6,19.6),(-5.6,12.6)),(19.6-v)/7.0,1.78,0.55,5.2,kind="arch")
    for v in (12.85,15.0,17.2,19.35):  # heavy pedestals, thick shafts, block capitals
        s.column(-5.92,v,0.85,4.8,r=0.5)
        s.box(-6.42,-5.42,v-0.52,v+0.52,0,0.85,mat="trim")
        s.box(-6.35,-5.5,v-0.46,v+0.46,4.8,5.4,mat="trim")
    for v in (5.7,26.5):  # tall arched tower recesses, west face (stage-5)
        s.win(((-4.6,v+2.4),(-4.6,v-2.4)),0.5,1.7,2.9,11.2,kind="arch")
        s.win(((-4.6,v+2.4),(-4.6,v-2.4)),0.5,1.15,0.75,2.2,kind="arch")
    s.win(((-4.6,28.9),(0.2,28.9)),0.5,1.7,2.9,11.2,kind="arch")  # NW tower, north face
    s.win(((0.2,3.3),(-4.6,3.3)),0.5,1.7,2.9,11.2,kind="arch")  # SW tower, south face
    s.steps(((-5.6,19.6),(-5.6,12.6)),0.5,w=5.6,top=0.7,n=4)
    for v in (8.6,11.0,21.2,23.6):  # west bays flanking entrance
        t=(26.5-v)/20.8
        s.win(W,t,1.15,0.7,2.1); s.win(W,t,1.35,3.2,6.2,kind="arch"); s.win(W,t,1.35,7.4,10.9,kind="arch")
    for u in (1.5,5.5,9.5,13.5,17.5):  # north elevation (photo)
        t=(u+2.8)/23.3
        s.win(N,t,1.15,0.7,2.1); s.win(N,t,1.4,3.2,6.2,kind="arch"); s.win(N,t,1.4,7.4,10.9,kind="arch")
    for v in (9.5,13.5,17.5,21.5):
        t=(v-5.7)/20.8; s.win(E,t,1.3,3.2,6.2,kind="arch"); s.win(E,t,1.3,7.4,10.9,kind="arch")
    for u in (2.5,7.5,12.5,17.5):
        t=(20.5-u)/23.3; s.win(S,t,1.3,3.2,6.2,kind="arch"); s.win(S,t,1.3,7.4,10.9,kind="arch")
    s.dormer(9.5,24.6,"N",11.3,w=1.7,h=1.7,depth=1.8)
def refinement(s):
    s.band(-2.8,20.5,5.7,26.5,0,2.6,mat="trim",off=0.12)  # rusticated stone ground level
    for h in (2.6,6.8,11.15): s.band(-2.8,20.5,5.7,26.5,h,h+0.34,off=0.11)
    s.band(-2.8,20.5,5.7,26.5,EAVE,12.55,mat="wall",off=0.14)  # parapet, balustrade removed
    s.band(-2.8,20.5,5.7,26.5,12.55,12.8,off=0.2)
    s.rail(((-5.9,12.5),(-5.9,19.7)),6.0,6.8,n=17)  # entrance balustrade (stage-5: denser)
    s.rail(((-5.9,12.5),(-2.9,12.5)),6.0,6.8,n=7); s.rail(((-2.9,19.7),(-5.9,19.7)),6.0,6.8,n=7)
    for v in (5.7,26.5):  # stone banding + corner quoins on flat-capped towers (stage-5; no cupola)
        for h in (2.6,6.8,11.15): s.band(-4.6,0.2,v-2.4,v+2.4,h,h+0.36,off=0.13)
        s.band(-4.6,0.2,v-2.4,v+2.4,12.95,13.5,off=0.16)
        for vv in (v-2.4,v+2.4): s.box(-4.78,-4.42,vv-0.18,vv+0.18,0,13.5,mat="trim")
    s.chimney(15.5,21.5,12.2,14.2,w=0.95)  # chimney verified against photo; dormer kept, no cupola

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(*CENTER)  # outward-normal reference = building centre
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 fix (triple-arch entrance, tower arches/banding) held pending re-judge; footprint also covers 1977/1999 sheriff/jail expansion south of historic block (not modelled); reassigned from index fragment.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
