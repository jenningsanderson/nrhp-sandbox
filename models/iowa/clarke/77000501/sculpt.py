#!/usr/bin/env python3
"""Dickinson Webster House, 609 W. Jefferson St., Osceola (77000501).
Evidence: nomination Section 7 read, photos viewed where digitized (NPS cache-first, paced fetch, no 429). ca.1860 diminutive 16x26 ft frame house, 1.5 stories, steep gable roof, porch across south front (4 round unfluted columns, Roman capitals, shed roof, gable-end ventilation door above), smaller east porch (2 square columns), one-story rear summer-kitchen ell with lower gable, stone foundation, symmetrical south/east facades with central doors (sidelights, 4-light transoms) between 6/6 sash, two brick ridge chimneys, scalloped millwork with trefoil pendants at eaves/gables, pedimented lintels.
Match/footprint: REASSIGNED: index candidates around 41.03667,-93.76755 rejected - that point is ~640 m NE of 609 W Jefferson (41.03389,-93.77417). 16aeb303 (9.3x12.0 m, isolated) there converges on main block + south/east porches + rear ell, inflated by ML outline. Coordinator must update index GERS. footprintProblem too-big.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '16aeb303-7ff2-43c0-b312-e531c5c548f2', 'version': 4, 'outline': [[-93.7740603, 41.0338951], [-93.7741501, 41.0338968], [-93.7741536, 41.0337907], [-93.7740451, 41.0337886], [-93.7740426, 41.0338624], [-93.7740614, 41.0338628], [-93.7740603, 41.0338951]]},
]
import math, sys
from pathlib import Path
REF="77000501"; NAME="Dickinson Webster House"; GERS="16aeb303-7ff2-43c0-b312-e531c5c548f2"
ANG=0; EAVE=3.5; TOTAL=6.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-93.77408551666667, 41.0338494)
WKB="01030000000100000007000000726836348a7157c051ffb4ac568444407d6cdcac8b7157c033b8f7ba568444402a858abb8b7157c058b4ef4053844440428875f4897157c023fd512f538444407e2df9e9897157c03348669a558444402486d3388a7157c08746c19d55844440726836348a7157c051ffb4ac56844440"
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

    s.walls(-4.6,0.4,-4.0,3.9,0,3.5)                    # main block 5.0 x 7.9 m (16x26 ft)
    s.roof_gable(-4.6,0.4,-4.0,3.9,3.5,6.4,axis="v",over=0.4)  # steep gable, ends S/N
    s.walls(-3.7,-0.3,3.9,6.1,0,2.9)                    # rear summer-kitchen ell
    s.roof_gable(-3.7,-0.3,3.9,6.1,2.9,4.5,axis="v",over=0.3)
    # south front porch, shed roof on 4 round columns
    s.box(-4.9,0.7,-6.3,-4.0,0,0.45,"trim")
    s.roof_shed_v(-4.9,0.7,-6.3,-4.0,2.75,3.35,over=0.15)
    for x in (-4.45,-2.85,-1.25,0.25): s.column(x,-6.0,0.45,2.8,r=0.13)
    # east side porch, 2 square columns
    s.box(0.4,2.9,-2.2,1.4,0,0.45,"trim")
    s.roof_shed_u(0.4,2.9,-2.2,1.4,3.3,2.75,over=0.15)
    for y in (-1.9,1.1): s.box(2.45,2.75,y-0.15,y+0.15,0.45,2.8,"trim")

    S=((-4.6,-4.0),(0.4,-4.0)); E=((0.4,-4.0),(0.4,3.9)); W=((-4.6,3.9),(-4.6,-4.0)); N=((0.4,3.9),(-4.6,3.9))
    D(s,S,0.5,1.15,0.45,2.65)
    R(s,S,0.36,0.32,0.8,2.5); R(s,S,0.64,0.32,0.8,2.5)   # sidelights
    R(s,S,0.14,0.9,1.0,2.6); R(s,S,0.86,0.9,1.0,2.6)
    D(s,S,0.5,0.85,4.15,5.55,transom=False)              # gable-end ventilation door
    D(s,E,0.42,1.1,0.45,2.65)
    R(s,E,0.14,0.9,1.0,2.6); R(s,E,0.72,0.9,1.0,2.6)
    for t in (0.25,0.55,0.85): R(s,W,t,0.9,1.0,2.6)
    R(s,N,0.5,0.9,3.9,5.2)
    R(s,((-3.7,6.1),(-0.3,6.1)),0.5,0.9,0.9,2.3)
    R(s,((-0.3,3.9),(-0.3,6.1)),0.5,0.9,0.9,2.3)
    s.steps(S,0.5,w=1.8,top=0.45,n=3); s.steps(E,0.42,w=1.6,top=0.45,n=3)

    s.band(-4.6,0.4,-4.0,3.9,0,0.5,mat="roof",off=0.08)  # stone foundation
    s.chimney(-2.1,1.8,5.6,7.1,w=0.65,mat="wall"); s.chimney(-2.1,-1.8,5.6,7.1,w=0.65,mat="wall")
    for seg in (((-4.6,-4.0),(0.4,-4.0)),((0.4,-4.0),(0.4,3.9)),((-4.6,3.9),(-4.6,-4.0))):
        for i in range(7): s.seg(seg[0],seg[1],0.75+i*0.42,0.80+i*0.42,"roof",0.02)  # clapboard lines
    for i in range(9):  # scalloped barge trim, south gable
        t=i/8; x=-4.85+5.5*t; h=3.55+2.75*(1-abs(2*t-1))
        s.box(x-0.09,x+0.09,-4.48,-4.38,h-0.28,h,"trim")
    s.rail(((-4.7,-6.05),(-3.1,-6.05)),0.45,1.3,n=6); s.rail(((-1.1,-6.05),(0.5,-6.05)),0.45,1.3,n=6)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5 stories, steep gable roof to 6.4 m, south and east porches, rear ell.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"held-pending-judge","heldReason":"stage-3 candidate HELD pending independent judge; footprint_problem too-big (see README); anchor unverified"}))
