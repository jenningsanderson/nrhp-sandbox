#!/usr/bin/env python3
"""St. Patrick Church, 3rd St. Imogene (83000360).
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch). 1915-19 (dedicated 1919) Gothic/Romanesque Revival, Black Hylex St. Louis pressed brick with stone trim, rectangular plan stated 150x65 ft, square corner bell tower projecting on SE corner flush with main (south) facade, stone water table/bands continuing cornice line around tower and window archivolts, wall buttresses with stone caps, battlemented tower, domed corner buttress, front projecting multi-gabled pavilion, large front window with quoined stone surround, pointed-arch doors/windows, trefoil lancets, leaded blue glass fanlights over three doors, raised foundation, small projecting side confessionals, one-story vestry additions in rear surrounding transept, very broad steeply gabled tile roof. Photo: south front gable + tall SE tower right, lancet side windows, buttresses.
Match/footprint: Matched GERS score 108.5 dist 0.0 m, named Saint Patrick Catholic Church, OSM rectangle 532.2 m2, 38.3x14.9 m N-S. footprintProblem too-small: nomination plan 150x65 ft (45.7x19.8 m) exceeds outline even allowing tower/vestry; modelled footprint-locked nave+tower+rear vestry inside outline, anchor unverified.
u/v local metres (ANG=0); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '5218e1bc-1816-422c-9665-5b20c7be3fd5', 'version': 1, 'outline': [[-95.4260505, 40.8808986], [-95.4260648, 40.8805558], [-95.4258992, 40.8805518], [-95.4258848, 40.8808946], [-95.4260505, 40.8808986]]},
]
import math, sys
from pathlib import Path
REF="83000360"; NAME="St. Patrick Church"; GERS="5218e1bc-1816-422c-9665-5b20c7be3fd5"
ANG=0; EAVE=9.0; TOTAL=23.0  # stage-5 tall battlemented tower
WALL=[0.42, 0.24, 0.18, 1]; ROOF=[0.22, 0.16, 0.14, 1]; ACCENT=[0.3, 0.42, 0.58, 1]; TEXTURE="brick"  # stage-5 dark tile roof contrasts pressed brick
ANCHOR=(-95.42597482,40.88072520)
WKB="0103000000010000000500000072fc506944db57c0cd0b0b49c1704440847e4ba544db57c0cda66d0db670444020d9b7ee41db57c08bb7dfebb570444044f751b241db57c08b1c7d27c170444072fc506944db57c0cd0b0b49c1704440"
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
    s.walls(-7.45,7.45,-19.0,13.0,0,EAVE); s.roof_gable(-7.45,7.45,-14.2,13.0,EAVE,15.0,axis="v",over=0.4)
    s.roof_gable(-7.45,2.9,-19.0,-14.2,EAVE,14.2,axis="v",over=0.35)  # front gable centred on window/pavilion, tower east
    s.walls(-7.45,7.45,13.0,19.0,0,5.2); s.roof_hip(-7.45,7.45,13.0,19.0,5.2,7.0,4.0,over=0.3)  # rear vestry
    s.walls(3.35,7.45,-19.0,-14.9,0,21.6)                   # tall narrow SE bell tower (stage-5)
    for u in (3.8,5.0,6.2,7.15): s.box(u-0.45,u+0.45,-19.3,-18.7,21.6,23.0,"wall")  # battlements S, enlarged
    for v in (-18.6,-17.4,-16.2,-15.2): s.box(7.15,7.75,v-0.45,v+0.45,21.6,23.0,"wall")  # battlements E
    for v in (-18.6,-17.4,-16.2,-15.2): s.box(3.05,3.65,v-0.45,v+0.45,21.6,23.0,"wall")  # battlements W
    s.cyl(7.45,-19.0,0.85,0,10.5,seg=14); s.cone(7.45,-19.0,1.0,10.5,12.3,seg=14)      # domed corner buttress
    s.walls(-5.6,1.6,-20.1,-19.0,0,5.4)                     # front multi-gabled entry pavilion
    s.roof_gable(-5.6,-2.2,-20.1,-19.0,5.4,7.0,axis="v",over=0.18)
    s.roof_gable(-3.7,0.3,-20.2,-19.0,5.7,7.6,axis="v",over=0.18)
    s.roof_gable(-1.2,1.6,-20.1,-19.0,5.4,7.0,axis="v",over=0.18)
    for v in (-11.0,-4.0,3.0,10.0):
        for u in (-7.75,7.75): s.box(u-0.38,u+0.38,v-0.55,v+0.55,0,7.6,"wall"); s.box(u-0.45,u+0.45,v-0.62,v+0.62,7.6,8.05,"trim")
    for u in (-8.15,8.15): s.walls(min(u,u+0.7),max(u,u+0.7),-1.5,1.5,0,4.2); s.roof_hip(min(u,u+0.7),max(u,u+0.7),-1.5,1.5,4.2,5.2,0.3,over=0.12)  # confessionals
    s.box(-2.42,-2.12,-19.3,-18.9,14.2,15.6,"trim")         # front gable cross base/finial

def openings(s):
    F=((-7.45,-19.0),(2.9,-19.0))
    G(s,F,0.5,4.0,5.9,13.0)  # large front window enlarged                                 # large front window
    PF=((-5.6,-20.1),(1.6,-20.1))
    for t in (0.22,0.5,0.78): G(s,PF,t,1.45,0.35,4.55)  # three pointed doors enlarged       # three pointed doors + fanlights
    for seg in (((-7.45,-19.0),(-7.45,13.0)),((7.45,13.0),(7.45,-14.2))):
        for t in (0.14,0.32,0.5,0.68,0.86): G(s,seg,t,1.55,2.9,8.4)  # lancets enlarged/regular  # stained-glass lancets
    TF=((3.35,-19.0),(7.45,-19.0)); TE=((7.45,-19.0),(7.45,-14.9))
    for seg in (TF,TE):
        G(s,seg,0.36,0.95,16.2,20.6); G(s,seg,0.64,0.95,16.2,20.6)  # paired belfry lancets, tall tower  # paired belfry lancets
        G(s,seg,0.5,0.9,7.0,10.2); R(s,seg,0.5,0.65,3.4,4.9); G(s,seg,0.5,0.8,11.8,14.6)
    G(s,((-7.45,19.0),(7.45,19.0)),0.5,1.6,1.6,4.4)
    for t in (0.2,0.8): R(s,((-7.45,19.0),(7.45,19.0)),t,0.9,1.5,3.4)
    s.steps(((-5.6,-20.1),(1.6,-20.1)),0.5,w=4.6,top=0.35,n=2)

def refine(s):
    s.band(-7.45,7.45,-19.0,19.0,0,1.25,mat="trim",off=0.1)    # thick stone water table / raised foundation
    s.band(-7.45,7.45,-19.0,13.0,8.55,9.0,off=0.1)            # stone cornice band
    s.band(3.35,7.45,-19.0,-14.9,15.4,15.85,off=0.12); s.band(3.35,7.45,-19.0,-14.9,20.9,21.6,off=0.16)
    s.band(-7.45,7.45,13.0,19.0,4.75,5.2,mat="wall",off=0.09)  # corbelled vestry cornice
    for i in range(6): s.seg((-7.45,-19.0),(2.9,-19.0),6.0+i*1.05,6.12+i*1.05,"trim",0.03)  # quoined front surround suggestion

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0 m, total 23.0 m from nomination/photo proportion; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix per JUDGE.md HELD pending independent re-judge; footprint/anchor caveats unchanged (see README)"}))
