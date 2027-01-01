#!/usr/bin/env python3
"""Tastee-Freez Drive In and Dairy Store, Greenfield (100011921). Evidence: NPS Text/Photos NOT digitized (npgallery returns placeholder, paced fetch 2026-12-31); listed 2025-06-16, opened 1961 as Tastee-Freez, now Tiger Drive-In, appearance largely unchanged, only known Iowa larger-store design with kitchen, neon sign (published accounts). Footprint 12.4x12.5m h3.54 one-story square. Model: flat-roof drive-in, broad regular glass storefront north/west, service windows, sign band + pylon, canopy - labelled inferred where nomination unavailable. Match assumptive 18.8m from NRHP point: unsure-match. Origin=vertex-mean."""
FOOTPRINTS=[{'gersId': '3ee979b3-096b-4a39-8d4e-455b6d35686c', 'version': 4, 'outline': [[-94.4521987, 41.3028978], [-94.4523434, 41.3029002], [-94.4523467, 41.3027894], [-94.452202, 41.302787], [-94.4521987, 41.3028978]]}]
import math, sys
from pathlib import Path
REF="100011921"; NAME="Tastee-Freez Drive In and Dairy Store"; GERS="3ee979b3-096b-4a39-8d4e-455b6d35686c"
ANG=3; EAVE=3.5; TOTAL=5.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.55, 0.2, 0.16, 1]; ACCENT=[0.2, 0.35, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-94.4522727, 41.3028436)
WKB="01030000000100000005000000ccf2d0d2f09c57c0e283e85ac5a64440ef63bb31f39c57c0d7790a6fc5a6444007bd923ff39c57c0a94995cdc1a64440e44ba8e0f09c57c0b55373b9c1a64440ccf2d0d2f09c57c0e283e85ac5a64440"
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
    s.walls(-6.2,6.2,-6.2,6.2,0,3.5)
    s.band(-6.2,6.2,-6.2,6.2,3.5,3.95,mat="roof",off=0.16)  # parapet/sign band
    s.roof_shed_v(-6,6,-6,6,3.95,4.05,over=0.05,mat="trim")
    s.box(-7.6,6.2,6.2,8.0,2.92,3.18,"trim")  # front canopy north
    s.box(-7.6,6.2,7.82,8.0,2.78,3.18,"roof")  # red canopy edge
    s.box(-8.0,-6.2,-6.2,6.2,2.92,3.18,"trim")  # canopy west
    s.box(-8.0,-7.82,-6.2,6.2,2.78,3.18,"roof")
    s.box(5.0,6.1,7.6,8.2,0,5.4,"roof")  # sign pylon NE (inferred)
    s.box(4.55,6.55,7.85,8.05,3.7,5.25,"trim")  # sign panel
    for i in range(7): s.box(4.75+i*0.24,4.9+i*0.24,8.05,8.12,4.25,4.75,"roof")  # letter ticks
    N=((-6.2,6.2),(6.2,6.2)); W=((-6.2,6.2),(-6.2,-6.2)); E=((6.2,-6.2),(6.2,6.2)); So=((6.2,-6.2),(-6.2,-6.2))
    # broad drive-in glass (inferred, labelled): near-full-width panes, thin piers only
    S(s,N,0.27,5.9,0.45,2.9); S(s,N,0.76,4.4,0.45,2.9); D(s,N,0.545,1.1,0.05,2.75)
    S(s,W,0.36,7.6,0.45,2.9); D(s,W,0.83,1.1,0.05,2.75)
    for u in (-6.0,-3.1,-0.2,2.9,5.9): s.box(u-0.07,u+0.07,6.2,6.42,0.4,2.95,"trim")
    for v in (-5.9,-2.2,1.5,4.6): s.box(-6.42,-6.2,v-0.07,v+0.07,0.4,2.95,"trim")
    _strips(s,N,0.5,11.6,0.05,0.45,"roof",0.1,n=10); _strips(s,W,0.45,9.5,0.05,0.45,"roof",0.1,n=8)  # bulkheads
    # service counters under glass north/west
    s.box(-5.6,5.6,6.35,6.85,0.95,1.08,"trim"); s.box(-6.85,-6.35,-5.4,4.2,0.95,1.08,"trim")
    for t in (0.3,0.6): R(s,E,t,1.4,1.2,2.6)
    R(s,So,0.35,1.4,1.2,2.6); D(s,So,0.75,1.1,0.1,2.7)
    _strips(s,((-6.2,6.2),(6.2,6.2)),0.5,9.0,3.55,3.9,"trim",0.14,n=8)  # sign lettering band (no text geometry)
    _strips(s,((-6.2,6.2),(-6.2,-6.2)),0.5,9.0,3.55,3.9,"trim",0.14,n=8)
    s.band(-6.2,6.2,-6.2,6.2,0,0.45,mat="roof",off=0.07)
    for u in (-6.5,-2,2.5,6.0): s.column(u,7.7,0,2.95,r=0.09)
    for v in (-5,0,5): s.column(-7.7,v,0,2.95,r=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1961 larger-store Tastee-Freez, one story flat roof, broad glass storefront, sign band/pylon, canopy.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"HELD pending independent re-judge of stage 5; NPS nomination not digitized, storefront/sign/canopy inferred, unsure-match"}))
