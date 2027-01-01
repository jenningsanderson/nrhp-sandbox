#!/usr/bin/env python3
"""Sexton Hotel, 203 E. Front St., Stuart (13000924). Evidence: Section 7 + embedded exterior photographs viewed (Photos PDF not digitized). L-shaped 2-storey Classical Revival: 1906-07 solid-brick south block along E. Front, 1893 frame north wing brick-veneered along N. Fremont extending 69 ft north, heavily decorated 2-storey canted SW corner entrance bay with temple surround/pediment/curved upper window, dark-red iron-spot patterned brick (yellow paint wearing), cast-stone water table/sills dark green, beltcourse/diamond header band/bead-and-reel, ornate pressed-metal cornice, south ground large irregular windows + secondary door, upper uniform double-hung, 1-storey kitchen wing inside L (vinyl/concrete block), north end concrete-block wall 4 windows, exposed sheathing upper east north wing.
Match/footprint: see README (footprintProblem recorded there, never unchecked).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[{'gersId': 'e845638d-d5b8-47bc-b116-a67b52ac60f5', 'version': 1, 'outline': [[-94.317182, 41.505749], [-94.317318, 41.505749], [-94.317318, 41.505685], [-94.317182, 41.505685], [-94.317182, 41.505749]]}, {'gersId': '2bee35c8-ab65-4ea7-b8d9-1a74f63e9647', 'version': 2, 'outline': [[-94.317316, 41.505938], [-94.317316, 41.50585], [-94.317195, 41.50585], [-94.317195, 41.505938], [-94.317316, 41.505938]]}]
import math, sys
from pathlib import Path
REF='13000924'; NAME='Sexton Hotel'; GERS='e845638d-d5b8-47bc-b116-a67b52ac60f5'
EAVE=7.9; TOTAL=8.6
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE='brick'
ANCHOR=(-94.31725, 41.505717)
WKB='010300000001000000050000005038bbb54c9457c00b7e1b62bcc04440a81b28f04e9457c00b7e1b62bcc04440a81b28f04e9457c0f4893c49bac044405038bbb54c9457c0f4893c49bac044405038bbb54c9457c00b7e1b62bcc04440'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def _sculptor(): return UVSculptor(PTS,T,_th,gable_panel_step=1.2)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.8
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.8
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def massing(s):
    # south block with canted SW corner (prism), x -5.7..15.3, y -3.5..7.5
    s.prism([(-3.9,-3.5),(15.3,-3.5),(15.3,7.5),(-5.7,7.5),(-5.7,-1.7)],0,7.9,mat="wall")
    s.walls(-5.7,4.3,7.5,24.0,0,7.9)                      # north wing to 2bee fragment north end
    s.band(-5.7,15.3,-3.5,7.5,7.72,8.3,mat="trim",off=0.3)   # deep pressed-metal cornice (stage 5)
    s.band(-5.7,4.3,7.5,24.0,7.72,8.3,mat="trim",off=0.3)
    # flat roofs behind cornice: explicit flat caps, no hip/fan slope (stage 5)
    s.prism([(-3.9,-3.5),(15.3,-3.5),(15.3,7.5),(-5.7,7.5),(-5.7,-1.7)],8.18,8.32,mat="roof",cap="roof")
    s.prism([(-5.7,7.5),(4.3,7.5),(4.3,24.0),(-5.7,24.0)],8.18,8.32,mat="roof",cap="roof")
    s.walls(4.3,9.6,9.0,16.5,0,3.4,mat="trim")            # 1-storey kitchen wing inside L
    s.roof_hip(4.3,9.6,9.0,16.5,3.4,4.3,1.6,over=0.2)     # flattened hip
    s.box(-4.6,-2.6,-4.6,-2.6,0,0.45,"trim")              # rounded entry steps approx
def openings(s):
    S=((-3.9,-3.5),(15.3,-3.5)); W=((-5.7,24.0),(-5.7,-1.7)); E=((15.3,-3.5),(15.3,7.5)); N=((4.3,24.0),(-5.7,24.0))
    C=((-5.7,-1.7),(-3.9,-3.5))                           # canted corner bay
    D(s,C,0.5,1.65,0.45,3.2); A(s,C,0.5,2.0,4.55,7.25)    # temple entry + curved upper window, focal scale (stage 5)
    R(s,S,0.08,2.2,0.9,3.6); D(s,S,0.24,1.2,0.3,3.2)     # lobby plate glass + secondary door
    for t,w in ((0.42,2.6),(0.60,1.0),(0.78,2.6),(0.93,1.0)): R(s,S,t,w,0.9,3.6)
    for t in (0.08,0.24,0.42,0.60,0.78,0.93): R(s,S,t,1.05,4.7,6.9)  # uniform upper sash
    for t in (0.06,0.14): R(s,W,t,1.4,0.9,3.8)
    for t in (0.30,0.45,0.62,0.80): R(s,W,t,1.0,0.9,3.9)  # taller north-wing windows
    for t in (0.06,0.14,0.30,0.45,0.62,0.80,0.93): R(s,W,t,0.95,4.7,7.1)
    for t in (0.25,0.5,0.75): R(s,E,t,1.05,4.7,6.9)       # east end upper three
    for t in (0.18,0.42,0.62,0.85): R(s,N,t,1.0,4.4,6.6)  # north concrete-block wall
    for t in (0.3,0.7): R(s,N,t,1.0,1.0,3.2)
    R(s,((9.6,9.0),(9.6,16.5)),0.5,1.0,1.2,2.7)           # kitchen window
def refinement(s):
    s.band(-5.7,15.3,-3.5,7.5,0,0.7,mat="roof",off=0.09)  # scored concrete foundation/water table
    s.band(-5.7,4.3,7.5,24.0,0,0.7,mat="roof",off=0.09)
    for seg in (((-3.9,-3.5),(15.3,-3.5)),((-5.7,24.0),(-5.7,-1.7))):
        s.seg(seg[0],seg[1],7.15,7.45,"trim",0.08)        # beltcourse/bead-and-reel band
        for i in range(9):                                # diamond header ticks
            _strips(s,seg,(i+0.5)/9,0.35,7.5,7.85,"trim",0.09,n=1)
    # temple surround over canted entry: plinths, pilasters, entablature, pediment (stage 5)
    C=((-5.7,-1.7),(-3.9,-3.5))
    _strips(s,C,0.5,2.75,3.32,3.72,"trim",0.14,n=8)
    _strips(s,C,0.5,2.75,4.32,4.58,"trim",0.12,n=8)
    for t in (0.06,0.94):
        _strips(s,C,t,0.34,4.55,7.3,"trim",0.1,n=1)       # upper pilasters flanking curved window
    s.B.g.triangle("trim",P(s.T(-6.05,-1.35),3.72),P(s.T(-3.55,-3.85),3.72),P(s.T(-4.8,-2.6),4.72))
    s.column(-5.85,-1.45,0.45,3.72,r=0.33,mat="wall"); s.column(-3.75,-3.75,0.45,3.72,r=0.33,mat="wall")
    s.box(-6.25,-5.45,-1.85,-1.05,0.3,0.85,"trim"); s.box(-4.15,-3.35,-4.15,-3.35,0.3,0.85,"trim")  # cast-stone plinths
    # three-light divisions in large south ground windows (regular mullions, stage 5)
    S=((-3.9,-3.5),(15.3,-3.5))
    for t in (0.42,0.78):
        for dt in (-0.023,0.023): _strips(s,S,t+dt,0.09,0.9,3.6,"trim",0.13,n=1)
    _strips(s,((4.3,16.5),(4.3,24.0)),0.5,6.5,4.6,7.6,"roof",0.04,n=8)  # exposed sheathing, upper E north wing

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Sexton Hotel: eave 7.9 m, total 8.6 m; held pending re-judge (stage 5); footprint_problem too-small.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":'too-small'}))
