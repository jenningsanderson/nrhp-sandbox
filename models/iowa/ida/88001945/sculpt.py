#!/usr/bin/env python3
"""Warnock, Dr. Francis B., House, 201 Maple St., Battle Creek (88001945).
Evidence: nomination Section 7 + Photos viewed (NPS cache-first). 1899 Barber-influenced Queen Anne/Colonial Revival, 64x38.5 ft (19.5x11.7 m) 2.5-story, hipped roof with 3 gabled sections, irregular rectangular plan, clapboard, Sioux Falls red granite foundation, wood shingle curving gable ends, cresting at gable apexes, round porch turret + polygonal tower behind it, wraparound porch round columns, 2 large Palladian windows sawtooth dentils/keystone/Corinthian pilasters/leaded glass, dentils, ribbonwork over porch entry. Photos 1 east front+turret, 2 north gable, 3 west rear, 4 south side+garage (garage noncontributing, not modelled).
Match/footprint: see README (footprintProblem evidence recorded there, never
left unchecked). Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'de808470-e0a0-4c7b-84e3-f1aaf3cb6acb', 'version': 2, 'outline': [[-95.600521, 42.315858], [-95.6007495, 42.3158621], [-95.6007534, 42.315743], [-95.6005249, 42.3157388], [-95.600521, 42.315858]]},
]
import math, sys
from pathlib import Path
REF="88001945"; NAME="Warnock, Dr. Francis B., House"; GERS="de808470-e0a0-4c7b-84e3-f1aaf3cb6acb"
ANG=0; EAVE=7.9; TOTAL=15.6
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.32, 0.4, 0.46, 1]; TEXTURE="wood"
ANCHOR=(-95.6006372,42.31580047)
WKB="01030000000100000005000000ebe3a1ef6ee657c00917f2086e284540a8e507ae72e657c0dfc5562b6e2845407e7d63be72e657c0707841446a284540c17bfdff6ee657c0050a06216a284540ebe3a1ef6ee657c00917f2086e284540"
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
    r=w/2; spring=h1-r*0.55
    L0=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(7):  # arched hoodmold as regular strips, no fan streaks
        x=((i+0.5)/7-0.5)*(w+0.3); top=spring+math.sqrt(max(0.01,(r+0.15)**2-x*x))*0.82+0.08
        _strips(s,seg,t+x/L0,(w+0.3)/7,h0-0.05,top,"trim",0.045,n=1)
    _strips(s,seg,t,w,h0,spring,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # main block inside footprint (19.2x13.2): porch wraps east front + south
    s.walls(-9.4,6.8,-4.6,6.4,0,7.9)
    s.roof_hip(-9.4,6.8,-4.6,6.4,7.9,10.9,4.6,over=0.4)
    # three gabled sections with shingled gable ends
    s.walls(3.8,6.8,1.4,6.4,7.9,8.6); s.roof_gable(3.8,6.8,1.4,6.4,8.6,10.6,axis="u",over=0.3,gable="roof")
    s.walls(-5.5,-0.5,-4.6,-1.6,7.9,8.6); s.roof_gable(-5.5,-0.5,-4.6,-1.6,8.6,10.4,axis="v",over=0.3,gable="roof")
    s.walls(-6.5,-1.5,3.4,6.4,7.9,8.6); s.roof_gable(-6.5,-1.5,3.4,6.4,8.6,10.4,axis="v",over=0.3,gable="roof")
    # polygonal tower behind round porch turret, SE corner, tall cone spire
    s.cyl(6.6,-4.4,2.1,0,10.6,mat="wall",seg=8)
    s.cone(6.6,-4.4,2.45,10.6,15.0,mat="roof",seg=8)
    s.cyl(6.6,-4.4,0.14,15.0,15.6,mat="trim",seg=8)
    # wraparound porch east+south, round turret integrated into porch corner
    s.box(6.8,9.4,-6.4,6.4,0,0.85,"trim"); s.box(-2.0,9.4,-6.4,-4.6,0,0.85,"trim")
    s.roof_shed_u(6.7,9.5,-6.5,6.5,4.15,3.65,over=0.12)
    s.roof_shed_v(-2.1,9.5,-6.5,-4.5,3.65,4.15,over=0.12)
    s.cyl(8.3,-5.3,1.7,0,3.65,mat="trim",seg=16); s.cone(8.3,-5.3,1.95,3.65,5.4,mat="roof",seg=16)
    for v in (-3.5,-0.5,2.5,5.8): s.column(9.15,v,0.85,3.7,r=0.15)
    for u in (-1.0,2.0,5.0): s.column(u,-6.15,0.85,3.7,r=0.15)
    s.chimney(-8.2,4.5,9.2,11.2,w=0.55,mat="wall")
    E=((6.8,-4.6),(6.8,6.4)); S=((-9.4,-4.6),(4.5,-4.6)); N=((6.8,6.4),(-9.4,6.4)); W=((-9.4,6.4),(-9.4,-4.6))
    D(s,E,0.62,1.25,0.85,3.5)
    _strips(s,E,0.62,2.3,3.72,4.02,"trim",0.1,n=6)  # ribbonwork over porch entry
    for i in range(7): _strips(s,E,0.62+(i-3)*0.028,0.14,3.78,3.96,"accent",0.14,n=1)
    # two Palladian windows: arched centre + sidelights + pilasters + dentils
    for seg,t in ((E,0.3),(S,0.62)):
        A(s,seg,t,1.25,4.9,7.6)
        L=11.0 if seg is E else 13.9
        for d in (-1.05,1.05):
            R(s,seg,t+d/L,0.6,5.2,7.0)
            _strips(s,seg,t+d*1.45/L,0.18,4.9,7.6,"trim",0.09,n=1)  # pilaster
        for i in range(9): _strips(s,seg,t+(i-4)*0.24/L,0.13,7.68,7.86,"trim",0.1,n=1)  # dentils
    for t in (0.15,0.85): R(s,E,t,1.0,1.5,3.6); R(s,E,t,1.0,5.0,7.3)
    for t in (0.15,0.38,0.85): R(s,S,t,1.0,1.5,3.6); R(s,S,t,1.0,5.0,7.3)
    for t in (0.2,0.45,0.7,0.9): R(s,N,t,1.0,1.5,3.6); R(s,N,t,1.0,5.0,7.3)
    for t in (0.3,0.7): R(s,W,t,1.0,1.5,3.6); R(s,W,t,1.0,5.0,7.3)
    for adeg in (300,340,20):  # tower sash, tangent segments
        a=math.radians(adeg); cx,cy=6.6+2.12*math.cos(a),-4.4+2.12*math.sin(a); tx,ty=-math.sin(a),math.cos(a)
        seg=((cx-tx*0.55,cy-ty*0.55),(cx+tx*0.55,cy+ty*0.55))
        R(s,seg,0.5,0.85,5.1,7.4); R(s,seg,0.5,0.85,8.6,10.1)
    for adeg in (270,315,0):  # turret sash
        a=math.radians(adeg); cx,cy=8.3+1.72*math.cos(a),-5.3+1.72*math.sin(a); tx,ty=-math.sin(a),math.cos(a)
        R(s,((cx-tx*0.5,cy-ty*0.5),(cx+tx*0.5,cy+ty*0.5)),0.5,0.75,1.4,3.1)
    s.dormer(0.5,6.4,"N",8.2,w=1.3,h=1.4,depth=1.4)
    s.steps(E,0.62,w=2.0,top=0.85,n=3)
    # red granite foundation, clapboard lines, dentil eave band, gable cresting, porch rail
    s.band(-9.4,6.8,-4.6,6.4,0,0.85,mat="roof",off=0.09)
    for seg in (E,((-9.4,-4.6),(4.5,-4.6))):
        for i in range(8): s.seg(seg[0],seg[1],1.2+i*0.85,1.26+i*0.85,"trim",0.025)
        s.brackets(seg,7.9,n=16)
    for u,v in ((6.8,3.9),(-3.0,-4.6),(-4.0,6.4)):  # cresting finials at gable apexes
        s.box(u-0.09,u+0.09,v-0.09,v+0.09,10.4,11.05,"trim")
        s.box(u-0.55,u+0.55,v-0.07,v+0.07,10.42,10.58,"trim")
    s.rail(((9.15,-3.5),(9.15,5.8)),0.85,1.75,n=18)
    s.rail(((-1.0,-6.15),(5.0,-6.15)),0.85,1.75,n=12)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2.5-story house eave 7.9 m, hipped roof + shingled gables with cresting to 10.9 m, polygonal tower tall cone spire to 15.6 m, wraparound porch with integrated round turret.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix built, HELD pending independent re-judge; assumptive match verified by name Inn At Battle Creek + 19.5x11.7m dimensions vs footprint; anchor unverified"}))
