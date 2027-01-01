#!/usr/bin/env python3
"""Le Mars Public Library, Le Mars (79000922). Evidence: NPS nomination Text Section 7 read + Photos viewed (cache-first, paced fetch 2026-12-31, no 429). 1903 Carnegie library, Renaissance Revival, 42x52ft, pink/buff brick on high rock-faced granite basement, basically rectangular with recessed side centres (dumbbell), tall paired main-floor windows under continuous granite lintels in panels between engaged corner piers, very low hip roof, full entablature with denticular cornice, five-bay front, protruding centre entrance pavilion with triangular pediment (A.C. tympanum), entrance recessed in round keystone arch of granite voussoirs on Ionic marble columns in antis. Photo confirms arched portico, paired windows, basement windows. Match: Index candidate cb3f4a5c (score 33.7, dist 6.3m, 131m2) is only a 7.6x18.2m strip, far narrower than documented 42x52ft (12.8x15.8m): footprintProblem too-small, assumptive match unverified; five-bay front modelled on long west side, depth compressed to footprint. Coordinator should re-match (northern candidates 687f8a64/1aad0906 are closer in size). Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix per JUDGE.md (2026-12-31 HELD 2.90): pavilion projected further west with true triangular pediment (gable triangle, not pyramid token), larger keystone arch, bigger Ionic columns with capitals, paired windows, recessed side centres, lower hip; too-small strip footprint documented, re-match is coordinator's (northern candidates), not changed here. HELD pending re-judge."""
FOOTPRINTS=[{'gersId': 'cb3f4a5c-49d6-4c21-9f41-d57d423c404a', 'version': 4, 'outline': [[-96.1658089, 42.790143], [-96.1658044, 42.7899797], [-96.165716, 42.789981], [-96.1657204, 42.7901443], [-96.1658089, 42.790143]]}]
import math, sys
from pathlib import Path
REF="79000922"; NAME='Le Mars Public Library'; GERS="cb3f4a5c-49d6-4c21-9f41-d57d423c404a"
ANG=0; EAVE=7.4; TOTAL=9.4
WALL=[0.72, 0.55, 0.42, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.2, 0.26, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-96.16576242, 42.79006200)
WKB="01030000000100000005000000b0b8ee9c9c0a58c0e814e467236545401be20e8a9c0a58c08000080e1e654540221b48179b0a58c00ebbef181e654540ec91bc299b0a58c077cfcb7223654540b0b8ee9c9c0a58c0e814e46723654540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.2,h0-0.06,h1+0.06,"trim",0.055); _strips(s,seg,t,w,h0,h1,mat,0.08)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.105); _strips(s,seg,t,0.07,h0,h1,"trim",0.105,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.2,h0-0.03,h1+0.07,"trim",0.055); _strips(s,seg,t,w,h0,h1,"accent",0.08)
    _strips(s,seg,t,w*0.6,h1-0.8,h1-0.16,"trim",0.105)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.105,n=1)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.9
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.16)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.26,o,"trim",0.04); _strips(s,seg,t,w,h0,spring,"accent",0.08)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.92
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.08,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.105,n=1)

def massing(s):
    # dumbbell plan (stage 5): full-depth end blocks, recessed side centres
    s.walls(-3.8,3.8,-9.1,-3.1,0,7.4); s.walls(-3.8,3.8,3.1,9.1,0,7.4)
    s.walls(-3.0,3.0,-3.1,3.1,0,7.4)                  # recessed centre (depth compressed by strip footprint)
    s.roof_hip(-3.8,3.8,-9.1,9.1,7.4,8.35,inset=3.4,over=0.35)  # very low hip, lowered (stage 5)
    s.walls(-5.7,-3.0,-2.85,2.85,0,7.55)              # protruding centre entrance pavilion, west front
    # true triangular pediment: gable triangle faces west, ridge runs east (stage 5, replaces pyramid token)
    s.roof_gable(-5.7,-3.0,-2.85,2.85,7.85,9.4,axis="u",over=0.22,gable="trim")
    s.B.g.triangle("wall",P(s.T(-5.94,-2.15),8.02),P(s.T(-5.94,2.15),8.02),P(s.T(-5.94,0),9.08))  # tympanum inset

def openings(s):
    W=((-3.8,9.1),(-3.8,-9.1)); E=((3.8,-9.1),(3.8,9.1))
    for t in (0.10,0.24,0.76,0.90):                   # paired tall windows flanking pavilion (five-bay front)
        for dt in (-0.026,0.026): R(s,W,t+dt,0.78,2.9,6.4)
        R(s,W,t,1.1,0.55,1.9)
    A(s,((-5.7,2.85),(-5.7,-2.85)),0.5,3.5,1.15,6.85) # round keystone arch entrance, enlarged (stage 5)
    D(s,((-5.7,2.85),(-5.7,-2.85)),0.5,1.9,1.1,4.1)
    for y in (-2.05,2.05):                            # Ionic columns in antis, enlarged + capitals/bases
        s.column(-5.98,y,1.1,6.15,r=0.33)
        s.box(-6.32,-5.64,y-0.42,y+0.42,6.15,6.55,"trim"); s.box(-6.28,-5.68,y-0.38,y+0.38,0.85,1.18,"trim")
    s.box(-5.98,-5.62,-0.3,0.3,6.55,7.25,"trim")      # keystone
    s.steps(((-5.7,2.85),(-5.7,-2.85)),0.5,w=3.9,top=1.1,n=5)
    for seg in (((-3.8,-9.1),(3.8,-9.1)),((3.8,9.1),(-3.8,9.1))):
        for t in (0.32,0.68): R(s,seg,t,1.2,2.9,6.4); R(s,seg,t,1.0,0.55,1.9)
    for t in (0.14,0.32,0.5,0.68,0.86): R(s,E,t,1.2,2.9,6.4)

def refinement(s):
    s.band(-3.8,3.8,-9.1,9.1,0,2.35,mat="trim",off=0.12)  # high rock-faced granite basement
    s.band(-3.8,3.8,-9.1,9.1,2.35,2.65,off=0.14)
    s.band(-3.8,3.8,-9.1,9.1,6.55,6.8,off=0.10)       # continuous granite lintel line
    s.band(-3.8,3.8,-9.1,9.1,7.0,7.45,off=0.22)       # entablature / denticular cornice
    for y in (-9.0,-3.1,3.1,9.0): s.box(-4.02,-3.72,y-0.35,y+0.35,2.35,7.0,"trim")  # engaged corner piers west
    s.box(-6.0,-5.45,-3.05,3.05,7.35,7.9,"trim")      # pavilion entablature, proud of front (stage 5)
    s.band(-5.7,-3.0,-2.85,2.85,0,2.35,mat="trim",off=0.12)  # granite basement carried round pavilion

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1903 Carnegie library, Renaissance Revival, 42x52ft, pink/buff brick on high rock-faced granite basement, basically rectangular with recessed side centres (dumbbell), tall paired m')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"too-small"}))
