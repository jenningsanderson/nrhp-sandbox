#!/usr/bin/env python3
"""West Grove United Methodist Church, West Grove (04000514). Evidence: NPS nomination Text Section 7 read + Photos viewed (cache-first, paced fetch 2026-12-31, no 429). 1904 (1903 construction) one-story white wood-frame Gothic Revival church, weatherboard, shingled gable roof, two-story Gothic bell tower with round stained-glass windows south+west, four louvered openings, copper cross on spire, 18 stained-glass windows (15 Gothic-arched, centre north/south larger 44x148in, flanking 34x106in), altar outset middle of east wall, canopy awning over double entry doors, concrete-block basement above ground. Photo: south gable side three lancets centre tall, tower west with round window, louvered spire dormer, cross, east altar projection. Match: Index candidate 08b5826c (score 15.4, dist 24.6m assumptive, 205m2, 17.7x13.5m) shape verifies identity: west tower protrusion + main rectangular nave/overflow block matching text/photo: footprintProblem none, anchor unverified. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{'gersId': '08b5826c-ac2e-4d20-8a63-c7a33165da46', 'version': 2, 'outline': [[-92.556949, 40.725817], [-92.55695, 40.725785], [-92.556797, 40.725783], [-92.556794, 40.725904], [-92.556944, 40.725906], [-92.556945, 40.72588], [-92.557001, 40.725881], [-92.557003, 40.725818], [-92.556949, 40.725817]]}]
import math, sys
from pathlib import Path
REF="04000514"; NAME='West Grove United Methodist Church'; GERS="08b5826c-ac2e-4d20-8a63-c7a33165da46"
ANG=0; EAVE=5.4; TOTAL=14.8
WALL=[0.93, 0.92, 0.89, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.3, 0.38, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-92.55692287, 40.72584675)
WKB="010300000001000000090000008e226b0da52357c0bff04a92e75c444076e09c11a52357c0b476db85e65c4440b360e28fa22357c0137f1475e65c4440fa264d83a22357c08e041a6cea5c4440056d72f8a42357c02ffce07cea5c4440ed2aa4fca42357c00569c6a2e95c4440b7b585e7a52357c0d6e429abe95c44408731e9efa52357c08f6cae9ae75c44408e226b0da52357c0bff04a92e75c4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.2,h0-0.06,h1+0.06,"trim",0.055); _strips(s,seg,t,w,h0,h1,mat,0.08)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.105); _strips(s,seg,t,0.07,h0,h1,"trim",0.105,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.2,h0-0.03,h1+0.07,"trim",0.055); _strips(s,seg,t,w,h0,h1,"accent",0.08)
    _strips(s,seg,t,w*0.6,h1-0.8,h1-0.16,"trim",0.105)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.105,n=1)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.9
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.16)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.26,o,"trim",0.04); _strips(s,seg,t,w,h0,spring,"accent",0.08)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.92
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.08,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.105,n=1)

def massing(s):
    s.walls(-2.3,10.9,-7.0,6.5,0,5.4)                 # nave + overflow block
    s.roof_gable(-2.3,10.9,-7.0,6.5,5.4,8.9,axis="u",over=0.35)
    s.walls(-6.8,-2.3,-3.2,3.8,0,8.6)                 # two-story Gothic bell tower, west
    s.pyramid(-4.55,0.3,2.55,3.8,8.6,13.9,mat="roof") # spire
    s.walls(10.9,11.7,-2.2,2.2,0,4.2)                 # altar outset, east wall
    s.roof_gable(10.9,11.7,-2.2,2.2,4.2,5.4,axis="u",over=0.15)

def openings(s):
    S=((-2.3,-7.0),(10.9,-7.0)); N=((10.9,6.5),(-2.3,6.5))
    for t,w,h1 in ((0.22,0.95,4.3),(0.5,1.25,5.05),(0.78,0.95,4.3)):  # south three, centre larger
        A(s,S,t,w,1.35,h1); A(s,N,t,w,1.35,h1)        # north three likewise
    for t in (0.30,0.70): A(s,((11.7,2.2),(11.7,-2.2)),t,0.85,1.4,4.0)  # east two
    A(s,((-2.3,6.5),(-6.8,6.5)),0.5,0.0,0,0) if False else None
    TS=((-6.8,-3.2),(-2.3,-3.2)); TW=((-6.8,3.8),(-6.8,-3.2))
    A(s,TS,0.5,1.7,0.9,3.7)                           # arched double entry, tower south
    D(s,TS,0.5,1.5,0.75,3.2)
    s.win(TS,0.5,0.95,5.2,6.15,"disc"); s.win(TW,0.5,0.95,5.2,6.15,"disc")  # round tower windows S+W
    for seg in (TS,TW,((-2.3,3.8),(-6.8,3.8)),((-2.3,-3.2),(-2.3,3.8))):
        R(s,seg,0.5,0.85,6.9,8.15,mat="trim")         # louvered belfry openings, four directions
    s.steps(TS,0.5,w=2.6,top=0.75,n=4)

def refinement(s):
    s.band(-2.3,10.9,-7.0,6.5,0,0.85,mat="trim",off=0.09)   # concrete-block basement above ground
    s.band(-6.8,-2.3,-3.2,3.8,0,0.85,mat="trim",off=0.09)
    s.band(-6.8,-2.3,-3.2,3.8,8.25,8.65,off=0.16)     # tower cornice below spire
    s.roof_shed_v(-6.3,-2.8,-4.15,-3.15,3.95,3.65,over=0.05)  # canopy awning over entry
    s.box(-4.65,-4.45,0.2,0.4,13.85,14.8,"trim"); s.box(-4.95,-4.15,0.2,0.4,14.35,14.55,"trim")  # copper cross
    s.box(-5.15,-3.95,-3.55,-3.05,9.4,11.0,"wall")    # louvered spire dormer, south (photo)
    R(s,((-5.15,-3.55),(-3.95,-3.55)),0.5,0.7,9.7,10.8,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1904 (1903 construction) one-story white wood-frame Gothic Revival church, weatherboard, shingled gable roof, two-story Gothic bell tower with round stained-glass windows south+wes')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"held-pending-independent-judge","footprintProblem":"none"}))
