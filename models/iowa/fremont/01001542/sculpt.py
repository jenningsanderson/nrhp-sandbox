#!/usr/bin/env python3
"""Rector, Jason and Elizabeth Baylor, House, 2174 Bluff Rd. Thurman (01001542).
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch). 1859 two-story Greek Revival soft-brick (three-wyth) house; low-pitched gable roofs, wide wood entablature band at cornice, Roman-Tuscan Doric columns support one-story entry porch, four-panel front door with rectangular sidelights and row of transom lights, six-paned windows with wooden lintels, first-floor windows taller than upper; two gable-roofed wings joined in T-shape, enclosed porch NW of kitchen, one-story pantry/summer-kitchen wing SE, upper front door onto former full-width porch (now small balcony over entry porch in photo), three chimneys at three exterior wing ends. Photo: SW front 4 bays, door centre-right, balcony rail above entry porch.
Match/footprint: Assumptive match (score 23.4, NRHP point 16.6 m): ML diamond/square 135.8 m2 rotated 45 deg, side ~11.7 m, SW edge = front facade, axis consistent with SW-front/NE-rear T plan at isolated farm site; identity accepted provisionally, anchor unverified. footprintProblem wrong-shape: square outline merges T wings, enclosed NW porch and one-story SE wing into one block; modelled as T + lower side wings inside outline.
u/v local metres (ANG=-45); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e4b2c636-aedf-4ec5-87cc-315b13d2f15f', 'version': 4, 'outline': [[-95.70988, 40.732666], [-95.709972, 40.732737], [-95.710076, 40.732658], [-95.709983, 40.732588], [-95.70988, 40.732666]]},
]
import math, sys
from pathlib import Path
REF="01001542"; NAME="Rector, Jason and Elizabeth Baylor, House"; GERS="e4b2c636-aedf-4ec5-87cc-315b13d2f15f"
ANG=-45; EAVE=6.6; TOTAL=7.9  # stage-5: low-pitched Greek Revival roof per photo
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.2, 0.28, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-95.70997775,40.73266225)
WKB="01030000000100000005000000680586ac6eed57c01172deffc75d4440d844662e70ed57c0dac87553ca5d44402b6b9be271ed57c08e93c2bcc75d4440d26d895c70ed57c095b88e71c55d4440680586ac6eed57c01172deffc75d4440"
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
    s.walls(-5.85,5.85,-5.85,0.5,0,EAVE); s.roof_gable(-5.85,5.85,-5.85,0.5,EAVE,TOTAL,axis="u",over=0.35)
    s.walls(-2.8,2.8,0.5,5.85,0,6.2); s.roof_gable(-2.8,2.8,0.5,5.85,6.2,7.3,axis="v",over=0.3)  # rear T wing lower/separate
    s.walls(2.8,5.85,0.5,4.4,0,3.4); s.roof_shed_v(2.8,5.85,0.5,4.4,3.9,3.4)  # 1-storey SE pantry/summer-kitchen wing
    s.walls(-5.85,-2.8,0.5,3.6,0,3.2,mat="trim"); s.roof_shed_v(-5.85,-2.8,0.5,3.6,3.7,3.2)  # enclosed NW kitchen porch
    s.box(-0.15,2.55,-7.25,-5.85,3.0,3.38,"trim")  # entry porch roof / balcony floor, enlarged
    for u in (0.1,2.3): s.column(u,-6.95,0.35,3.0,r=0.23)  # Roman-Tuscan Doric columns, readable
    for u in (0.1,2.3): s.box(u-0.3,u+0.3,-7.25,-6.65,2.78,3.02,"trim")  # capitals
    s.box(-0.15,2.55,-7.3,-5.8,0,0.35,"trim")
    for u,v in ((-5.3,-2.65),(5.3,-2.65)): s.chimney(u,v,6.9,8.5,w=0.65)
    s.chimney(0,5.35,6.4,7.9,w=0.65)

def openings(s):
    F=((-5.85,-5.85),(5.85,-5.85))
    for u in (-4.2,-1.4,4.2): R(s,F,(u+5.85)/11.7,1.05,1.0,3.3)       # tall first-floor sash
    for u in (-4.2,-1.4,4.2): R(s,F,(u+5.85)/11.7,1.05,4.15,6.05)    # shorter upper sash
    D(s,F,(1.2+5.85)/11.7,1.15,0.35,2.85)                              # door+sidelight/transom read
    D(s,F,(1.2+5.85)/11.7,1.0,3.45,5.9,transom=False)                  # upper door to balcony
    s.rail(((-0.05,-7.18),(2.45,-7.18)),3.38,4.3,n=13); s.rail(((-0.05,-7.18),(-0.05,-5.9)),3.38,4.3,n=6); s.rail(((2.45,-7.18),(2.45,-5.9)),3.38,4.3,n=6)
    for seg in (((5.85,-5.85),(5.85,0.5)),((-5.85,0.5),(-5.85,-5.85))):
        for t in (0.3,0.72): R(s,seg,t,1.0,1.0,3.2); R(s,seg,t,1.0,4.2,6.0)
    for seg in (((2.8,0.5),(2.8,5.85)),((-2.8,5.85),(-2.8,3.6))):
        for t in (0.35,0.75): R(s,seg,t,0.95,1.1,3.1); R(s,seg,t,0.95,4.2,6.0)
    R(s,((-2.8,5.85),(2.8,5.85)),0.5,1.0,4.2,6.0); D(s,((-2.8,5.85),(2.8,5.85)),0.5,1.0,0.3,2.6)
    for t in (0.3,0.7): R(s,((5.85,0.5),(5.85,4.4)),t,0.9,1.0,2.7)
    s.steps(F,(1.2+5.85)/11.7,w=1.8,top=0.35,n=2)

def refine(s):
    s.band(-5.85,5.85,-5.85,0.5,5.72,6.6,off=0.2)   # wide entablature, stage-5 widened/projecting
    s.band(-2.8,2.8,0.5,5.85,5.4,6.2,off=0.16)
    s.band(-5.85,5.85,-5.85,5.85,0,0.45,mat="roof",off=0.05)  # brick foundation
    for u in (-4.2,-1.4,1.2,4.2): s.box(u-0.65,u+0.65,-5.98,-5.82,3.32,3.5,"trim")  # wooden lintels

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6 m, total 7.9 m from nomination/photo proportion; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix per JUDGE.md HELD pending independent re-judge; footprint/anchor caveats unchanged (see README)"}))
