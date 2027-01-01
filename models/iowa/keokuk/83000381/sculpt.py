#!/usr/bin/env python3
"""Sigourney Public Library (83000381), 203 N. Jefferson St., Sigourney.
Evidence: NPS nomination Text read + Photos viewed (cache-first iowa nps-cache; fetched paced sequential 2026-12-31, no 429; Hayesville photos in Text PDF, Photos PDF not digitized).
1912 Carnegie-type library (Patton, Holmes & Flynn): brick with stucco, stone/wood trim, hipped roof with eaves studded with bared rafters hiding window tops, centre pavilion with round-arched doorway in modified Gibbs surround and open pediment with denticular cornice, fireplace centre rear. Photo (W front & S elevations, c.1978): dark brick, raised basement with light stucco band, large multi-light west windows, row of small high south windows, basement windows/door south, chimney near ridge.
Match/footprint: Footprint 11.3x18.1 m N-S rectangle; west long facade to Jefferson St, centre pavilion west, south short elevation as photographed. Named OSM library footprint 47 m east is a different/newer building and was rejected. footprintProblem: none.
Sculpt origin = footprint ring vertex-mean anchor (-92.20365775, 41.334862). No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{"gersId": "4743f650-e7f8-4154-941c-af7678bb447c", "version": 1, "outline": [[-92.203725, 41.334781], [-92.203594, 41.33478], [-92.20359, 41.334943], [-92.203722, 41.334944], [-92.203725, 41.334781]]}]
REF="83000381"; NAME="Sigourney Public Library"; GERS="4743f650-e7f8-4154-941c-af7678bb447c"
EAVE=5.4; TOTAL=8.0
WALL=[0.42, 0.24, 0.19, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.2, 0.26, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-92.20365775,41.33486200)

import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
_kx=111320*math.cos(math.radians(ANCHOR[1]))
PTS=[[(lon-ANCHOR[0])*_kx,(lat-ANCHOR[1])*110540] for lon,lat in FOOTPRINTS[0]["outline"][:-1]]
T,_th=uv_transform(0)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06); _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11); _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.24,h0-0.04,h1+0.09,"trim",0.06); _strips(s,seg,t,w,h0,h1,"accent",0.085)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    _strips(s,seg,t,w*0.7,h1-0.75,h1-0.15,"trim",0.11)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.62
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.15)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.85
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def G(s,seg,t,w,h0,h1):  # tall Gothic lancet, pointed via stacked narrowing strips
    _strips(s,seg,t,w+0.24,h0-0.07,h1-0.5,"trim",0.06); _strips(s,seg,t,w,h0,h1-0.55,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i,ww in enumerate((w*0.82,w*0.55,w*0.26)):
        _strips(s,seg,t,ww,h1-0.55+i*0.18,h1-0.37+i*0.18,"accent",0.085,n=3)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def OCC(s,seg,t,w,h):
    _strips(s,seg,t,w+0.24,h-w/2-0.1,h+w/2+0.1,"trim",0.06,n=3); _strips(s,seg,t,w,h-w/2,h+w/2,"accent",0.09,n=3)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # stage 1: footprint-locked massing, raised basement + main floor, hipped roof, west centre pavilion, east fireplace bump
    s.walls(-5.6,5.6,-9.0,9.0,0,5.4)
    s.roof_hip(-5.6,5.6,-9.0,9.0,5.4,7.75,inset=3.4,over=0.7)  # stage5: lower/longer-ridge hip, less heavy
    s.walls(-6.7,-5.6,-3.0,3.0,0,6.1)  # stage5: enlarged centre pavilion, west
    s.roof_gable(-6.9,-5.4,-3.2,3.2,6.1,7.45,axis="u",over=0.18)  # open pediment gable facing west
    s.box(5.6,6.15,-1.1,1.1,0,5.2,"wall")  # centre-rear fireplace mass, east
    s.chimney(1.8,2.5,6.8,8.45,w=0.85)
    # === STAGE2 ===
    W=((-5.6,9.0),(-5.6,-9.0)); E=((5.6,-9.0),(5.6,9.0)); S=((-5.6,-9.0),(5.6,-9.0)); N=((5.6,9.0),(-5.6,9.0))
    PW=((-6.7,3.0),(-6.7,-3.0))
    A(s,PW,0.5,2.1,1.55,4.7)  # stage5: larger round-arched doorway, Gibbs surround
    D(s,PW,0.5,1.4,1.55,3.8)
    for v in (-1.45,1.45):
        for h in (1.7,2.6,3.5): s.box(-6.85,-6.62,v-0.28,v+0.28,h,h+0.62,"trim")  # Gibbs blocks flanking arch
    s.steps(PW,0.5,w=2.8,top=1.55,n=5)
    for t in (0.16,0.84): R(s,W,t,2.6,2.35,4.95)  # large multi-light west windows flanking pavilion
    for t in (0.38,0.62): R(s,W,t,0.85,3.1,4.7)
    for t in (0.18,0.34,0.5,0.66,0.82):
        R(s,S,t,0.55,4.35,5.05)  # stage5: small high south windows, tops under eaves (photo)
        R(s,N,t,0.55,4.35,5.05)
    for t in (0.25,0.5,0.75): R(s,E,t,1.15,2.5,4.8)
    for seg in (S,N):
        for t in (0.22,0.5): R(s,seg,t,0.95,0.45,1.35)  # basement windows
    D(s,S,0.82,0.95,0.1,1.45)  # south basement door (photo)
    OCC(s,((-6.9,3.2),(-6.9,-3.2)),0.5,0.95,6.7)  # pediment light
    # === STAGE3 ===
    s.band(-5.6,5.6,-9.0,9.0,1.5,1.95,mat="trim",off=0.10)  # light stucco basement band (photo)
    s.band(-5.6,5.6,-9.0,9.0,0,0.55,mat="trim",off=0.07)
    s.band(-6.7,-5.6,-3.0,3.0,5.7,6.1,mat="trim",off=0.09)  # denticular cornice course
    # stage5: bared rafter tails as dark projecting tails (regular eave rhythm, no white bowtie ticks)
    for i in range(24):
        v=-8.6+i*0.75; s.box(-6.25,-5.55,v-0.07,v+0.07,5.02,5.36,"roof"); s.box(5.55,6.25,v-0.07,v+0.07,5.02,5.36,"roof")
    for i in range(15):
        u=-5.25+i*0.75; s.box(u-0.07,u+0.07,-9.65,-8.95,5.02,5.36,"roof"); s.box(u-0.07,u+0.07,8.95,9.65,5.02,5.36,"roof")
    for v in (-8.2,-4.6,4.6,8.2): s.box(-5.75,-5.5,v-0.16,v+0.16,1.95,5.4,"wall")  # brick piers between west bays
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4 m, total 8.0 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix pending independent re-judge","footprintProblem":"none"}))
