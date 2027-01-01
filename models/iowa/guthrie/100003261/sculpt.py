#!/usr/bin/env python3
"""Yale High School Gymnasium, 414 Lincoln St., Yale (100003261). Evidence: Section 7 + embedded Figures 3-5 viewed (Photos PDF not digitized). 1932 round gym, ~77 ft diameter/242 ft circumference, hollow polychrome clay tile block (red/dark red/brown/yellow-brown, raked), conical tarpaper roof, NW main double door with concrete lintel '19 Yale Gym 32', ghost gabled porch outline, SE/SW/SSE single doors, blocked catwalk door SW upper, square Plexiglas windows: high rows 6 east + 6 west, stage-level south, basement south filled, no north openings, concrete crawlspace vents E/W, two square brick chimneys flanking south stage rising above roof.
Match/footprint: see README (footprintProblem recorded there, never unchecked).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[{'gersId': 'a922ef7c-70d0-4b89-ad03-7fec0f5da046', 'version': 2, 'outline': [[-94.3572406, 41.7744164], [-94.3572444, 41.7743866], [-94.3572355, 41.7743574], [-94.3572146, 41.7743318], [-94.3571841, 41.7743123], [-94.3571436, 41.7743005], [-94.3571003, 41.7742996], [-94.3570591, 41.7743098], [-94.3570249, 41.7743297], [-94.3570018, 41.7743571], [-94.3569925, 41.7743887], [-94.3569981, 41.7744208], [-94.3570179, 41.7744496], [-94.357047, 41.7744703], [-94.3570833, 41.7744831], [-94.3571232, 41.7744868], [-94.3571626, 41.7744809], [-94.3571975, 41.7744661], [-94.3572245, 41.7744439], [-94.3572406, 41.7744164]]}]
import math, sys
from pathlib import Path
REF='100003261'; NAME='Yale High School Gymnasium'; GERS='a922ef7c-70d0-4b89-ad03-7fec0f5da046'
EAVE=5.9; TOTAL=9.1
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.68, 0.72, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-94.35712082, 41.77439428)
WKB='010300000001000000140000006b73ad07dd9657c037be9b1320e3444077ab9d17dd9657c0f6baa0191fe34440185e49f2dc9657c03235ae241ee34440d729a09adc9657c05ca0ee4d1de34440ad09b31adc9657c0fdb15aaa1ce34440727ed470db9657c063635e471ce34440137937bbda9657c027a7d13f1ce344404f4f690eda9657c074fc61951ce34440e456f77ed99657c027e9503c1de344403ee7131ed99657c074f629221ee34440b51a12f7d89657c02c723e2b1fe34440fc0e8f0ed99657c0ccab843820e344408b259b61d99657c03c331c2a21e34440a208a9dbd99657c0951cc1d721e34440a8dce973da9657c000e7204322e344402529441bdb9657c083972a6222e34440ad9685c0db9657c03670ac3022e34440a12de752dc9657c02aae85b421e344401e3526c4dc9657c0198b4bfa20e344406b73ad07dd9657c037be9b1320e34440'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def _sculptor(): return UVSculptor(PTS,T,_th,gable_panel_step=1.2)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.8
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.8
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def _seg_at(deg,r=10.45):
    a=math.radians(deg); c=(r*math.cos(a),r*math.sin(a)); t=(-math.sin(a),math.cos(a))
    return ((c[0]-t[0]*1.6,c[1]-t[1]*1.6),(c[0]+t[0]*1.6,c[1]+t[1]*1.6))
def massing(s):
    s.prism([(10.4*math.cos(2*math.pi*i/36),10.4*math.sin(2*math.pi*i/36)) for i in range(36)],0,5.9,mat="wall")  # round tile-block wall, open top
    s.prism([(10.88*math.cos(2*math.pi*i/36),10.88*math.sin(2*math.pi*i/36)) for i in range(36)],5.72,6.08,mat="trim")  # eave rim/fascia ring (stage 5)
    for i in range(36):                                   # conical tarpaper roof, clearer pitch (stage 5)
        a1=2*math.pi*i/36; a2=2*math.pi*(i+1)/36
        s.B.g.triangle("roof",P(s.T(10.82*math.cos(a1),10.82*math.sin(a1)),6.02),P(s.T(10.82*math.cos(a2),10.82*math.sin(a2)),6.02),P(s.T(0,0),9.1))
    s.prism([(0.55*math.cos(2*math.pi*i/12),0.55*math.sin(2*math.pi*i/12)) for i in range(12)],8.95,9.18,mat="trim",cap="trim")  # apex cap
    s.chimney(-3.4,-7.6,4.5,8.85,w=0.42,mat="wall")       # stage-flanking brick chimneys, photo scale (stage 5)
    s.chimney(3.4,-7.6,4.5,8.85,w=0.42,mat="wall")
    for deg in (0,180):                                   # concrete crawlspace vents E/W
        a=math.radians(deg); s.box(10.2*math.cos(a)-0.45,10.2*math.cos(a)+0.45,10.2*math.sin(a)-0.45,10.2*math.sin(a)+0.45,0,0.95,"trim")
def openings(s):
    for deg in (-52,-34,-16,16,34,52,128,146,164,196,214,232):  # high square rows E (6) + W (6)
        R(s,_seg_at(deg),0.5,1.05,3.9,4.95)
    for deg in (-115,-95,-75,-55): R(s,_seg_at(deg),0.5,1.0,2.5,3.5)   # stage-level south
    for deg in (-125,-105,-85,-65,-45): R(s,_seg_at(deg),0.5,0.95,0.55,1.5,mat="trim")  # filled basement
    D(s,_seg_at(135),0.5,1.9,0.1,2.5)                     # NW main double door
    _strips(s,_seg_at(135),0.5,2.5,2.62,3.05,"trim",0.12,n=6)  # inscribed concrete lintel
    for deg in (-45,225,-70): D(s,_seg_at(deg),0.5,1.05,0.1,2.35)  # SE / SW / SSE doors
    R(s,_seg_at(218),0.5,1.05,3.3,5.3,mat="roof")         # blocked catwalk door, SW upper
def refinement(s):
    for h in (1.0,2.0,3.0,4.0,5.0,5.75):                  # tile-block coursing rings
        s.prism([(10.44*math.cos(2*math.pi*i/36),10.44*math.sin(2*math.pi*i/36)) for i in range(36)],h,h+0.07,mat="trim")
    s.prism([(10.5*math.cos(2*math.pi*i/36),10.5*math.sin(2*math.pi*i/36)) for i in range(36)],0,0.45,mat="trim")  # foundation ring
    # ghost gabled porch outline over NW entry (trim ticks only)
    _strips(s,_seg_at(135),0.5,2.9,3.25,3.38,"trim",0.1,n=6)
    s.steps(_seg_at(135),0.5,w=2.4,top=0.25,n=2)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Yale High School Gymnasium: eave 5.9 m, total 9.1 m; held pending re-judge (stage 5); footprint_problem too-small.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":'too-small'}))
