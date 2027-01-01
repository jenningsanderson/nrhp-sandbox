#!/usr/bin/env python3
"""Adams County Jail, 1000 Benton Ave., Corning (91000119).
Evidence: nomination Section 7 + Photos viewed (NPS cache-first). 1877, 35x25 ft (10.7x7.6 m) rectangular, 2 stories+full basement, elongated hipped roof flat crest E-W, west facade left entry+window matched by 2 above, side walls 4 windows x 3 levels vertically aligned, yellowish cut/coursed limestone, S tie-rod bolts between floors, plain sills/lintels, Greek Revival hood molds on facade, 1877 date stone SW south wall, c.1919 porch on coursed concrete-block base, lost raised parapet (not modelled), in-wall + c.1955 brick external flues, rear concrete-block garage + frame addition. Photos: west porch front, south 4-bay side, east white rear addition.
Match/footprint: see README (footprintProblem evidence recorded there, never
left unchecked). Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '170193bd-7dcf-4afa-ab96-13c4ccf705b0', 'version': 4, 'outline': [[-94.7349178, 40.9920804], [-94.7349202, 40.9919954], [-94.7346923, 40.9919917], [-94.7346899, 40.9920767], [-94.7349178, 40.9920804]]},
]
import math, sys
from pathlib import Path
REF="91000119"; NAME="Adams County Jail"; GERS="170193bd-7dcf-4afa-ab96-13c4ccf705b0"
ANG=0; EAVE=7.2; TOTAL=8.7
WALL=[0.78, 0.72, 0.58, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.25, 0.32, 0.38, 1]; TEXTURE="stone"
ANCHOR=(-94.73480505,40.99203605)
WKB="01030000000100000005000000e40fabe408af57c05580947dfc7e4440de0abcee08af57c027648cb4f97e4440e047da3205af57c0a4b38295f97e4440e64cc92805af57c0d2cf8a5efc7e4440e40fabe408af57c05580947dfc7e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)


def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    # regular rectangle as vertical strips: no bowtie/X fan overdraw in render
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    # flush regular sash: plain trim frame, glass, meeting rail, centre stile
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    R(s,seg,t,w,h1+0.14,h1+0.58)  # transom
def A(s,seg,t,w,h0,h1):
    # segmental-arch sash: arched hoodmold behind regular strip glass + sill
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
    # main limestone block: west facade x=-7.6, depth east 10.7 m, width 7.6 m
    s.walls(-7.6,3.1,-3.8,3.8,0,7.2)
    s.roof_hip(-7.6,3.1,-3.8,3.8,7.2,8.7,3.9,over=0.35)  # low flat-crest hip
    # c.1919 front porch (west), enlarged, concrete-block base
    s.box(-9.9,-7.6,-3.8,3.8,0,0.9,"trim")
    s.roof_shed_u(-10.0,-7.5,-3.9,3.9,3.15,3.8,over=0.15)
    for v in (-3.5,-1.2,1.2,3.5): s.column(-9.6,v,0.9,3.2,r=0.14)
    s.rail(((-9.6,-3.5),(-9.6,-0.6)),0.9,1.8,n=8); s.rail(((-9.6,0.6),(-9.6,3.5)),0.9,1.8,n=8)
    # rear addition east: white frame upper over concrete-block garage level
    s.walls(3.1,9.5,-3.4,3.4,0,5.6,mat="trim")
    s.roof_hip(3.1,9.5,-3.4,3.4,5.6,6.4,2.4,over=0.25)
    s.chimney(-1,3.55,7.0,8.5,w=0.55,mat="wall"); s.chimney(-1,-3.55,7.0,8.5,w=0.55,mat="wall")
    W=((-7.6,3.8),(-7.6,-3.8)); S=((-7.6,-3.8),(3.1,-3.8)); N=((3.1,3.8),(-7.6,3.8)); E=((9.5,-3.4),(9.5,3.4))
    D(s,W,0.72,1.1,0.9,3.1); R(s,W,0.28,1.0,1.5,3.4)
    for t in (0.28,0.72): R(s,W,t,1.0,4.6,6.6)
    for seg in (S,N):  # 4 bays x 3 levels, vertically aligned regular sash
        for t in (0.14,0.38,0.62,0.86):
            R(s,seg,t,0.95,0.75,1.85); R(s,seg,t,0.95,2.0,3.9); R(s,seg,t,0.95,4.7,6.6)
    for t in (0.28,0.72): R(s,E,t,1.0,3.5,5.0)
    # wide panelled garage door, east rear face
    _strips(s,E,0.5,2.9,0.05,2.55,"trim",0.06,n=6)
    _strips(s,E,0.5,2.7,0.1,2.45,"roof",0.085,n=6)
    for h in (0.85,1.65): _strips(s,E,0.5,2.7,h,h+0.09,"trim",0.11,n=6)
    # white siding lines on rear addition
    for seg in (((3.1,-3.4),(9.5,-3.4)),((9.5,3.4),(3.1,3.4))):
        for i in range(6): s.seg(seg[0],seg[1],1.0+i*0.8,1.06+i*0.8,"roof",0.025)
    s.steps(W,0.72,w=2.0,top=0.9,n=3)
    # coursed limestone lines + tie-rod plates + date stone
    for seg in (((-7.6,-3.8),(3.1,-3.8)),((3.1,3.8),(-7.6,3.8)),((-7.6,3.8),(-7.6,-3.8))):
        for i in range(6): s.seg(seg[0],seg[1],1.1+i*1.05,1.17+i*1.05,"roof",0.03)
    for seg in (S,N):
        for t in (0.26,0.5,0.74,0.92): _strips(s,seg,t,0.3,4.15,4.45,"roof",0.1,n=1)
    s.band(-7.6,3.1,-3.8,3.8,0,0.7,mat="trim",off=0.08)
    s.box(-7.35,-6.45,-3.98,-3.8,5.85,6.55,"trim")  # 1877 date stone, SW south wall
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two stories + full basement, eave 7.2 m, low elongated hipped roof flat crest to 8.7 m; c.1919 west porch on concrete-block base, rear frame/garage addition lower.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix built, HELD pending independent re-judge; REASSIGNED from index top candidate 4e02a377 to 170193bd on dimension/axis evidence (see README footprintProblem) - coordinator must update index; anchor unverified"}))
