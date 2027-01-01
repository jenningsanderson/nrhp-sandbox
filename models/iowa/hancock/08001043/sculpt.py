#!/usr/bin/env python3
"""The Avery Theater, 495 State St. Garner (08001043).
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch). 1930-31 Art Deco/modernistic theater, NE corner State and 5th, two stories, 49x93 ft rectangular footprint, roof hidden, gabled slight rise, mottled brownish wire-raked brick, gray stone foundation/sills/headers/roofline coping, facade three bays with pilasters and slightly recessed central bay whose rooftop projects above side bays, extremely narrow closely-spaced upper windows suggesting banded windows, canopy marquee framework remains (signboard/covering and vertical sign gone), long south sidewall on 5th devoid of windows with beltcourses of vertically laid brick above sidewalk and at roofline, rear east wall exit doors and few high windows, corner shopfronts replaced by reflective glass on concrete-block bulkheads, rounded SW corner brick. Photo: west facade + blank south wall.
Match/footprint: Matched GERS score 90.0 dist 0.0 m point-in-footprint, OSM/ML rectangle 713.7 m2, 31.6x23.6 m vs nomination 49x93 ft (14.9x28.3 m); north party wall shared with older former City Hall, outline merges it. Modelled only southern 14.9 m strip from south/west street edges, 28.3 m deep; footprintProblem too-big, anchor unverified. Named Avery Theatre candidate 199 m south rejected as mislocated duplicate.
u/v local metres (ANG=0); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c2dad8d3-977a-4745-90e8-3cbf84f55014', 'version': 2, 'outline': [[-93.601946, 43.1024345], [-93.6015642, 43.1024273], [-93.6015569, 43.102634], [-93.6019387, 43.1026412], [-93.601946, 43.1024345]]},
]
import math, sys
from pathlib import Path
REF="08001043"; NAME="The Avery Theater"; GERS="c2dad8d3-977a-4745-90e8-3cbf84f55014"
ANG=0; EAVE=8.6; TOTAL=10.1
WALL=[0.5, 0.36, 0.27, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.55, 0.68, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-93.60175145,43.10253425)
WKB="0103000000010000000500000050fd8348866657c0b6bddd921c8d4540715c2107806657c0dadb77561c8d4540b90b83e87f6657c095ba641c238d454098ace529866657c0719cca58238d454050fd8348866657c0b6bddd921c8d4540"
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
    s.walls(-15.8,12.5,-11.8,3.1,0,EAVE)                    # 49x93 ft theater strip, S/W street edges locked
    s.walls(-15.8,12.5,-11.8,3.1,EAVE,9.05)                  # hollow parapet ring hiding roof (stage-5, no exposed slope)
    s.box(-15.2,11.9,-11.2,2.5,8.55,8.75,"roof")            # recessed flat roof behind parapet/coping
    s.box(-16.2,-15.5,-5.6,0.4,0,10.1,"wall")               # central bay projects above side bays
    for v in (-11.8,-5.6,0.4,3.1): s.box(-16.35,-15.45,v-0.55,v+0.55,0,9.05,"wall")  # facade pilasters, strengthened
    s.box(-18.6,-15.8,-5.4,0.2,3.35,3.85,"roof")            # canopy marquee framework slab, enlarged
    for v in (-5.2,-2.6,0.0): s.column(-18.3,v,0,3.35,r=0.12,mat="trim")
    s.cyl(-15.8,-11.8,0.55,0,EAVE,seg=12)                   # rounded SW corner

def openings(s):
    F=((-15.8,-11.8),(-15.8,3.1))
    for v in (-10.6,-9.7,-8.8,-7.9,-6.9,-4.6,-3.8,-3.0,-2.2,-1.4,-0.6,1.5,2.3):
        R(s,F,(v+11.8)/14.9,0.65,5.3,8.1)  # narrow banded windows, taller                   # narrow banded upper windows
    D(s,F,0.5,2.6,0.1,3.25,transom=False)                   # central entrance doors
    for t in (0.16,0.84): R(s,F,t,3.4,0.7,3.25)  # shopfronts enlarged             # corner shopfront reflective glass
    E=((12.5,-11.8),(12.5,3.1))
    D(s,E,0.12,1.1,0.1,2.6,transom=False); D(s,E,0.9,1.4,0.1,2.8,transom=False)
    for t in (0.38,0.62): R(s,E,t,0.9,5.8,7.4)              # rear high windows
    # south wall deliberately windowless (auditorium side)

def refine(s):
    s.band(-15.8,12.5,-11.8,3.1,0,0.65,mat="trim",off=0.07)    # stone foundation
    s.band(-15.8,12.5,-11.8,3.1,8.7,9.08,mat="trim",off=0.18)  # stone coping at parapet top             # stone roofline coping
    for h in (0.85,4.3,7.85): s.seg((-15.8,-11.8),(12.5,-11.8),h,h+0.38,"trim",0.12)  # south beltcourses strengthened  # south beltcourses
    for v in (-11.8,-5.6,0.4,3.1): s.box(-16.2,-15.45,v-0.55,v+0.55,0,1.15,"trim")  # stone pilaster bases
    for v in [x*0.85-5.1 for x in range(7)]: s.box(-18.65,-15.75,v,v+0.45,3.85,4.35,"trim")  # marquee signboard frame, taller  # marquee signboard frame ticks
    for t in (0.16,0.84): _strips(s,((-15.8,-11.8),(-15.8,3.1)),t,3.1,0,0.75,"trim",0.07)  # concrete-block bulkheads

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6 m, total 10.1 m from nomination/photo proportion; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix per JUDGE.md HELD pending independent re-judge; footprint/anchor caveats unchanged (see README)"}))
