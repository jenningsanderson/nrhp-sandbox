#!/usr/bin/env python3
"""Lewis Hotel, 231 W. Main St., Cherokee (97000963).
Evidence: nomination Section 7 read, photos viewed where digitized (NPS cache-first, paced fetch, no 429). 1898 three-story hotel, irregular trapezoidal plan, west facade stepping back in jogs, limestone lower story with quoins and projecting cornice, light brick upper stories with dark-red brick quoin-like corners/diamonds/Xs, wide wooden bracketed cornice, paired/tripled windows with limestone lintels, stone entrance hoods north (Main) and west (Fourth, stained glass The Lewis), east-third commercial storefront, SW dining/commercial entrance.
Match/footprint: Index GERS 1a6166a4 confirmed: Overture name Lewis Hotel, point-in-footprint, stepped west outline matches nomination plan exactly. footprintProblem none.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1a6166a4-7d77-4d60-b952-76118b473c06', 'version': 1, 'outline': [[-95.5530553, 42.7494024], [-95.5530597, 42.749319], [-95.5526901, 42.7493084], [-95.5526751, 42.7495914], [-95.5529227, 42.7495985], [-95.5529273, 42.7495131], [-95.5529809, 42.7495146], [-95.5529832, 42.7494729], [-95.5530119, 42.7494737], [-95.5530158, 42.7494013], [-95.5530553, 42.7494024]]},
]
import math, sys
from pathlib import Path
REF="97000963"; NAME="Lewis Hotel"; GERS="1a6166a4-7d77-4d60-b952-76118b473c06"
ANG=0; EAVE=12.2; TOTAL=12.9
WALL=[0.72, 0.55, 0.42, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.42, 0.16, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-95.5529322, 42.74945953)
WKB="0103000000010000000b00000049980e4265e357c09fc5f76aec5f4540140f835465e357c0bea25bafe95f4540ac144c465fe357c01d4f7056e95f454011f461075fe357c0722e6a9cf25f4540d36de41563e357c0b950f9d7f25f454032a42f2963e357c03836960bf05f45400234000a64e357c0f06f2b18f05f454032cfa51364e357c0805e5dbaee5f45402033068c64e357c0275b13c1ee5f4540f6ca619c64e357c03a8abd61ec5f454049980e4265e357c09fc5f76aec5f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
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
def D(s,seg,t,w,h0,h1,transom=True):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    if transom: R(s,seg,t,w,h1+0.14,h1+0.58)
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

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    poly=[(-10.06,-6.32),(-10.42,-15.53),(19.79,-16.71),(21.02,14.58),(0.78,15.36),(0.4,5.92),(-3.98,6.09),(-4.17,1.48),(-6.52,1.57),(-6.83,-6.44)]
    s.prism(poly,0,4.2,mat="trim")          # limestone ground story
    s.prism(poly,4.2,12.2,mat="wall",cap="roof")  # two brick upper stories, flat roof

    N=((21.02,14.58),(0.78,15.36)); E=((19.79,-16.71),(21.02,14.58)); S=((-10.42,-15.53),(19.79,-16.71))
    W1=((-6.83,-6.44),(-10.06,-6.32)); W2=((-6.52,1.57),(-6.83,-6.44)); W3=((-4.17,1.48),(-6.52,1.57))
    W4=((-3.98,6.09),(-4.17,1.48)); W5=((0.4,5.92),(-3.98,6.09)); W6=((0.78,15.36),(0.4,5.92))
    # north (Main) facade: storefront east, entrance bay, paired/tripled upper windows
    for t in (0.10,0.20,0.30): R(s,N,t,1.7,0.5,3.4)
    D(s,N,0.52,1.6,0.15,3.3); R(s,N,0.72,1.2,0.9,3.3); R(s,N,0.90,1.2,0.9,3.3)
    for h0,h1 in ((5.1,7.7),(8.9,11.5)):
        for t in (0.08,0.16,0.24,0.38,0.46,0.60,0.68,0.82,0.90): R(s,N,t,0.95,h0,h1)
    # west stepped (Fourth St) facades, entrance in second setback
    D(s,W2,0.5,1.7,0.15,3.2)
    for h0,h1 in ((4.9,7.3),(8.7,11.3)):
        R(s,W2,0.30,0.9,h0,h1); R(s,W2,0.5,0.9,h0,h1); R(s,W2,0.70,0.9,h0,h1)
    for seg in (W4,W6):
        R(s,seg,0.5,1.1,0.9,3.3)
        for h0,h1 in ((5.1,7.7),(8.9,11.5)): R(s,seg,0.32,0.9,h0,h1); R(s,seg,0.68,0.9,h0,h1)
    R(s,W1,0.5,1.1,0.9,3.3); R(s,W3,0.5,0.9,5.1,7.7); R(s,W5,0.5,0.9,8.9,11.5)
    # SW commercial entrance + store windows; south and east upper windows
    D(s,S,0.07,1.4,0.15,3.2); R(s,S,0.17,1.8,0.7,3.2)
    for h0,h1 in ((5.1,7.7),(8.9,11.5)):
        for t in (0.15,0.32,0.5,0.68,0.85): R(s,S,t,0.95,h0,h1)
        for t in (0.2,0.42,0.64,0.86): R(s,E,t,0.95,h0,h1)
    for t in (0.3,0.55,0.8): R(s,E,t,1.2,0.9,3.3)

    poly=[(-10.06,-6.32),(-10.42,-15.53),(19.79,-16.71),(21.02,14.58),(0.78,15.36),(0.4,5.92),(-3.98,6.09),(-4.17,1.48),(-6.52,1.57),(-6.83,-6.44)]
    for i in range(len(poly)):  # stone cornice over ground story + wide bracketed top cornice
        a,b=poly[i],poly[(i+1)%len(poly)]
        s.seg(a,b,4.0,4.35,"trim",0.14); s.seg(a,b,11.9,12.55,"roof",0.22)
        s.brackets((a,b),11.9,n=max(2,int(math.dist(a,b)/1.6)))
    for (x,y) in poly:  # quoins: stone below, dark-red brick above
        s.box(x-0.32,x+0.32,y-0.32,y+0.32,0,4.2,"trim")
        s.box(x-0.26,x+0.26,y-0.26,y+0.26,4.2,11.9,"accent")
    N=((21.02,14.58),(0.78,15.36)); W2=((-6.52,1.57),(-6.83,-6.44))
    s.box(8.6,11.4,15.0,16.1,3.45,3.8,"trim")       # Main St stone entrance hood
    s.box(-7.9,-6.6,-3.9,-0.9,3.35,3.7,"trim")      # Fourth St entrance hood
    _strips(s,W2,0.5,2.2,3.75,4.35,"accent",0.12,n=5)  # stained glass The Lewis
    for t in (0.42,0.5,0.58): _strips(s,N,t,0.55,8.15,8.65,"accent",0.1,n=1)  # diamond frieze
    for t in (0.35,0.65): _strips(s,W2,t,0.6,11.25,11.8,"accent",0.1,n=1)     # dark brick Xs panel
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three stories: limestone ground floor, two light-brick upper floors, wide bracketed cornice to 12.9 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"held-pending-judge","heldReason":"stage-3 candidate HELD pending independent judge; footprint_problem none (see README); anchor unverified"}))
