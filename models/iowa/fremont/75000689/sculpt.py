#!/usr/bin/env python3
"""Todd House, Park St. Tabor (75000689).
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch). 1853 Rev. John Todd house, west side of public square facing east across Park St.; frame clapboard, low-pitched gable ridge parallel to street, near-saltbox profile from 1868 L enlarged 1900 (west/north), bay window on south, front porch with geometric openwork, asphalt shingles, symmetrical openings: centre doorway, two sash windows at front and four on each side, small brick chimney near centre of roofline, small circular windows at front just under eaves. Photo: full-width front porch, openwork frieze/posts, two round attic vents, sign at right.
Match/footprint: Matched GERS score 38.8 dist 1.2 m but outline 283 m2 merges house (NW stepped portion, east facade x~3.6, width ~10.4 m N-S) with a large SE block (to x16.1,y-11.1) that is not the 1.5/2-storey Todd House; modelled only NW house portion inside outline, SE block omitted. footprintProblem too-big. Anchor (vertex-mean of merged outline) unverified and offset from house.
u/v local metres (ANG=0); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '987a8bf9-d154-4ce6-9f6c-f5dce79cd95a', 'version': 4, 'outline': [[-95.676617, 40.899489], [-95.676616, 40.899441], [-95.67642, 40.899443], [-95.676422, 40.899532], [-95.676568, 40.89953], [-95.67657, 40.899624], [-95.676619, 40.899624], [-95.676619, 40.899608], [-95.676667, 40.899607], [-95.676667, 40.899574], [-95.676712, 40.899573], [-95.676711, 40.899526], [-95.676679, 40.899526], [-95.676679, 40.899488], [-95.676617, 40.899489]]},
]
import math, sys
from pathlib import Path
REF="75000689"; NAME="Todd House"; GERS="987a8bf9-d154-4ce6-9f6c-f5dce79cd95a"
ANG=0; EAVE=5.2; TOTAL=6.7  # stage-5 low-pitched near-saltbox
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-95.67661186,40.89954179)
WKB="0103000000010000000f000000baba63b14deb57c04e0e9f7422734440d2fc31ad4deb57c03dd7f7e1207344400f971c774aeb57c0ddcebef220734440e012807f4aeb57c04dda54dd237344404a61dee34ceb57c0ace28dcc237344401add41ec4ceb57c02e5915e1267344408b36c7b94deb57c02e5915e1267344408b36c7b94deb57c0289cdd5a2673444013d21a834eeb57c058207a522673444013d21a834eeb57c07c2aa73d25734440e333d93f4feb57c0abae433525734440fb75a73b4feb57c06bf3ffaa23734440f5b86fb54eeb57c06bf3ffaa23734440f5b86fb54eeb57c07d923b6c22734440baba63b14deb57c04e0e9f7422734440"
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
    s.walls(-4.6,3.6,-1.3,9.1,0,EAVE)                       # main front section, east facade x=3.6
    s.roof_gable(-4.6,3.6,-1.3,9.1,EAVE,TOTAL,axis="v",over=0.35)
    s.walls(-8.4,-4.6,-1.7,7.2,0,3.8)                       # 1868/1900 west L (saltbox rear)
    s.B.roof_quad("roof",(s.T(-8.55,7.35),3.8),(s.T(-8.55,-1.85),3.8),(s.T(-4.45,-1.85),5.9),(s.T(-4.45,7.35),5.9))  # single rear saltbox slope               # long rear saltbox slope
    s.box(3.6,5.2,-0.9,8.7,0,0.45,"trim")                   # front porch floor
    s.B.roof_quad("roof",(s.T(3.45,8.85),3.7),(s.T(3.45,-1.05),3.7),(s.T(5.4,-1.05),3.12),(s.T(5.4,8.85),3.12))  # ONE shallow full-width shed porch roof (stage-5; no gablets)
    for v in (-0.6,1.7,3.9,6.1,8.4): s.column(5.05,v,0.45,3.12,r=0.14)
    s.prism([(0.6,-1.3),(3.2,-1.3),(2.7,-2.3),(1.1,-2.3)],0.5,3.3,cap="roof")  # south bay window
    s.chimney(-0.5,3.9,6.1,7.6,w=0.6,mat="roof")

def openings(s):
    F=((3.6,-1.3),(3.6,9.1))
    D(s,F,0.5,1.1,0.45,2.75,transom=False)
    for t in (0.22,0.78): R(s,F,t,1.15,1.05,3.05)
    for t in (0.36,0.64): s.win(F,t,0.8,4.25,5.05,kind="disc")  # both circular attic vents enlarged  # small circular windows under eaves
    for seg in (((3.6,-1.3),(-4.6,-1.3)),((-4.6,9.1),(3.6,9.1))):
        for t in (0.18,0.42,0.66,0.88): R(s,seg,t,0.95,1.05,2.95)
    for t in (0.3,0.62): R(s,((0.6,-2.3),(3.2,-2.3)),t,0.95,0.95,3.0)  # south bay sash clarified
    s.box(0.45,3.35,-2.5,-1.2,3.3,3.48,"trim")  # bay cap
    for t in (0.25,0.55,0.85): R(s,((-8.4,-1.7),(-8.4,7.2)),t,0.9,1.0,2.8)
    s.steps(((5.2,-1.3),(5.2,9.1)),0.5,w=1.8,top=0.45,n=2)

def refine(s):
    for seg in (((3.6,-1.3),(3.6,9.1)),((3.6,9.1),(-4.6,9.1)),((-4.6,-1.3),(3.6,-1.3))):
        for i in range(7): s.seg(seg[0],seg[1],0.7+i*0.68,0.76+i*0.68,"roof",0.025)  # clapboard lines
    s.seg((5.05,-0.7),(5.05,8.5),2.62,3.14,"trim",0.1)       # geometric openwork frieze band
    for v in [x*0.92-0.2 for x in range(10)]: s.box(4.92,5.08,v,v+0.34,2.78,3.06,"accent")
    s.box(4.55,5.05,6.9,8.3,0.45,1.55,"trim")               # museum sign board
    s.band(-8.4,3.6,-1.7,9.1,0,0.45,mat="roof",off=0.04)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2 m, total 6.7 m from nomination/photo proportion; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix per JUDGE.md HELD pending independent re-judge; footprint/anchor caveats unchanged (see README)"}))
