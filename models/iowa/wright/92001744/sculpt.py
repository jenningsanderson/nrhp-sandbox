#!/usr/bin/env python3
"""BCR&N Passenger Depot, Dows (92001744). Evidence: nomination Sec.7 + Photos viewed. 1896 one-story red brick rectangular main block, cross-hipped roof with gablets, lower single-story baggage wing north, large rounded brick arches, low predominant roof, eaves extend 4ft on 24 brackets on limestone blocks, limestone foundation, asphalt shingles (orig tin), chimneys removed to roofline, brick platform east. Photo1: steep hip main, lower baggage right, arched openings west. Match: REASSIGNED from index 301efaeb (axis-aligned 12.7x14.8m) to 83d51e0c (rotated 10.1x23.7m, long axis NNW parallel tracks, main+baggage) - coordinator must update index. Origin=footprint vertex-mean. No generator/textures."""
FOOTPRINTS=[{'gersId': '83d51e0c-ebb4-43d8-88d6-85f4a63298c4', 'version': 4, 'outline': [[-93.4996547, 42.6577531], [-93.4997726, 42.6577268], [-93.4996881, 42.6575217], [-93.4995702, 42.657548], [-93.4996547, 42.6577531]]}]
import math, sys
from pathlib import Path
REF="92001744"; NAME="Burlington, Cedar Rapids & Northern Passenger Depot--Dows"; GERS="83d51e0c-ebb4-43d8-88d6-85f4a63298c4"
ANG=17; EAVE=3.6; TOTAL=7.4
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.23, 0.2, 0.18, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-93.4996714, 42.6576374)
WKB="01030000000100000005000000bbf2b457fa5f57c0dbabea4031544540f61b3746fc5f57c0f3d94b6430544540d3eccbe3fa5f57c085f4caab2954454098c349f5f85f57c06dc669882a544540bbf2b457fa5f57c0dbabea4031544540"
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
    s.walls(-5,5,-11.8,2.5,0,3.6)
    s.roof_hip(-5,5,-11.8,2.5,3.6,7.4,3.2,over=1.15)
    s.walls(-4.3,4.3,2.5,11.8,0,2.9)  # baggage wing: narrower + lower than main, distinct mass
    s.roof_hip(-4.3,4.3,2.5,11.8,2.9,4.9,2.4,over=0.9)
    s.box(-5.05,5.05,2.35,2.65,3.45,3.75,"trim")  # step-flashing/valley break main|baggage
    s.box(5.2,7.6,-12.5,12.5,0,0.35,"wall")  # brick platform, track side east
    W=((-5,2.5),(-5,-11.8)); E=((5,-11.8),(5,2.5)); So=((-5,-11.8),(5,-11.8))
    WB=((-4.3,11.8),(-4.3,2.5)); EB=((4.3,2.5),(4.3,11.8)); NB=((-4.3,11.8),(4.3,11.8))
    for seg in (W,E):
        A(s,seg,0.18,1.3,0.9,3.1); D(s,seg,0.48,1.2,0.35,2.9); A(s,seg,0.78,1.5,0.9,3.1)
    A(s,So,0.5,1.4,0.9,3.1)
    for seg in (WB,EB):
        D(s,seg,0.35,1.6,0.35,2.8); A(s,seg,0.75,1.1,1.0,2.8)
    D(s,NB,0.5,1.8,0.35,2.8)
    # bracket ticks under wide eaves, limestone foundation band, gablet dormers
    s.band(-5,5,-11.8,2.5,0,0.55,mat="trim",off=0.07); s.band(-4.3,4.3,2.5,11.8,0,0.55,mat="trim",off=0.07)
    # slim dark brackets tucked under eave, between arches (not white blocks over openings)
    for v in (-10.6,-7.6,-4.6,-1.6,1.4):
        s.box(-5.65,-5.05,v,v+0.18,3.18,3.58,"roof"); s.box(5.05,5.65,v,v+0.18,3.18,3.58,"roof")
    for v in (4.2,7.2,10.2):
        s.box(-4.95,-4.35,v,v+0.18,2.55,2.88,"roof"); s.box(4.35,4.95,v,v+0.18,2.55,2.88,"roof")
    # flush gablets: triangular brick face in plane of eave wall + shallow roof cheeks
    # lying back on the hip slope (no protruding dormer box); small arched vent in face
    from manual_lib import P as _P
    for sgn in (-1,1):
        u=sgn*5.02; vc=-4.65
        s.B.g.triangle("wall",_P(s.T(u,vc-0.85),3.55),_P(s.T(u,vc+0.85),3.55),_P(s.T(u,vc),5.05))
        s.B.g.triangle("roof",_P(s.T(u,vc-0.95),3.6),_P(s.T(u,vc),5.15),_P(s.T(sgn*3.4,vc),5.9))
        s.B.g.triangle("roof",_P(s.T(u,vc),5.15),_P(s.T(u,vc+0.95),3.6),_P(s.T(sgn*3.4,vc),5.9))
        seg=((u,vc-0.85),(u,vc+0.85)) if sgn<0 else ((u,vc+0.85),(u,vc-0.85))
        A(s,seg,0.5,0.55,3.75,4.65)
    # chimneys removed to roofline per nomination: none modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story red brick, cross-hipped main roof with gablets, lower baggage wing north, 4ft bracketed eaves.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"HELD pending independent re-judge of stage 5; reassigned elongated footprint identity unverified, coordinator index update required"}))
