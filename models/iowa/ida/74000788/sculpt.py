#!/usr/bin/env python3
"""Moorehead Stagecoach Inn, Off U.S. 59, Ida Grove (74000788).
Evidence: nomination Section 7 + Photos viewed (NPS cache-first). Begun 1856/completed 1863, 1.5-story L-shaped wood frame, 12 rooms, slight Gothic bargeboard on one gable end, diminutive second-story windows, simple original enframing, bluff on Timber Creek, Moorehead Pioneer Park. Photos: gable end 2 ground windows + small upper window, long low wing with porch, west/south views. Footprint pentagon is L rotated ~45 deg; modelled in 45-deg frame.
Match/footprint: see README (footprintProblem evidence recorded there, never
left unchecked). Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b296d762-3a0b-4ead-9ac6-cd46c657308e', 'version': 4, 'outline': [[-95.479143, 42.354303], [-95.479276, 42.354408], [-95.479397, 42.354325], [-95.479331, 42.354272], [-95.479274, 42.354311], [-95.479208, 42.354258], [-95.479143, 42.354303]]},
]
import math, sys
from pathlib import Path
REF="74000788"; NAME="Moorehead Stagecoach Inn"; GERS="b296d762-3a0b-4ead-9ac6-cd46c657308e"
ANG=45; EAVE=3.7; TOTAL=6.2
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.3, 0.36, 0.4, 1]; TEXTURE="wood"
ANCHOR=(-95.4792715,42.35431283)
WKB="01030000000100000007000000dec66647aade57c0f6effacc592d45407e703e75acde57c06bb8c83d5d2d45403c33c170aede57c0de9387855a2d4540603dee5badde57c0bbf1eec8582d4540aef4da6cacde57c079ce16105a2d4540d2fe0758abde57c0562c7e53582d4540dec66647aade57c0f6effacc592d4540"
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
    # L in 45-deg frame: north wing + east wing (footprint uv extent u -6.7..7.2, v -8.3..8.3)
    s.walls(-6.6,7.2,0.0,8.2,0,3.7)
    s.roof_gable(-6.6,7.2,0.0,8.2,3.7,6.2,axis="u",over=0.22)  # lowered pitch
    s.walls(-0.6,7.2,-8.2,0.0,0,3.7)
    s.roof_gable(-0.6,7.2,-8.2,0.0,3.7,6.2,axis="v",over=0.22)
    # porch along inner/south face of north wing, regularised
    s.box(-6.4,0.5,-2.0,0.0,0,0.45,"trim")
    s.roof_shed_v(-6.5,0.6,-2.1,0.1,2.75,3.3,over=0.1)
    for u in (-6.0,-3.5,-1.0,0.3): s.column(u,-1.85,0.45,2.8,r=0.11)
    s.rail(((-6.0,-1.85),(-0.9,-1.85)),0.45,1.35,n=12)
    s.chimney(3.5,4.1,5.0,6.9,w=0.55,mat="wall"); s.chimney(3.3,-4.0,5.0,6.9,w=0.55,mat="wall")
    S=((-6.6,0.0),(-0.6,0.0)); E=((7.2,-8.2),(7.2,8.2)); N=((7.2,8.2),(-6.6,8.2)); W=((-6.6,8.2),(-6.6,0.0)); SE=((-0.6,-8.2),(7.2,-8.2))
    D(s,S,0.5,1.05,0.45,2.75)
    for t in (0.18,0.82): R(s,S,t,0.9,1.1,2.7)
    for t in (0.15,0.38,0.62,0.85):
        R(s,E,t,0.9,1.1,2.7); R(s,E,t,0.55,4.15,5.1)   # diminutive upper
        R(s,N,t,0.9,1.1,2.7); R(s,N,t,0.55,4.15,5.1)
    for t in (0.3,0.7): R(s,W,t,0.9,1.1,2.7); R(s,SE,t,0.9,1.1,2.7)
    R(s,W,0.5,0.55,4.45,5.35); R(s,SE,0.5,0.55,4.45,5.35)
    R(s,((-0.6,0.0),(-0.6,-8.2)),0.5,0.9,1.1,2.7)  # inner far-wing face
    s.steps(S,0.5,w=1.7,top=0.45,n=2)
    # clapboard lines on all faces, simple enframing bands
    for seg in (S,E,N,W,SE):
        for i in range(7): s.seg(seg[0],seg[1],0.65+i*0.45,0.71+i*0.45,"trim",0.025)
    # Gothic bargeboard on both gable ends + apex pendants
    for i in range(11):
        v=0.3+i*0.76; h=3.7+2.5*(1-abs(v-4.1)/4.1)
        s.box(-6.88,-6.6,v-0.1,v+0.1,h-0.42,h,"trim")
        u=-0.3+i*0.72; h2=3.7+2.5*(1-abs(u-3.3)/3.9)
        s.box(u-0.1,u+0.1,-8.48,-8.2,h2-0.42,h2,"trim")
    s.box(-6.9,-6.6,3.95,4.25,5.55,6.25,"trim"); s.box(3.15,3.45,-8.5,-8.2,5.55,6.25,"trim")
    s.band(-6.6,7.2,0.0,8.2,0,0.5,mat="trim",off=0.06)
    s.band(-0.6,7.2,-8.2,0.0,0,0.5,mat="trim",off=0.06)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5-story L-shaped wood frame, eave 3.7 m, lowered gable ridges 6.2 m, diminutive upper windows, Gothic bargeboard on both gable ends.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix built, HELD pending independent re-judge; L footprint rotated 45deg modelled in rotated frame, wing split follows pentagon notch; anchor unverified"}))
