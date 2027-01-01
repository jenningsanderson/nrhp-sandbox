#!/usr/bin/env python3
"""Fillmore Block, Dows (98001323). Evidence: nomination Sec.7 + Photos viewed. 1894-95 two-story 44x80ft brick/terra-cotta Romanesque, limestone foundation, 13ft ceilings both floors, flat roof slight pitch rear, north front two 10x10ft divided storefronts, central arched stone/brick/terra-cotta entrance to double store + stair, six 5x10ft north upper windows, 13 upper windows E/S/W 8x4ft, south 4 windows+2 doors ground, east 2 doors+display. Centre parapet removed 1920s, finials lowered symmetrical. Photo1 north front pilasters/finials/name panel; photo2 long side boarded upper. Footprint named Fillmore Block 11.9x24.2m vs 13.4x24.4m nomination: too-small width. Origin=vertex-mean."""
FOOTPRINTS=[{'gersId': '7220d2a0-4c1c-4510-a12e-0423611fd699', 'version': 1, 'outline': [[-93.5000427, 42.6564529], [-93.500111, 42.6564528], [-93.50011, 42.6562343], [-93.4999651, 42.6562346], [-93.4999661, 42.6564531], [-93.5000427, 42.6564529]]}]
import math, sys
from pathlib import Path
REF="98001323"; NAME="Fillmore Block"; GERS="7220d2a0-4c1c-4510-a12e-0423611fd699"
ANG=0; EAVE=8.6; TOTAL=9.6
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-93.500039, 42.6563655)
WKB="01030000000100000006000000a0c618b3006057c0a36e0ca606544540ac5791d1016057c00eaf35a506544540c4995fcd016057c0b9814c7cff5345400c699e6dff5f57c077c0d07eff534540f426d071ff5f57c0cdedb9a706544540a0c618b3006057c0a36e0ca606544540"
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
    s.walls(-6,6,-14.5,9.7,0,8.6)
    s.band(-6,6,-14.5,9.7,8.6,9.15,mat="wall",off=0.14)
    s.roof_shed_v(-5.8,5.8,-14.3,9.5,8.75,9.0,over=0.05)
    for u in (-6,-2,2,6): s.box(u-0.45,u+0.45,9.55,10.05,0,9.6,"wall")  # front pilasters+finials
    N=((-6,9.7),(6,9.7)); E=((6,-14.5),(6,9.7)); W=((-6,9.7),(-6,-14.5)); So=((6,-14.5),(-6,-14.5))
    S(s,N,0.22,3.6,0.55,4.15); S(s,N,0.78,3.6,0.55,4.15)  # two 10ft divided storefronts
    for u in (-4.9,-3.36,-1.8,1.8,3.36,4.9): s.box(u-0.09,u+0.09,9.7,9.92,0.45,4.2,"trim")  # storefront piers/mullions
    _strips(s,N,0.22,3.6,0.1,0.55,"trim",0.1,n=6); _strips(s,N,0.78,3.6,0.1,0.55,"trim",0.1,n=6)  # bulkheads
    A(s,N,0.5,2.5,0.05,4.45)  # central arched entrance, enlarged to read
    D(s,N,0.5,1.7,0.05,3.2)
    for t in (0.12,0.27,0.42,0.58,0.73,0.88): O(s,N,t,1.3,5.0,8.15)  # six boarded 5x10ft upper windows (photo)
    for seg in (E,W):
        for t in (0.14,0.32,0.5,0.68,0.86): O(s,seg,t,1.15,5.2,7.9)  # boarded long-side upper windows (photo 2)
        for t in (0.25,0.55,0.85): R(s,seg,t,1.1,1.2,3.9)
    for t in (0.2,0.4,0.6,0.8): O(s,So,t,1.15,5.2,7.9)
    D(s,So,0.3,1.2,0.1,3.4); D(s,So,0.7,1.2,0.1,3.4); D(s,E,0.08,1.2,0.1,3.4)
    s.band(-6,6,-14.5,9.7,4.45,4.75,mat="trim",off=0.09)
    s.band(-6,6,-14.5,9.7,8.25,8.6,mat="trim",off=0.1)
    s.band(-6,6,-14.5,9.7,0,0.6,mat="trim",off=0.07)
    _strips(s,((-6,9.7),(6,9.7)),0.5,5.2,8.6,9.4,"trim",0.16,n=5)  # raised FILLMORE BLOCK name panel
    for i in range(13): _strips(s,((-6,9.7),(6,9.7)),0.5+(i-6)*0.028,0.16,8.82,9.18,"roof",0.2,n=1)  # letter ticks
    s.band(-6,6,-14.5,9.7,7.95,8.25,mat="trim",off=0.13)  # terra-cotta corbel band under parapet
    for u in (-6,-2,2,6): s.box(u-0.3,u+0.3,9.7,10.1,9.6,9.95,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story 44x80ft brick, flat roof, north front central arched entry, two storefronts, six upper windows.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"HELD pending independent re-judge of stage 5; footprint 11.9m wide vs 44ft/13.4m nomination (too-small)"}))
