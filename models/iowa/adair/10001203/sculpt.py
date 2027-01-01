#!/usr/bin/env python3
"""Adair County Democrat/Free Press Building, Greenfield (10001203). Evidence: nomination Sec.7 read (Text digitized, Photos not). 1903 two-story brick fronts north E.Iowa St, Warren Opera west across alley, Greenfield Hotel east party wall, 1.5 structural bays (west half entry/stair, east full bay), brick pilasters, corbelled parapet recessed panels, double side entry+single window above west, broad display storefront+second-floor triple window east, round arches small openings, parabolic main arch, dark purple arch brick vs red facade, stucco sidewalls, west sidewall 7 round-arch sash (4 ground+3 upper), flat roof, rear porch, twin rear tile additions 1941/1953 each 24x36ft. Match: index GERS 267e9160 named Greenfield Oil at NRHP point 41.3093 (north of square) rejected wrong-building; modelled in east portion of merged block footprint c1c2e5c0 (shared Warren/Hotel) too-big - coordinator merge. Origin=vertex-mean."""
FOOTPRINTS=[{'gersId': 'c1c2e5c0-d41c-4670-88b4-3a37bb79aae0', 'version': 2, 'outline': [[-94.4572693, 41.3049798], [-94.4575695, 41.304981], [-94.4575705, 41.3048537], [-94.4577021, 41.3048543], [-94.4577027, 41.3047808], [-94.4576201, 41.3047805], [-94.4576205, 41.3047349], [-94.4575646, 41.3047346], [-94.4575653, 41.3046553], [-94.4573226, 41.3046543], [-94.4573215, 41.3048002], [-94.4572706, 41.3048], [-94.4572693, 41.3049798]]}]
import math, sys
from pathlib import Path
REF="10001203"; NAME="Adair County Democrat--Adair County Free Press Building"; GERS="c1c2e5c0-d41c-4670-88b4-3a37bb79aae0"
ANG=0; EAVE=7.8; TOTAL=8.6
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.2, 0.25, 1]; TEXTURE="brick"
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
    s.walls(9,18,6,19.8,0,7.8)  # 1903 main block, north front y=19.8
    s.band(9,18,6,19.8,7.8,8.35,mat="wall",off=0.14)
    s.roof_shed_v(9.2,17.8,6.2,19.6,7.95,8.2,over=0.05)
    s.walls(9.5,17.5,-5,6,0,3.3,mat="trim")  # 1941 rear tile addition, subordinate
    s.roof_shed_v(9.5,17.5,-5,6,3.3,3.55,over=0.15)
    s.walls(9.5,17.5,-14,-5,0,3.15,mat="trim")  # 1953 garage addition, subordinate
    s.roof_shed_v(9.5,17.5,-14,-5,3.15,3.4,over=0.15)
    N=((9,19.8),(18,19.8)); W=((9,19.8),(9,6)); E=((18,6),(18,19.8))
    D(s,N,0.18,1.9,0.05,3.45); A(s,N,0.18,1.25,4.6,7.15)  # west half-bay entry + window above
    A(s,N,0.62,5.0,0.35,4.25)  # parabolic main arch, enlarged; dark arch band below
    _strips(s,N,0.62,5.5,4.05,4.45,"roof",0.12,n=8)  # dark-purple arch brick band
    S(s,N,0.62,4.4,0.45,3.55)  # broad display storefront inside arch
    for t in (0.47,0.62,0.77): A(s,N,t,1.15,4.65,7.2)  # triple upper window, larger
    for t in (0.15,0.38,0.62,0.85): A(s,W,t,1.0,1.1,3.6)
    for t in (0.28,0.52,0.76): A(s,W,t,1.0,4.7,7.1)
    for t in (0.3,0.6,0.85): R(s,E,t,1.0,4.7,6.9)
    WA=((9.5,6),(9.5,-5)); EA=((17.5,-5),(17.5,6)); So=((17.5,-14),(9.5,-14))
    for seg in (WA,EA):
        R(s,seg,0.3,1.8,1.2,2.9); R(s,seg,0.72,1.8,1.2,2.9)
    O(s,So,0.5,3.2,0.1,2.9)
    for u in (9,12,18): s.box(u-0.42,u+0.42,19.55,20.12,0,8.4,"wall")  # proud brick pilasters
    s.band(9,18,6,19.8,4.35,4.65,mat="trim",off=0.11)  # storey band separating facade bays
    # stucco sidewalls: pale wash panels west/east (nomination), brick front stays red
    for t in (0.2,0.45,0.7,0.9): A(s,E,t,1.0,1.2,3.7)  # east sidewall sash (stucco noted, not panelled: z-fight)
    for t in (0.3,0.55,0.8): A(s,E,t,1.0,4.8,7.1)
    for t in (0.15,0.38,0.62,0.85): A(s,W,t,1.0,1.1,3.6)  # re-assert west round-arch sash over stucco
    for t in (0.28,0.52,0.76): A(s,W,t,1.0,4.7,7.1)
    s.band(9,18,6,19.8,7.45,7.8,mat="trim",off=0.1)
    _strips(s,((9,19.8),(18,19.8)),0.62,5.2,7.85,8.25,"trim",0.12,n=5)  # recessed parapet panel
    s.band(9,18,6,19.8,0,0.5,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1903 two-story brick, 1.5-bay north facade, parabolic storefront arch, triple upper window, rear tile additions.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held","heldReason":"HELD pending independent re-judge of stage 5; merged block footprint too-big, east portion only, coordinator merge required"}))
