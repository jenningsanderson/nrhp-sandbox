#!/usr/bin/env python3
"""Quasdorf Blacksmith & Wagon Shop, Dows (93001545). Evidence: nomination Sec.7 + Photos viewed. 1899 two-story rectangular brick, foot-thick walls, rubblestone foundation, flat roof raised stepped parapet, front south, polychromatic brick, rusticated limestone pier caps/lintels/lugsills, rounded windows/doors in arched brick surrounds, decorative brick cornice, 9-over-9 sash, 29 windows, south two overhead doors retained in restoration. Photo1 south: white ground floor, 2 overhead doors, 4 upper windows, dentil cornice. Photo2 side: 4 bays x2 arched. Match: REASSIGNED index 293ede10 (4.1x6.6m shed) rejected; a6030e9a 10.1x13.3m h6.36 fits 2-story shop - coordinator update index. Origin=vertex-mean."""
FOOTPRINTS=[{'gersId': 'a6030e9a-ef3b-4978-a4da-2202201bc212', 'version': 4, 'outline': [[-93.4997322, 42.657188], [-93.4997289, 42.6570697], [-93.4996083, 42.6570715], [-93.4996116, 42.6571898], [-93.4997322, 42.657188]]}]
import math, sys
from pathlib import Path
REF="93001545"; NAME="Quasdorf Blacksmith and Wagon Shop"; GERS="a6030e9a-ef3b-4978-a4da-2202201bc212"
ANG=-2; EAVE=7.4; TOTAL=8.1
WALL=[0.5, 0.3, 0.22, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-93.4996702, 42.6571297)
WKB="0103000000010000000500000085f0c39cfb5f57c06da983bc1e5445406d97ec8efb5f57c0a55824dc1a544540da531795f95f57c01cd13deb1a544540f1aceea2f95f57c0e4219dcb1e54454085f0c39cfb5f57c06da983bc1e544540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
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
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.55
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)
def S(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.18,h0-0.05,h1+0.1,"trim",0.06,n=6)
    _strips(s,seg,t,w,h0,h1,"accent",0.085,n=6)
    for f in (0.25,0.5,0.75):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
        _strips(s,seg,t+(f-0.5)*w/L,0.08,h0,h1,"trim",0.11,n=1)
def O(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.2,h0-0.04,h1+0.08,"trim",0.06,n=6)
    _strips(s,seg,t,w,h0,h1,"trim",0.085,n=6)
    for i in range(1,5):
        h=h0+(h1-h0)*i/5; _strips(s,seg,t,w,h,h+0.07,"roof",0.11,n=6)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    s.walls(-5,5,-6.6,6.6,0,7.4)
    s.band(-5,5,-6.6,6.6,7.4,7.85,mat="wall",off=0.14)  # raised parapet
    s.box(-3.2,3.2,-6.8,-6.55,7.85,8.1,"wall")  # stepped centre parapet, south
    s.roof_shed_v(-4.8,4.8,-6.4,6.4,7.55,7.45,over=0.05)
    So=((5,-6.6),(-5,-6.6)); E=((5,-6.6),(5,6.6)); W=((-5,6.6),(-5,-6.6)); N=((-5,6.6),(5,6.6))
    for t in (0.14,0.38,0.62,0.86): R(s,So,t,1.05,4.7,6.9)
    O(s,So,0.30,2.7,0.15,3.2); O(s,So,0.72,2.7,0.15,3.2)
    R(s,So,0.07,0.85,1.1,3.1); R(s,So,0.52,0.85,1.1,3.1); R(s,So,0.94,0.85,1.1,3.1)
    for seg in (E,W):
        for t in (0.15,0.38,0.62,0.85):
            A(s,seg,t,1.0,4.7,6.9); A(s,seg,t,1.0,1.0,3.2)
    for t in (0.25,0.5,0.75):
        A(s,N,t,1.0,4.7,6.9); A(s,N,t,1.0,1.0,3.2)
    # white-painted south ground floor (photo), cornice dentils, stone band
    _strips(s,((5,-6.6),(-5,-6.6)),0.5,10.0,0,3.75,"trim",0.035,n=8)
    s.band(-5,5,-6.6,6.6,7.05,7.4,mat="trim",off=0.09)
    s.band(-5,5,-6.6,6.6,0,0.5,mat="trim",off=0.07)
    for u in [x*0.8 for x in range(-6,7)]: s.box(u,u+0.35,-6.95,-6.6,6.65,7.05,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story brick, flat roof raised stepped parapet, south front two overhead doors, 9-over-9 sash.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"held","heldReason":"HELD same-agent second pass; REASSIGNED GERS 293ede10->a6030e9a on 2-story size evidence, coordinator index update required"}))
