#!/usr/bin/env python3
"""Hamburg Public Library, 1301 Main St. Hamburg (83000359).
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch). 1915-20 (est.) brick with wood trim, Georgian Revival small library, excellently preserved; five-bay facade nicely proportioned, no central pavilion (slight raising of parapet over centre bay), visual base from slight projection of basement and several soldier courses at water-table level, plan Type I. Photo (SE corner): one tall story on raised basement, dark brick, broad white entablature/cornice and parapet, tall round-arched windows with keystones, centre entry with pedimented surround and steps, three arched windows on side.
Match/footprint: Matched GERS score 39.9 dist 0.1 m, OSM rectangle 171.8 m2, 17.7x9.6 m rotated (long axis NE, facade SE to Main St.), height 10 m in Overture disregarded vs photo 1 tall storey+basement. footprintProblem none: rectangle fits five-bay block; anchor unverified.
u/v local metres (ANG=76); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'a713ca13-64d0-4739-9915-7beba2609d97', 'version': 2, 'outline': [[-95.6573358, 40.6063697], [-95.6574465, 40.6063906], [-95.6574973, 40.6062351], [-95.6573866, 40.6062143], [-95.6573358, 40.6063697]]},
]
import math, sys
from pathlib import Path
REF="83000359"; NAME="Hamburg Public Library"; GERS="a713ca13-64d0-4739-9915-7beba2609d97"
ANG=76; EAVE=5.8; TOTAL=6.95
WALL=[0.3, 0.17, 0.13, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.62, 0.7, 0.74, 1]; TEXTURE="brick"  # stage-5 dark brick per photo
ANCHOR=(-95.65741655,40.60630242)
WKB="010300000001000000050000005cdf2cca11ea57c08664b7859d4d4440a9177c9a13ea57c008cd09359e4d4440552d8e6f14ea57c0f9179c1c994d444008f53e9f12ea57c00b6f206e984d44405cdf2cca11ea57c08664b7859d4d4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06); _strips(s,seg,t,w,h0,h1,mat,0.085,n=1)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11); _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1,transom=True):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06); _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    if transom: R(s,seg,t,w,h1+0.14,h1+0.58)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.55
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,"accent",0.085,n=1)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1); _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)
def G(s,seg,t,w,h0,h1):
    # pointed lancet: trim surround, strip glass tapering to point, centre mullion
    a,b=s.T(*seg[0]),s.T(*seg[1]); spring=h1-w*0.75
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring),(0,h1+0.12),(-.5,spring)]
    s.B.poly(a,b,t,w+0.32,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,"accent",0.085,n=1)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+(h1-spring)*(1-abs(x)/(w/2))
        _strips(s,seg,t+x/L,w/5,spring,max(spring+0.05,top),"accent",0.085,n=1)
    _strips(s,seg,t,0.08,h0,h1-0.25,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.14,h0-0.02,"trim",0.11)

def massing(s):
    s.walls(-8.85,8.85,-4.8,4.8,0,EAVE)
    s.box(-9.05,9.05,-5.0,5.0,0,1.15,"wall")                # projecting raised basement
    s.walls(-9.0,9.0,-4.95,4.95,EAVE,6.55)                   # hollow parapet ring, roof hidden/recessed (stage-5)
    s.box(-2.2,2.2,-5.1,-4.7,EAVE,6.95,"wall")              # raised centre-bay parapet
    s.box(-8.2,8.2,-4.15,4.15,5.85,6.0,"roof")              # recessed flat roof well behind parapet
    s.box(-1.35,1.35,-5.75,-4.8,0,1.15,"trim")              # entry stoop
    s.prism([(-1.9,-4.8),(1.9,-4.8),(0,-5.85)],4.6,5.5,mat="trim")  # pedimented entry surround enlarged  # entry pediment

def openings(s):
    F=((-8.85,-4.8),(8.85,-4.8)); Bk=((8.85,4.8),(-8.85,4.8))
    for u in (-7.0,-3.5,3.5,7.0): A(s,F,(u+8.85)/17.7,1.45,1.7,4.9)
    D(s,F,0.5,1.5,1.15,3.9)
    for u in (-7.0,-3.5,0,3.5,7.0): R(s,F,(u+8.85)/17.7,1.0,0.25,0.95)  # basement windows
    for seg in (((8.85,-4.8),(8.85,4.8)),((-8.85,4.8),(-8.85,-4.8))):
        for t in (0.22,0.5,0.78): A(s,seg,t,1.35,1.7,4.9); R(s,seg,t,0.9,0.25,0.95)
    for u in (-7.0,-3.5,0,3.5,7.0): A(s,Bk,(8.85-u)/17.7,1.35,1.7,4.9)
    s.steps(((-1.35,-5.75),(1.35,-5.75)),0.5,w=2.2,top=1.15,n=5)

def refine(s):
    s.band(-8.85,8.85,-4.8,4.8,5.05,5.85,off=0.24)  # broad white entablature           # broad white entablature/cornice
    s.band(-8.85,8.85,-4.8,4.8,6.3,6.58,off=0.16)  # parapet coping
    for h in (1.15,1.32,1.49): s.band(-9.05,9.05,-5.0,5.0,h,h+0.1,mat="roof",off=0.05)  # soldier courses at water table
    for u in (-1.6,1.6): s.column(u,-5.35,1.15,4.6,r=0.22)  # entry surround pilasters/columns
    s.box(-0.85,0.85,-5.72,-5.5,4.7,5.2,"accent")        # pediment tympanum panel

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8 m, total 6.95 m from nomination/photo proportion; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix per JUDGE.md HELD pending independent re-judge; footprint/anchor caveats unchanged (see README)"}))
