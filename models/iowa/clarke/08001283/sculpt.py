#!/usr/bin/env python3
"""Chicago, Burlington and Quincy Depot, 215 N. Main St., Osceola (08001283).
Evidence: nomination Section 7 read, photos viewed where digitized (NPS cache-first, paced fetch, no 429). 1907 single-story reddish-brown brick depot approx 113x32 ft, low hip roof broad eaves, limestone water table and two belt courses (sill and transom head), shallow rectangular bay center south and polygonal bay center north each 3x22 ft with shallow hip caps and triple windows, freight/baggage west (high short windows, double doors), waiting room east (triple windows north/south, east door flanked by double windows), transoms over doors and double/triple windows, single chimney over freight area, brick platform three sides. Photos PDF not digitized; text + elevations read.
Match/footprint: REASSIGNED: index top 72aa2b94 (8.4x10.6 m) and all index candidates rejected - index point is ~210 m north of the depot (41.0372,-93.7650, Main & E Clay). 639cd0fe named Osceola Amtrak, 35.4x11.6 m diagonal NE-SW, converges on 113x32 ft plus central bays and track diagonal. Coordinator must update index GERS. footprintProblem none.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '639cd0fe-ba30-4325-ba5f-7ad881892342', 'version': 2, 'outline': [[-93.7648913, 41.0372992], [-93.7652415, 41.0371211], [-93.7651637, 41.0370341], [-93.7648135, 41.0372122], [-93.7648913, 41.0372992]]},
]
import math, sys
from pathlib import Path
REF="08001283"; NAME="Chicago, Burlington and Quincy Depot"; GERS="639cd0fe-ba30-4325-ba5f-7ad881892342"
ANG=33.9; EAVE=4.6; TOTAL=6.5
WALL=[0.5, 0.27, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-93.7650275, 41.03716665)
WKB="01030000000100000005000000ad9fa3faf37057c05f155e38c6844440b0027cb7f97057c0eb3e5b62c084444087e52a71f87057c01c2b8c88bd844440848252b4f27057c090018f5ec3844440ad9fa3faf37057c05f155e38c6844440"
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

    # u along depot NE-SW (33.9 deg), v NW to tracks; 113 x 32 ft
    s.walls(-17.2,17.2,-4.9,4.9,0,4.6)
    s.roof_hip(-17.2,17.2,-4.9,4.9,4.6,6.5,5.0,over=0.65)  # low hip, broad eaves
    s.walls(-3.35,3.35,-5.85,-4.9,0,4.1)                    # rectangular south bay
    s.roof_hip(-3.35,3.35,-5.85,-4.9,4.1,4.75,1.6,over=0.3)
    nbay=[(-3.35,4.9),(3.35,4.9),(2.2,5.85),(-2.2,5.85)]    # polygonal north bay
    s.prism(nbay,0,4.1,mat="wall",cap="roof")
    s.box(-18.0,18.0,-6.6,6.6,0,0.22,"roof")                # brick platform

    S=((-17.2,-4.9),(17.2,-4.9)); N=((17.2,4.9),(-17.2,4.9)); E=((17.2,-4.9),(17.2,4.9)); W=((-17.2,4.9),(-17.2,-4.9))
    def triple(seg,t):
        L=math.dist(seg[0],seg[1])
        for dt in (-1.15/L,0,1.15/L): R(s,seg,t+dt,0.95,1.15,3.15)
        _strips(s,seg,t,3.3,3.3,3.75,"accent",0.085,n=6)  # transom band
    # south: 4 high windows + freight double door west, bay triple, triple, door, triple east
    for t in (0.06,0.13,0.28,0.35): R(s,S,t,0.9,2.3,3.5)
    D(s,S,0.205,1.9,0.2,3.1)
    triple(((-3.35,-5.85),(3.35,-5.85)),0.5)
    triple(S,0.68); D(s,S,0.80,1.15,0.2,3.1); triple(S,0.92)
    # north (track): waiting triples + door east, bay triple, freight doors/high windows west
    triple(N,0.08); D(s,N,0.20,1.15,0.2,3.1); triple(N,0.32)
    triple(((2.2,5.85),(-2.2,5.85)),0.5)
    for t in (0.66,0.73,0.93): R(s,N,t,0.9,2.3,3.5)
    D(s,N,0.82,1.9,0.2,3.1); D(s,N,0.975,1.5,0.2,3.1)
    # east waiting end: central door, double windows each side; west freight end
    D(s,E,0.5,1.15,0.2,3.1)
    for t in (0.16,0.27,0.73,0.84): R(s,E,t,0.9,1.15,3.15)
    D(s,W,0.72,1.05,0.2,3.0)
    for t in (0.25,0.45): R(s,W,t,0.9,2.3,3.5)

    s.band(-17.2,17.2,-4.9,4.9,0.35,0.62,mat="trim",off=0.1)    # limestone water table
    s.band(-17.2,17.2,-4.9,4.9,1.0,1.16,mat="trim",off=0.09)    # lower belt course / sill
    s.band(-17.2,17.2,-4.9,4.9,3.82,3.98,mat="trim",off=0.09)   # upper belt course
    s.chimney(-12.5,0,5.4,7.3,w=0.8,mat="wall")
    for seg in (((-17.2,-4.9),(17.2,-4.9)),((17.2,4.9),(-17.2,4.9))):
        for i in range(3): s.seg(seg[0],seg[1],1.7+i*0.75,1.75+i*0.75,"roof",0.025)
    _strips(s,((-17.2,-4.9),(17.2,-4.9)),0.5,4.6,4.05,4.5,"trim",0.1,n=8)  # OSCEOLA sign panel
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story, low hip roof broad eaves to 6.5 m, central bays both sides.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"held-pending-judge","heldReason":"stage-3 candidate HELD pending independent judge; footprint_problem none (see README); anchor unverified"}))
