#!/usr/bin/env python3
"""Cowles House, 229 W. Cass St., Osceola (06001161).
Evidence: nomination Section 7 read, photos viewed where digitized (NPS cache-first, paced fetch, no 429). ca.1875 high-style Italianate, approx 46x62 ft two-story rosy-red brick, low hip roof, center cupola, gabled dormers east/west/south, shallow projecting wings east/west/north, south facade asymmetrical: double-door entry right under original porch (paired chamfered posts, scroll frieze, iron cresting), polygonal one-story bay left; rectangular bay on west wing; tall slender 2/2 windows, massive sheet-metal hoodmolds, heavy bracketed cornice, stone sills/water table, two brick chimneys with pots, blank hoodmold windows on east stair wall.
Match/footprint: REASSIGNED: index top e89cbf58 (11.6x9.5 m, 107 m2) rejected - far smaller than 46x62 ft (14.0x18.9 m) nomination plan and north of Cass; index point is ~180 m north of the house. ebc65fff (13.1x18.1 m, 211 m2, west bay notch) at 41.0325,-93.76917 converges on dimensions, south facade to Cass, NE corner of Cass/Jackson. Coordinator must update index GERS. footprintProblem none.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ebc65fff-130b-4f44-a96f-97c63ccd63cc', 'version': 2, 'outline': [[-93.7691447, 41.0323414], [-93.769144, 41.0322969], [-93.7690141, 41.032298], [-93.7690165, 41.0324606], [-93.7691479, 41.0324595], [-93.7691471, 41.0324029], [-93.7691698, 41.0324027], [-93.7691688, 41.0323412], [-93.7691447, 41.0323414]]},
]
import math, sys
from pathlib import Path
REF="06001161"; NAME="Cowles House"; GERS="ebc65fff-130b-4f44-a96f-97c63ccd63cc"
ANG=0; EAVE=7.6; TOTAL=11.4
WALL=[0.58, 0.28, 0.22, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.17, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-93.7691191125, 41.0323754)
WKB="010300000001000000090000001219b1aa397157c047a753c323844440897ac1a7397157c08fa1084e228444406d6aea86377157c0f4dc4257228444406765fb90377157c04bb43fab278444405f121db8397157c0e67805a2278444400c14c2b4397157c0d5e539c7258444408904f8133a7157c0ab668cc525844440a146c60f3a7157c01d28a6c1238444401219b1aa397157c047a753c323844440"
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

def H(s,seg,t,w,h0,h1):
    # stage-5: tall rectangular 2/2 sash, massive projecting sheet-metal
    # hoodmold cap + stone sill (regular strip-built rectangle, no arch)
    _strips(s,seg,t,w+0.3,h0-0.05,h1+0.1,"trim",0.055)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w+0.46,h1+0.08,h1+0.34,"trim",0.15)   # hoodmold cap
    _strips(s,seg,t,w+0.38,h0-0.16,h0-0.02,"trim",0.13)   # sill
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    s.walls(-2.35,8.7,-8.6,9.4,0,7.6)                 # main block 11.0 x 18.0 m
    s.walls(-4.25,-2.35,-3.8,3.0,0,7.6)               # west projecting wing + rectangular bay
    s.roof_hip(-4.25,8.7,-8.6,9.4,7.6,9.7,5.2,over=0.45)  # low-pitched hip
    bay=[(-1.6,-8.6),(2.2,-8.6),(1.7,-10.3),(-1.1,-10.3)]  # polygonal south bay, left
    s.prism(bay,0,3.7,mat="wall",cap="roof")
    s.box(-4.6,-2.0,-4.1,3.3,3.7,3.95,"roof")         # west bay roof deck/cresting line
    # stage-5: shallow east/north projecting wings massed as volumes
    s.walls(8.7,9.35,1.2,5.2,0,7.6); s.box(8.6,9.5,1.05,5.35,7.6,7.88,"roof")
    s.walls(-1.2,2.2,9.4,10.05,0,7.6); s.box(-1.35,2.35,9.3,10.2,7.6,7.88,"roof")
    # stage-5: windowed cupola drum + cornice + finial (was blank brick box)
    s.box(1.25,4.35,-1.15,1.95,9.35,9.62,"trim")
    s.walls(1.45,4.15,-0.95,1.75,9.62,10.55)
    for u,v in ((1.45,-0.95),(4.15,-0.95),(1.45,1.75),(4.15,1.75)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,9.62,10.55,"trim")
    s.band(1.45,4.15,-0.95,1.75,10.55,10.72,mat="trim",off=0.13)
    s.pyramid(2.8,0.4,1.55,1.55,10.72,11.4)
    s.cyl(2.8,0.4,0.09,11.4,11.62,mat="trim",seg=8); s.cone(2.8,0.4,0.16,11.62,11.82,mat="trim",seg=8)
    # front porch, entry right (east) on south facade
    s.box(4.6,8.6,-10.5,-8.6,0,0.55,"trim")
    s.box(4.5,8.7,-10.6,-8.5,3.55,3.85,"roof")
    for x in (4.9,6.1,7.3,8.3):   # stage-5: paired chamfered porch posts
        s.column(x-0.19,-10.25,0.55,3.55,r=0.115); s.column(x+0.19,-10.25,0.55,3.55,r=0.115)

    S=((-2.35,-8.6),(8.7,-8.6)); N=((8.7,9.4),(-2.35,9.4)); E=((8.7,-8.6),(8.7,9.4)); W=((-2.35,9.4),(-2.35,-8.6))
    WB=((-4.25,3.0),(-4.25,-3.8))
    D(s,S,0.78,1.7,0.55,3.15)
    for t in (0.72,0.84): H(s,S,t,0.85,4.5,6.9)       # paired above entry
    for t in (0.16,0.27): H(s,S,t,0.85,4.5,6.9)       # paired above bay
    bayS=((1.7,-10.3),(-1.1,-10.3)); H(s,bayS,0.5,1.0,1.1,3.2)
    H(s,((-1.6,-8.6),(-1.1,-10.3)),0.5,0.8,1.1,3.2); H(s,((2.2,-8.6),(1.7,-10.3)),0.5,0.8,1.1,3.2)
    # west elevation: single, bay pair, two singles; repeated above
    H(s,W,0.12,0.9,1.3,3.7); H(s,W,0.88,0.9,1.3,3.7)
    for t in (0.42,0.58): H(s,WB,t,0.85,1.3,3.7); H(s,WB,t,0.85,4.5,6.9)
    H(s,((-4.25,-3.8),(-2.35,-3.8)),0.5,0.85,1.3,3.7); H(s,((-2.35,3.0),(-4.25,3.0)),0.5,0.85,1.3,3.7)
    for t in (0.12,0.88): H(s,W,t,0.9,4.5,6.9)
    # east elevation incl. blank stair windows at south end
    D(s,E,0.92,1.05,0.3,2.9); EW=((9.35,1.2),(9.35,5.2)); H(s,EW,0.85,0.9,1.3,3.7); H(s,EW,0.25,0.7,1.7,3.3)
    for t in (0.40,0.48): H(s,E,t,0.85,1.3,3.7); H(s,E,t,0.85,4.5,6.9)
    for h0,h1 in ((1.3,3.7),(4.5,6.9)):
        _strips(s,E,0.10,1.05,h0-0.1,h1+0.15,"trim",0.06)   # blank window hood/sill
        _strips(s,E,0.10,1.31,h1+0.08,h1+0.34,"trim",0.15)  # projecting hoodmold cap
        _strips(s,E,0.10,0.85,h0,h1,"wall",0.085)
    H(s,EW,0.85,0.9,4.5,6.9); H(s,EW,0.25,0.85,4.5,6.9); H(s,E,0.92,0.9,4.5,6.9)
    NW=((2.2,10.05),(-1.2,10.05)); H(s,NW,0.80,0.9,1.3,3.7); H(s,NW,0.80,0.9,4.5,6.9); H(s,N,0.35,0.9,1.3,3.7); D(s,N,0.12,1.0,0.3,2.9)
    s.dormer(2.8,-6.4,"S",7.9,w=1.2,h=1.35,depth=1.6)
    s.dormer(6.9,0.4,"E",7.9,w=1.2,h=1.35,depth=1.6)
    s.dormer(-2.6,0.4,"W",7.9,w=1.2,h=1.35,depth=1.6)
    s.steps(S,0.78,w=2.2,top=0.55,n=3)
    for seg in (((1.45,-0.95),(4.15,-0.95)),((4.15,1.75),(1.45,1.75)),
                ((4.15,-0.95),(4.15,1.75)),((1.45,1.75),(1.45,-0.95))):
        A(s,seg,0.5,0.95,9.78,10.48)   # arched cupola windows, all four faces

    s.band(-4.25,8.7,-8.6,9.4,0,0.65,mat="trim",off=0.09)     # limestone water table
    s.band(-4.25,8.7,-8.6,9.4,7.15,7.6,mat="trim",off=0.16)  # sheet-metal bracketed cornice
    for seg in (((-4.25,-8.6),(8.7,-8.6)),((8.7,9.4),(-4.25,9.4)),((8.7,-8.6),(8.7,9.4)),((-4.25,9.4),(-4.25,-8.6))):
        s.brackets(seg,7.15,n=max(4,int(math.dist(seg[0],seg[1])/1.1)))
    s.chimney(2.8,5.6,8.6,10.6,w=0.85,mat="wall"); s.chimney(2.8,-5.2,8.6,10.6,w=0.85,mat="wall")
    for x in (4.9,6.1,7.3,8.3): s.box(x-0.2,x+0.2,-10.45,-10.05,0.55,0.95,"trim")  # porch post bases
    s.rail(((4.6,-10.25),(5.9,-10.25)),0.55,1.45,n=6); s.rail(((7.2,-10.25),(8.6,-10.25)),0.55,1.45,n=6)
    _strips(s,((4.5,-10.6),(8.7,-10.6)),0.5,4.0,3.18,3.52,"trim",0.1,n=8)  # scroll frieze band
    for i in range(8): s.box(4.72+i*0.52,4.98+i*0.52,-10.72,-10.62,3.26,3.44,"accent")  # scroll blocks
    s.box(4.55,8.65,-10.66,-10.58,4.18,4.26,"accent")  # cresting top rail
    for i in range(17): s.box(4.62+i*0.24,4.7+i*0.24,-10.64,-10.56,3.85,4.22,"accent")  # iron cresting
    for seg in (((-2.35,-8.6),(8.7,-8.6)),((8.7,-8.6),(8.7,9.4))):
        for i in range(5): s.seg(seg[0],seg[1],1.2+i*1.25,1.26+i*1.25,"roof",0.025)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two stories, low hip roof with cupola to 11.4 m, gabled dormers E/W/S.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix candidate HELD pending independent re-judge; footprint_problem none (see README); anchor unverified"}))
