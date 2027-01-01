#!/usr/bin/env python3
"""Lancaster School (84000010), SE of Sigourney (Lancaster), Sigourney.
Evidence: NPS nomination Text read + Photos viewed (cache-first iowa nps-cache; fetched paced sequential 2026-12-31, no 429; Hayesville photos in Text PDF, Photos PDF not digitized).
1881 two-storey frame school, rectangular 36x22 ft, heavy timber, clapboard, stone foundation, primary facade south: pedimented entry (originally double door, now single with sidelight infill), two 4/4 sash second-floor windows above entrance, corner boards, window surrounds with projecting sill/lintel, broad plain frieze, side walls four 4/4 sash vertically aligned, rear wall blank, open gabled belfry with square corner posts/elaborate eaves/plain cornice/vaulted ceiling above bell, brick chimney with corbelled cap at ridge north end, oval Iowa Standard School plaque above entrance. Photos: white clapboard, steep gable, belfry at south ridge, blank north gable.
Match/footprint: Footprint 12.5x7.4 m N-S vs nomination 11.0x6.7 m (36x22 ft): same orientation/identity, ~14% oversize each way (ML eaves), area +28%. footprintProblem: too-big. Model built to footprint bbox.
Sculpt origin = footprint ring vertex-mean anchor (-92.1673065, 41.2751615). No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{"gersId": "545c89c4-546e-49af-b90e-d2b32d69cfa9", "version": 4, "outline": [[-92.167351, 41.275105], [-92.167262, 41.275105], [-92.167262, 41.275218], [-92.167351, 41.275218], [-92.167351, 41.275105]]}]
REF="84000010"; NAME="Lancaster School"; GERS="545c89c4-546e-49af-b90e-d2b32d69cfa9"
EAVE=7.0; TOTAL=11.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.22, 0.28, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-92.16730650,41.27516150)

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
    # stage 1: two-storey gabled block, ridge N-S, south front, open belfry base at south ridge, north chimney
    s.walls(-3.7,3.7,-6.25,6.25,0,7.0)
    s.roof_gable(-3.7,3.7,-6.25,6.25,7.0,9.65,axis="v",over=0.42)
    s.box(-1.05,1.05,-6.15,-4.15,9.15,9.75,"wall")  # belfry base astride south ridge
    s.chimney(0,5.55,8.9,10.55,w=0.8)  # brick chimney, corbelled cap, north ridge
    # === STAGE2 ===
    S=((-3.7,-6.25),(3.7,-6.25)); N=((3.7,6.25),(-3.7,6.25)); E=((3.7,-6.25),(3.7,6.25)); W=((-3.7,6.25),(-3.7,-6.25))
    D(s,S,0.5,1.05,0.18,2.75)  # single door in former double-door pedimented entry
    for t in (0.36,0.64): R(s,S,t,0.42,0.55,2.55)  # sidelight infill
    for t in (0.32,0.68): R(s,S,t,1.0,4.35,6.25)  # two 4/4 sash above entrance
    for seg in (E,W):
        for t in (0.16,0.39,0.62,0.85):
            R(s,seg,t,0.95,1.25,3.15); R(s,seg,t,0.95,4.35,6.25)  # four vertically aligned side sash per floor
    # north/rear wall blank per nomination: no openings
    for u in (-0.88,0.88):
        for v in (-5.95,-4.35): s.column(u,v,9.7,10.85,r=0.11)  # open belfry square corner posts
    s.box(-0.42,0.42,-5.55,-4.75,9.95,10.55,"accent")  # bell
    s.roof_gable(-1.25,1.25,-6.35,-3.95,10.85,11.4,axis="v",over=0.15)  # gabled belfry cap
    s.steps(S,0.5,w=1.9,top=0.18,n=1)
    # === STAGE3 ===
    s.band(-3.7,3.7,-6.25,6.25,0,0.5,mat="trim",off=0.08)  # stone foundation
    s.band(-3.7,3.7,-6.25,6.25,6.55,7.0,mat="trim",off=0.07)  # broad plain frieze
    for u in (-3.7,3.7):
        for v in (-6.25,6.25): s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.5,6.55,"trim")  # corner boards
    _strips(s,S,0.5,2.5,2.95,3.25,"trim",0.12,n=5)  # entry pediment beam
    s.box(-1.25,1.25,-6.42,-6.25,3.25,3.42,"trim")
    OCC(s,S,0.5,0.62,3.62)  # oval Iowa Standard School plaque above entrance
    s.band(-1.05,1.05,-6.15,-4.15,10.68,10.85,mat="trim",off=0.08)  # belfry plain cornice
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m, total 11.4 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":3,"status":"held-pending-independent-judge","heldReason":"pending independent judge","footprintProblem":"too-big"}))
