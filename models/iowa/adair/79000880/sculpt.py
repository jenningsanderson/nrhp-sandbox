#!/usr/bin/env python3
"""Warren Opera House Block and Hetherington Block, Greenfield (79000880). Evidence: nomination description + Photos viewed. 1896 two commercial blocks common entrance/stair, Opera larger north, Hetherington smaller south, both 2.5 stories full basement solid brick, large plate-glass ground + recessed entrances, tripartite facades slight centre frontispieces, rock-faced stone beltcourse over 2nd windows, lunette overpanels, small square windows/blind panels, parapet caps finials, Opera triangular pediment 'opera house' stone letters, Hetherington stone triangle, north round-arch windows, corner turret pressed metal decorative spandrels blind oculi copper dome finial. Opera store 80x44ft auditorium 82x44ft. Photo west elevation turret NW, awning. Footprint c1c2e5c0 merged 36x36m block incl Democrat/Hotel east: too-big, west portion modelled. Origin=vertex-mean."""
FOOTPRINTS=[{'gersId': 'c1c2e5c0-d41c-4670-88b4-3a37bb79aae0', 'version': 2, 'outline': [[-94.4572693, 41.3049798], [-94.4575695, 41.304981], [-94.4575705, 41.3048537], [-94.4577021, 41.3048543], [-94.4577027, 41.3047808], [-94.4576201, 41.3047805], [-94.4576205, 41.3047349], [-94.4575646, 41.3047346], [-94.4575653, 41.3046553], [-94.4573226, 41.3046543], [-94.4573215, 41.3048002], [-94.4572706, 41.3048], [-94.4572693, 41.3049798]]}]
import math, sys
from pathlib import Path
REF="79000880"; NAME="Warren Opera House Block and Hetherington Block"; GERS="c1c2e5c0-d41c-4670-88b4-3a37bb79aae0"
ANG=0; EAVE=9.6; TOTAL=14.2
WALL=[0.55, 0.31, 0.23, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.16, 0.2, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-94.4575083, 41.3048008)
WKB="0103000000010000000d000000bf3d74e6439d57c06678fd9309a744406a8995d1489d57c060730e9e09a744405247c7d5489d57c045c82f7205a74440e0b3bffd4a9d57c0c245387705a744409ef243004b9d57c07039a80e03a7444081dfd0a5499d57c0b1fa230c03a74440ab5e7ea7499d57c094b99e8d01a74440ab3308bd489d57c0d67a1a8b01a7444034d2f7bf489d57c0cb06e3f1fea6444030ae02c6449d57c0fb8a7fe9fea644407e9065c1449d57c03a6865b103a74440071be8eb439d57c010e9b7af03a74440bf3d74e6439d57c06678fd9309a74440"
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
    s.walls(-15,7,3,19.8,0,9.6)  # Opera House block north, west front
    s.walls(-13,7,-16,3,0,9.2)  # Hetherington block south
    s.band(-15,7,3,19.8,9.6,10.2,mat="wall",off=0.14); s.band(-13,7,-16,3,9.2,9.8,mat="wall",off=0.14)
    s.roof_shed_u(-14.8,6.8,3.2,19.6,10.1,9.85,over=0.05)
    s.roof_shed_u(-12.8,6.8,-15.8,2.8,9.7,9.45,over=0.05)
    s.cyl(-15,19.8,2.1,0,11.2,mat="wall",seg=12)  # NW corner turret
    # domed (not conical) turret cap: stacked shrinking cylinders = bell/dome profile
    for r,h0,h1 in ((2.35,11.2,11.75),(2.18,11.75,12.35),(1.82,12.35,12.95),(1.32,12.95,13.45),(0.72,13.45,13.85)):
        s.cyl(-15,19.8,r,h0,h1,mat="roof",seg=16)
    s.column(-15,19.8,13.85,14.2,r=0.12)  # finial
    WO=((-15,19.8),(-15,3)); WH=((-13,3),(-13,-16)); N=((-15,19.8),(7,19.8)); So=((7,-16),(-13,-16))
    for seg,ts in ((WO,(0.18,0.5,0.82)),(WH,(0.2,0.5,0.8))):
        for t in ts:
            S(s,seg,t,3.6,0.7,3.9)
            R(s,seg,t,1.2,5.2,8.3)
        D(s,seg,0.5,1.6,0.1,3.6)
    for t in (0.32,0.68):
        R(s,WO,t,0.95,5.2,8.3); R(s,WH,t,0.95,5.0,7.9)
    for t in (0.18,0.36,0.54,0.72,0.9): A(s,N,t,1.15,5.0,8.1)  # north round-arch windows
    for t in (0.18,0.36,0.54,0.72,0.9): R(s,N,t,1.5,0.7,3.9)  # north plate glass
    for t in (0.15,0.32,0.5,0.68,0.85): R(s,So,t,1.1,5.0,7.9)
    for t in (0.25,0.5,0.75): R(s,So,t,1.4,0.8,3.7)
    # east elevations (were blank): regular upper + ground windows both blocks
    EO=((7,3),(7,19.8)); EH=((7,-16),(7,3))
    for seg in (EO,EH):
        for t in (0.14,0.3,0.46,0.62,0.78,0.92): R(s,seg,t,1.05,5.1,8.1)
        for t in (0.2,0.42,0.64,0.86): R(s,seg,t,1.25,0.8,3.8)
    # lunette overpanels + blind oculi over west upper windows; turret oculi
    for seg,ts in ((WO,(0.18,0.32,0.5,0.68,0.82)),(WH,(0.2,0.35,0.5,0.65,0.8))):
        for t in ts: A(s,seg,t,1.25,8.35,9.15)
    for h in (6.9,9.9): R(s,((-17.1,19.8),(-15,21.9)),0.5,0.7,h,h+0.7)  # blind oculi bands
    # turret windows, regular stacked
    for h in (1.2,5.2,8.6): R(s,((-17.1,19.8),(-15,21.9)),0.5,0.9,h,h+1.9)
    s.band(-15,7,3,19.8,8.45,8.85,mat="trim",off=0.1)  # stone beltcourse
    s.band(-13,7,-16,3,8.05,8.45,mat="trim",off=0.1)
    s.band(-15,7,3,19.8,4.25,4.55,mat="trim",off=0.09)
    s.band(-13,7,-16,3,4.25,4.55,mat="trim",off=0.09)
    # awnings west fronts (photo), pediments, parapet caps
    s.roof_shed_u(-17.4,-14.9,3.5,19.3,3.75,4.35,over=0.05)  # deeper awning over plate glass
    s.roof_shed_u(-15.4,-12.9,-15.5,2.5,3.75,4.35,over=0.05)
    s.pyramid(-15.2,11.4,0.5,2.6,10.2,11.45,mat="trim")  # OPERA HOUSE pediment, larger
    for i in range(9): s.box(-15.62,-15.45,9.5+i*0.46,9.78+i*0.46,10.45,10.8,"roof")  # stone letter ticks
    s.pyramid(-13.2,-6.5,0.5,1.8,9.8,10.7,mat="trim")
    for v in (3,11.4,19.8): s.box(-15.5,-14.7,v-0.35,v+0.35,10.2,10.75,"trim")
    for v in (-16,-6.5,3): s.box(-13.5,-12.7,v-0.35,v+0.35,9.8,10.3,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1896 two 2.5-story brick blocks, west fronts, tripartite frontispieces, NW corner turret copper dome finial.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"HELD pending independent re-judge of stage 5; merged block footprint too-big, west portion only"}))
