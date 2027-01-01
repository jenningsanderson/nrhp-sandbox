#!/usr/bin/env python3
"""Masonic Opera House (73000733), 201 Barnes St., What Cheer.
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch 2026-12-31, no 429).
1893-94 opera house, appearance of three-story building 50x100 ft (15.2x30.5 m), middle story balcony level, top floor originally Masonic Temple with emblems in small decorative pediment at top, brick with Romanesque round-head windows and corbels at cornice, horizontal rock-faced stone bands dividing story heights, four front doors reconstructed, formed sheet-metal pediment/cornice. Photo: entrance (east) front with large central round arch over doors, paired rectangular windows lower, five round-arch top windows, north side round-arch upper + rectangular lower, stone bands, corbelled cornice.
Match/footprint: Footprint 31.1x14.1 m E-W rectangle vs nomination 30.5x15.2 m, point-in-footprint; front east to Barnes St per photo caption. footprintProblem: none.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures. HELD: independent judge held stage 5; stage-6 fix
pending independent re-judge (see README/JUDGE.md)."""
FOOTPRINTS=[{'gersId': '8c8d152b-cad8-4783-8d0e-20849cedad99', 'version': 4, 'outline': [[-92.354727, 41.401361], [-92.354727, 41.401489], [-92.3551, 41.401489], [-92.3551, 41.401361], [-92.354727, 41.401361]]}]
import math, sys
from pathlib import Path
REF="73000733"; NAME="Masonic Opera House"; GERS="8c8d152b-cad8-4783-8d0e-20849cedad99"
ANG=0; EAVE=12.2; TOTAL=14.8
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.26, 0.34, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-92.35491350,41.40142500)
WKB="010300000001000000050000008600e0d8b31657c0e77118cc5fb344408600e0d8b31657c0145ad6fd63b34440d0b359f5b91657c0145ad6fd63b34440d0b359f5b91657c0e77118cc5fb344408600e0d8b31657c0e77118cc5fb34440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.24,h0-0.04,h1+0.09,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    _strips(s,seg,t,w*0.7,h1-0.75,h1-0.15,"trim",0.11)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.62
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.15)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.85
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def OCC(s,seg,t,w,h):
    _strips(s,seg,t,w+0.24,h-w/2-0.1,h+w/2+0.1,"trim",0.06,n=3)
    _strips(s,seg,t,w,h-w/2,h+w/2,"accent",0.09,n=3)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    s.walls(-15.5,15.5,-7.0,7.0,0,12.2)
    s.box(-15.3,15.3,-6.8,6.8,12.2,12.5,"roof")  # flat roof behind cornice
    s.band(-15.5,15.5,-7.0,7.0,12.15,12.95,mat="wall",off=0.14)  # corbelled cornice/parapet
    s.box(15.3,15.9,-3.5,3.5,12.9,14.0,"trim")  # formed sheet-metal pediment block, front top (pale)
    s.roof_gable(15.25,15.95,-3.5,3.5,14.0,14.75,axis="u",over=0.06,mat="trim",gable="trim")
    # === STAGE2 ===
    F=((15.5,-7.0),(15.5,7.0)); N=((15.5,7.0),(-15.5,7.0)); S=((-15.5,-7.0),(15.5,-7.0)); BK=((-15.5,7.0),(-15.5,-7.0))
    # great broad arch (photo): solid arch poly, 4 white glazed doors, dark band + arched glass above
    for _i in range(9):  # arched glass as vertical strips following great-arch curve (no arch-poly fan over doors)
        _x=((_i+0.5)/9-0.5)*4.7; _top=5.4+math.sqrt(max(0.05,2.45**2-_x**2))
        _strips(s,F,0.5+_x/14,4.7/9,3.05,_top,"accent",0.1,n=1)
    for _i in range(13):  # stone arch band ticks along curve
        _a=math.pi*_i/12; _v=2.55*math.cos(_a); _h=5.4+2.55*math.sin(_a)
        s.box(15.5,15.78,_v-0.22,_v+0.22,_h-0.14,_h+0.14,"trim")
    _strips(s,F,0.5,4.35,0.25,3.05,"trim",0.14,n=4)  # four white front doors
    for _t in (0.5-4.35/14/2,0.5,0.5+4.35/14/2): _strips(s,F,_t,0.09,0.25,3.05,"accent",0.18,n=1)
    _strips(s,F,0.5,4.35,1.55,1.63,"accent",0.17,n=4)  # door glazing rails
    _strips(s,F,0.5,4.7,4.92,5.02,"trim",0.15,n=2)  # transom rail across arched glass
    for t in (0.085,0.175,0.825,0.915):  # paired rectangular windows flanking arch, two lower rows
        R(s,F,t,0.95,0.95,2.75); R(s,F,t,0.95,5.75,7.5)
    for t in (0.105,0.295,0.705,0.895): A(s,F,t,1.1,8.7,11.55)  # round-arch temple windows
    A(s,F,0.5,1.65,8.55,11.85)  # large central round-arch window
    for t in (0.20,0.80): A(s,F,t,1.05,8.7,11.55,mat="wall")  # blind brick arches between windows (photo)
    _pf=((16.02,-3.5),(16.02,3.5))
    s.win(_pf,0.5,1.05,13.0,14.05,kind="disc",mat="accent")  # central Masonic emblem in pediment
    for t in (0.18,0.82): s.win(_pf,t,0.62,13.05,13.67,kind="disc",mat="accent")  # flanking emblems
    for seg in (N,S):
        for i in range(8):
            t=0.08+i*0.12; A(s,seg,t,1.15,8.7,11.6)
            R(s,seg,t,1.05,5.7,7.5)
        for i in range(6): R(s,seg,0.12+i*0.16,1.1,1.2,3.6)
    for t in (0.3,0.7): A(s,BK,t,1.15,8.7,11.6); R(s,BK,t,1.05,1.4,3.8)
    s.steps(F,0.5,w=5.2,top=0.25,n=3)
    # === STAGE3 ===
    for h in (5.05,8.25): s.band(-15.5,15.5,-7.0,7.0,h,h+0.38,mat="trim",off=0.09)  # rock-faced stone story bands
    s.band(-15.5,15.5,-7.0,7.0,0,0.8,mat="trim",off=0.08)
    s.brackets(((15.72,-7.0),(15.72,7.0)),12.15,n=14)
    s.brackets(((15.5,7.22),(-15.5,7.22)),12.15,n=24)
    s.brackets(((-15.5,-7.22),(15.5,-7.22)),12.15,n=24)
    # stage-5 fix (same-agent review vs nomination photos)
    _strips(s,F,0.5,7.0,12.98,13.3,"trim",0.12,n=1)  # sheet-metal frieze panel under pediment emblems
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.2 m, total 14.8 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":6,"status":"held-pending-independent-rejudge","heldReason":"independent judge HELD stage 5 (see JUDGE.md); stage-6 fix applied, pending independent re-judge"}))
