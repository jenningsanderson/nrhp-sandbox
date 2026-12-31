#!/usr/bin/env python3
"""Waveland Round Barn, Off US 20, Cushing (86001438).
Evidence: nomination Section 7 + Photos viewed (NPS cache-first). 1900 (inventory), unusual barn: large round central section 3 stories, main-entrance section with gable-roof hay dormer projecting flush with exterior walls of wing shed surrounding central section (encircling-wing type), vertical wood siding upper walls, WAVELAND sign band + small square upper windows in 1982 photo to northwest. ML footprint is rectangle around round barn, not the round plan.
Match/footprint: see README (footprintProblem evidence recorded there, never
left unchecked). Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'aeda8320-7c4a-45ec-b1ce-9561c4526e1f', 'version': 4, 'outline': [[-95.703072, 42.495988], [-95.702879, 42.495984], [-95.702872, 42.496169], [-95.703065, 42.496174], [-95.703072, 42.495988]]},
]
import math, sys
from pathlib import Path
REF="86001438"; NAME="Waveland Round Barn"; GERS="aeda8320-7c4a-45ec-b1ce-9561c4526e1f"
ANG=0; EAVE=8.0; TOTAL=11.2
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.85, 0.82, 0.72, 1]; TEXTURE="wood"
ANCHOR=(-95.702972,42.49607875)
WKB="01030000000100000005000000efaeb321ffec57c0ae9ae7887c3f4540e48233f8fbec57c06dab59677c3f45408b51d7dafbec57c0ff243e77823f4540957d5704ffec57c011902fa1823f4540efaeb321ffec57c0ae9ae7887c3f4540"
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
    # encircling wing shed (round) + 3-story round central section, shortened tiers
    s.cyl(0,0,7.4,0,3.2,mat="wall",seg=28)
    s.cone(0,0,7.55,3.2,5.6,mat="roof",seg=28)   # wing shed roof, steeper annulus
    s.cyl(0,0,5.0,0,8.0,mat="wall",seg=28)
    s.cone(0,0,5.3,8.0,11.2,mat="roof",seg=28)   # steep conical cap, not flat disc
    s.cyl(0,0,0.18,11.2,11.6,mat="trim",seg=8)
    # main-entrance section flush with wing wall (east face x=7.15 ~ wing circle), gable hay dormer
    s.walls(3.2,7.15,-3.7,-0.3,0,4.4)
    s.roof_gable(3.2,7.15,-3.7,-0.3,4.4,5.9,axis="u",over=0.22)
    s.walls(5.6,7.3,-2.7,-1.3,4.6,5.7)  # hay dormer projecting east
    s.roof_gable(5.6,7.3,-2.7,-1.3,5.7,6.5,axis="u",over=0.15)
    R(s,((7.3,-2.7),(7.3,-1.3)),0.5,0.85,4.85,5.55,mat="roof")  # hay door
    def tangent(deg,r):
        a=math.radians(deg); cx,cy=r*math.cos(a),r*math.sin(a); tx,ty=-math.sin(a),math.cos(a)
        return ((cx-tx*0.55,cy-ty*0.55),(cx+tx*0.55,cy+ty*0.55))
    for adeg in range(0,360,30):  # wing windows, regular tangent sash
        if adeg in (300,330): continue  # entrance section SE
        R(s,tangent(adeg,7.42),0.5,0.8,1.25,2.45,mat="roof")
    for adeg in range(15,360,30):  # small square upper windows
        R(s,tangent(adeg,5.02),0.5,0.65,5.95,6.65,mat="roof")
    # regular panelled barn door on entrance east face
    E=((7.15,-3.7),(7.15,-0.3))
    _strips(s,E,0.5,2.6,0.05,3.35,"trim",0.06,n=6)
    _strips(s,E,0.5,2.4,0.1,3.25,"roof",0.085,n=6)
    for h in (1.1,2.15): _strips(s,E,0.5,2.4,h,h+0.1,"trim",0.11,n=6)
    _strips(s,E,0.5,0.09,0.1,3.25,"trim",0.11,n=1)
    # flush curved WAVELAND sign band following central cylinder (SE) + letter ticks
    for adeg in range(-72,-8,9):
        seg=tangent(adeg,5.04)
        _strips(s,seg,0.5,0.82,7.0,7.72,"accent",0.07,n=2)
        _strips(s,seg,0.5,0.2,7.24,7.5,"roof",0.12,n=1)
    # vertical siding rhythm: wing + central
    for adeg in range(0,360,10):
        a=math.radians(adeg)
        u,v=7.43*math.cos(a),7.43*math.sin(a); s.box(u-0.045,u+0.045,v-0.045,v+0.045,0.6,3.2,"roof")
        u,v=5.03*math.cos(a),5.03*math.sin(a); s.box(u-0.045,u+0.045,v-0.045,v+0.045,4.1,8.0,"roof")
    s.cyl(0,0,7.45,0,0.6,mat="trim",seg=28)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Round central section 3 stories, eave 8.0 m, steep conical cap to 11.2 m; encircling wing shed 3.2 m, entrance section flush with wing wall, flush WAVELAND sign band.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix built, HELD pending independent re-judge; ML rectangle around round barn (footprintProblem in README), round plan modelled inside; anchor unverified"}))
