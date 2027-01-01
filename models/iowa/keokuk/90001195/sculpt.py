#!/usr/bin/env python3
"""Hayesville Independent School (90001195), 231 Washington St., Hayesville.
Evidence: NPS nomination Text read + Photos viewed (cache-first iowa nps-cache; fetched paced sequential 2026-12-31, no 429; Hayesville photos in Text PDF, Photos PDF not digitized).
1897 two-storey rectangular wood-frame school, white painted clapboards, locally quarried stone foundation, medium-pitch hipped asphalt roof, Greek Revival overtones: shouldered architrave trim, cornerboards, plain frieze under roofline, pediment capping projecting bay/bell tower. Photos in Text PDF (Photos PDF not digitized): projecting front bay with pediment and open belfry with pyramidal cap, doors flanking bay, tall narrow sash (side 5 lower / 4 upper, rear 3 per floor), chimney. NPS file: demolished 2010, removed from Register 2014-10-15.
Match/footprint: Building demolished 2010 and delisted 2014; matched footprint 8.5x22.2 m is not the school (replacement/other building on/near site). Historic form modelled at photo proportions centred on anchor as a held reconstruction. footprintProblem: demolished.
Sculpt origin = footprint ring vertex-mean anchor (-92.24988, 41.2642595). No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{"gersId": "811556cb-0598-4b5e-b3f1-4629e1a6656f", "version": 4, "outline": [[-92.249829, 41.26436], [-92.249931, 41.26436], [-92.249931, 41.264159], [-92.249829, 41.264159], [-92.249829, 41.26436]]}]
REF="90001195"; NAME="Hayesville Independent School"; GERS="811556cb-0598-4b5e-b3f1-4629e1a6656f"
EAVE=7.4; TOTAL=12.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.24, 0.3, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-92.24988000,41.26425950)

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
    # stage 1: historic massing (demolished 2010): two-storey block, hipped roof, projecting west bay/bell tower
    s.walls(-4.6,5.4,-7.0,7.0,0,7.4)
    s.roof_hip(-4.6,5.4,-7.0,7.0,7.4,10.1,inset=4.4,over=0.42)
    s.walls(-6.1,-4.6,-2.2,2.2,0,8.15)  # projecting bay / bell tower, west front
    s.roof_gable(-6.35,-4.35,-2.45,2.45,8.15,9.35,axis="u",over=0.16)  # pediment capping bay
    s.box(-5.95,-4.75,-1.25,1.25,9.0,9.55,"wall")  # belfry base
    s.chimney(3.4,3.8,8.6,10.5,w=0.75)
    # === STAGE2 ===
    W=((-4.6,7.0),(-4.6,-7.0)); E=((5.4,-7.0),(5.4,7.0)); S=((-4.6,-7.0),(5.4,-7.0)); N=((5.4,7.0),(-4.6,7.0))
    BW=((-6.1,2.2),(-6.1,-2.2))
    R(s,BW,0.5,1.25,1.35,3.55); R(s,BW,0.5,1.15,4.65,6.85)  # bay windows, both floors
    # stage5 (historic reconstruction only, demolished/delisted): flanking doors made legible for front re-render
    for t in (0.14,0.86):
        D(s,W,t,1.25,0.25,3.05)  # doors flanking projecting bay (photo)
        u=-4.6; v=7.0-14.0*t; s.box(u-0.45,u+0.05,v-0.85,v+0.85,3.18,3.42,"trim")  # door pediment slab
        s.steps(W,t,w=1.7,top=0.25,n=2)
    for t in (0.14,0.86): R(s,W,t,0.95,4.65,6.85)
    for seg in (S,N):
        for t in (0.14,0.32,0.5,0.68,0.86): R(s,seg,t,0.92,1.35,3.55)  # side tall sash, lower
        for t in (0.2,0.4,0.6,0.8): R(s,seg,t,0.92,4.65,6.85)  # side tall sash, upper
    for t in (0.25,0.5,0.75):
        R(s,E,t,0.95,1.35,3.55); R(s,E,t,0.95,4.65,6.85)  # rear three per floor (photo)
    for u in (-5.8,-4.9):
        for v in (-1.05,1.05): s.column(u,v,9.55,10.85,r=0.14)  # open belfry posts
    s.box(-5.62,-5.08,-0.3,0.3,9.8,10.4,"accent")  # bell
    s.pyramid(-5.35,0,1.15,1.55,10.85,12.6)  # pyramidal belfry cap
    # === STAGE3 ===
    s.band(-4.6,5.4,-7.0,7.0,0,0.65,mat="trim",off=0.09)  # locally quarried stone foundation
    s.band(-4.6,5.4,-7.0,7.0,6.95,7.4,mat="trim",off=0.07)  # plain frieze under roofline
    s.band(-6.1,-4.6,-2.2,2.2,7.8,8.15,mat="trim",off=0.08)
    for u in (-4.6,5.4):
        for v in (-7.0,7.0): s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.65,6.95,"trim")  # cornerboards
    OCC(s,((-6.35,2.45),(-6.35,-2.45)),0.5,0.7,8.75)  # pediment light
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4 m, total 12.6 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-demolished-historic-reconstruction","heldReason":"demolished 2010, delisted 2014; historic reconstruction only","leaveOffMap":"demolished 2010, delisted 2014 — do not present as extant","footprintProblem":"demolished"}))
