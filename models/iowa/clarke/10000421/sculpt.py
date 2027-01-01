#!/usr/bin/env python3
"""Osceola Masonic Block, 101-103 S. Main St., Osceola (10000421).
Evidence: nomination Section 7 read, photos viewed where digitized (NPS cache-first, paced fetch, no 429). 1872 simplified Italianate three-story stucco-covered brick, 40 ft on Main (west) by 80 ft along Washington (north), limestone foundation/water table, flat roof, west facade two storefronts below two recessed panels of 3 round-arched windows per upper floor, pilasters, patterned frieze, corbelled cornice, central pediment with round-arched panel (compass and square), horseshoe terracotta hoodmolds, star anchor irons, north elevation 5 pilaster panels with window pattern 3-1-2-2-2 east-to-west, arched storefront + upper entry at east end north, east rear doors/fire escape/chimneys. Photos PDF not digitized; figures/photos in nomination text viewed.
Match/footprint: REASSIGNED: index top 5eed6931 Studio 201 (12.6x15.7 m) rejected - wrong orientation/size and index point ~205 m north of the Square. e203f85a named China Star (restaurant in the block), 25.0x14.0 m E-W at NE corner of Square, converges on 80x40 ft (24.4x12.2 m) with width inflated. Coordinator must update index GERS. footprintProblem too-big.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e203f85a-e348-449a-a519-22dd01b21d8b', 'version': 1, 'outline': [[-93.7655644, 41.0348095], [-93.7655658, 41.0346852], [-93.7653037, 41.0346836], [-93.7652696, 41.0346833], [-93.7652682, 41.0348077], [-93.7655644, 41.0348095]]},
]
import math, sys
from pathlib import Path
REF="10000421"; NAME="Osceola Masonic Block"; GERS="e203f85a-e348-449a-a519-22dd01b21d8b"
ANG=0; EAVE=11.6; TOTAL=12.6
WALL=[0.76, 0.68, 0.58, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.2, 0.26, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-93.76539434, 41.03473386)
WKB="01030000000100000006000000d73ed301ff7057c0890b40a374844440e97bb207ff7057c0ded38b907084444080c05ebcfa7057c091da1f8370844440df27582dfa7057c0d29b9b8070844440cdea7827fa7057c01293269474844440d73ed301ff7057c0890b40a374844440"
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
    # stage-5: horseshoe hoodmold drops below springline + keystone
    L2=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for dx in (-(w/2+0.1),w/2+0.1):
        _strips(s,seg,t+dx/L2,0.16,h0+0.35,spring+0.25,"trim",0.13,n=1)
    _strips(s,seg,t,0.2,h1-0.32,h1+0.16,"trim",0.14,n=1)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    # stage-5: south wall pulled in to 12.2 m (40 ft) within the footprint,
    # north wall kept on Washington; west facade now 12.2 m, centre y=2.2
    s.walls(-14.4,10.6,-3.9,8.3,0,11.6)                 # 25.0 x 12.2 m block
    s.box(-14.6,10.8,-4.1,8.5,11.6,11.95,"roof")        # flat roof / parapet cap
    # stage-5: stepped central pediment centred on the west facade
    s.box(-14.75,-14.35,0.15,4.25,11.6,12.35,"wall")
    s.box(-14.8,-14.32,0.55,3.85,12.35,12.6,"wall")
    s.box(-14.85,-14.3,1.15,3.25,12.6,12.85,"trim")

    W=((-14.4,8.3),(-14.4,-3.9)); N=((10.6,8.3),(-14.4,8.3)); E=((10.6,-3.9),(10.6,8.3)); S=((-14.4,-3.9),(10.6,-3.9))
    # west: two storefronts, 3+3 arched windows each upper floor
    for t in (0.25,0.75):
        D(s,W,t,1.6,0.2,3.2); R(s,W,t-0.13,1.7,0.6,3.2); R(s,W,t+0.13,1.7,0.6,3.2)
    for h0,h1 in ((4.7,7.5),(8.4,11.3)):
        for t in (0.13,0.25,0.37,0.63,0.75,0.87): A(s,W,t,0.95,h0,h1)
    # north: 3-1-2-2-2 east-to-west (t from east), arched storefront + upper entry east end
    for h0,h1 in ((4.7,7.5),(8.4,11.3)):
        for t in (0.06,0.12,0.18,0.32,0.48,0.56,0.68,0.76,0.88,0.96): A(s,N,t,0.95,h0,h1)
    D(s,N,0.10,1.7,0.35,3.3); R(s,N,0.035,1.2,0.7,3.3); R(s,N,0.175,1.2,0.7,3.3)
    D(s,N,0.27,1.6,0.35,3.5)
    for t in (0.48,0.62,0.80,0.93): R(s,N,t,1.15,0.7,3.3)
    # east rear: doors/windows + fire escape levels; south party wall blank
    for h0,h1 in ((0.3,2.9),(4.7,7.3),(8.4,11.0)):
        D(s,E,0.18,1.05,h0,h1); D(s,E,0.82,1.05,h0,h1)
    R(s,E,0.5,0.95,4.9,7.1)
    # stage-5: six invented south party-wall windows removed (undocumented)
    s.steps(N,0.10,w=2.4,top=0.35,n=2); s.steps(N,0.27,w=2.2,top=0.35,n=2)

    s.band(-14.4,10.6,-3.9,8.3,0,0.7,mat="trim",off=0.1)        # limestone water table
    s.band(-14.4,10.6,-3.9,8.3,10.95,11.6,mat="trim",off=0.18)  # corbelled cornice
    s.band(-14.4,10.6,-3.9,8.3,3.75,4.15,mat="trim",off=0.1)    # frieze over storefronts
    W=((-14.4,8.3),(-14.4,-3.9)); N=((10.6,8.3),(-14.4,8.3))
    # stage-5: terra-cotta quoins (alternating trim blocks) at west/north corners
    for cx,cy in ((-14.4,8.3),(-14.4,-3.9),(10.6,8.3)):
        for i in range(9):
            h=0.8+i*1.18; q=0.34 if i%2 else 0.25
            s.box(cx-q,cx+q,cy-q,cy+q,h,h+0.55,"trim")
    # stage-5: patterned frieze blocks under cornice, west + north
    for i in range(16): s.box(-14.62,-14.42,-3.55+i*0.74,-3.2+i*0.74,10.55,10.92,"accent")
    for i in range(32): s.box(-14.0+i*0.76,-13.65+i*0.76,8.32,8.52,10.55,10.92,"accent")
    for t in (0.02,0.5,0.98): _strips(s,W,t,0.55,4.15,10.95,"trim",0.09,n=1)      # west pilasters
    for t in (0.02,0.24,0.40,0.62,0.82,0.98): _strips(s,N,t,0.55,4.15,10.95,"trim",0.09,n=1)
    for t in (0.13,0.25,0.37,0.5,0.63,0.75,0.87): _strips(s,W,t,0.32,7.85,8.17,"accent",0.11,n=1)  # star anchors
    A(s,((-14.78,4.25),(-14.78,0.15)),0.5,1.35,11.72,12.5)     # round-arched pediment panel
    _strips(s,W,0.5,0.12,11.82,12.34,"trim",0.2,n=1)           # compass vertical
    _strips(s,W,0.5,0.85,12.02,12.14,"trim",0.2,n=1)           # square horizontal
    for x in (-10,-2,6): s.chimney(x,7.9,11.4,13.0,w=0.75,mat="wall")
    s.chimney(10.2,-3.3,11.4,13.0,w=0.75,mat="wall")
    for h in (4.5,8.2):  # east fire-escape platforms/rails
        s.box(10.6,11.7,-3.4,4.6,h,h+0.12,"roof"); s.rail(((11.65,-3.4),(11.65,4.6)),h+0.12,h+1.0,n=14)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three stories, flat roof sloping east, corbelled cornice and west pediment to 12.6 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix candidate HELD pending independent re-judge; footprint_problem too-big (see README); anchor unverified"}))
