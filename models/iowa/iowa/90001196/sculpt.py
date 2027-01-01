#!/usr/bin/env python3
"""Ladora Savings Bank (90001196), 811 Pacific St., Ladora.
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch 2026-12-31, no 429).
1920 Classical Revival, two-story 35x55 ft (10.7x16.8 m) full basement, north side of Pacific St (front south), buff brick with limestone trim, Greek-temple/strong-box form, distyle-in-antis entry: two fluted Doric columns flanked by oversized brick corner pilasters, limestone frieze with guttae/triglyphs, flat concrete roof behind parapet, chimney and side entrance on west side, steel sash. Photos: front with columns/central tall window, front+side (5 upper side windows, lower side windows), side detail.
Match/footprint: Footprint rotated rectangle 9.1x16.1 m vs nomination 10.7x16.8 m: width short, axis/front south converge; modelled inside footprint width. footprintProblem: too-small.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures. HELD: independent judge held stage 5; stage-6 fix
pending independent re-judge (see README/JUDGE.md)."""
FOOTPRINTS=[{'gersId': '40f69f4a-91c6-4796-9e82-adbf35bb2bc6', 'version': 1, 'outline': [[-92.1840075, 41.7549802], [-92.1839511, 41.7548406], [-92.1838466, 41.7548641], [-92.1839029, 41.7550037], [-92.1840075, 41.7549802]]}]
import math, sys
from pathlib import Path
REF="90001196"; NAME="Ladora Savings Bank"; GERS="40f69f4a-91c6-4796-9e82-adbf35bb2bc6"
ANG=16.5; EAVE=8.6; TOTAL=9.9
WALL=[0.8, 0.7, 0.54, 1]; ROOF=[0.42, 0.4, 0.36, 1]; ACCENT=[0.26, 0.34, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-92.18392703,41.75492215)
WKB="0103000000010000000500000000ae64c7c60b57c05310f230a3e044400ca4d5dac50b57c0b558e59d9ee04440c59e8724c40b57c0553607639fe04440ef48ab10c50b57c0f4ed13f6a3e0444000ae64c7c60b57c05310f230a3e04440"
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

    s.walls(-4.6,4.6,-8.0,8.0,0,8.6)
    s.box(-4.35,4.35,-7.75,7.75,8.6,8.85,"roof")  # flat concrete roof behind parapet
    # solid limestone parapet (boxes, not panelized band/fence) + cap + raised front panel (photo p.1)
    s.box(-4.75,4.75,-8.18,-7.82,8.55,9.18,"wall"); s.box(-4.75,4.75,7.82,8.18,8.55,9.18,"wall")
    s.box(-4.78,-4.42,-8.0,8.0,8.55,9.18,"wall"); s.box(4.42,4.78,-8.0,8.0,8.55,9.18,"wall")
    s.box(-4.85,4.85,-8.28,-7.72,9.18,9.34,"trim"); s.box(-4.85,4.85,7.72,8.28,9.18,9.34,"trim")
    s.box(-4.88,-4.32,-8.1,8.1,9.18,9.34,"trim"); s.box(4.32,4.88,-8.1,8.1,9.18,9.34,"trim")
    s.box(-3.3,3.3,-8.22,-7.86,9.34,9.72,"wall"); s.box(-3.45,3.45,-8.3,-7.78,9.72,9.86,"trim")  # raised central front parapet
    # west side-entrance annex (photo p.1, outside too-small footprint)
    s.walls(-6.35,-4.6,-8.0,-5.1,0,3.35); s.box(-6.5,-4.45,-8.15,-4.95,3.35,3.62,"trim")
    _strips(s,((-6.35,-8.0),(-4.6,-8.0)),0.5,1.0,0.25,2.55,"trim",0.12,n=2)  # annex white door, front
    R(s,((-6.35,-5.1),(-6.35,-8.0)),0.5,0.85,1.15,2.6)
    s.box(-4.6,-3.55,-8.35,-7.9,0,8.6,"wall"); s.box(3.55,4.6,-8.35,-7.9,0,8.6,"wall")  # corner pilasters
    # === STAGE2 ===
    F=((-4.6,-8.0),(4.6,-8.0)); E=((4.6,-8.0),(4.6,8.0)); W=((-4.6,8.0),(-4.6,-8.0)); BK=((4.6,8.0),(-4.6,8.0))
    for u in (-1.65,1.65): s.column(u,-8.45,0.55,7.85,r=0.42)  # fluted Doric columns (distyle in antis)
    s.box(-2.35,2.35,-8.75,-8.05,7.85,8.55,"trim")  # entablature over entry
    D(s,F,0.5,1.9,0.55,3.6)
    R(s,F,0.5,2.3,4.6,7.6)  # tall central window above entry
    for t in (0.14,0.86):
        R(s,F,t,1.05,1.6,3.9); R(s,F,t,1.05,4.9,7.5)
    for seg in (E,W):
        for t in (0.16,0.34,0.52,0.70,0.88): R(s,seg,t,1.15,4.9,7.6)
        for t in (0.24,0.52,0.80): R(s,seg,t,1.05,1.5,3.8)
    D(s,W,0.72,1.05,0.4,2.9)  # west side entrance
    for t in (0.3,0.7): R(s,BK,t,1.1,4.9,7.5)
    s.steps(F,0.5,w=4.6,top=0.55,n=4)
    s.chimney(-4.85,5.2,0,10.4,w=0.85,mat="wall")  # west chimney
    # === STAGE3 ===
    s.band(-4.6,4.6,-8.0,8.0,7.95,8.55,mat="trim",off=0.09)  # limestone frieze
    _strips(s,F,0.5,6.6,8.02,8.5,"trim",0.13,n=1)  # limestone inscription frieze panel
    for i in range(11):  # inscription letter ticks
        u=-2.75+i*0.55; s.box(u-0.09,u+0.09,-8.3,-8.14,8.16,8.38,"accent")
    s.band(-4.6,4.6,-8.0,8.0,4.25,4.5,mat="trim",off=0.07)
    s.band(-4.6,4.6,-8.0,8.0,0,0.55,mat="trim",off=0.08)
    for u in (-1.65,1.65):
        s.box(u-0.55,u+0.55,-9.0,-7.9,0.35,0.62,"trim"); s.box(u-0.55,u+0.55,-9.0,-7.9,7.55,7.88,"trim")  # column bases/capitals
    # stage-5 fix (same-agent review vs nomination photos)
    s.box(-3.4,3.4,-9.15,-8.0,0,0.32,"trim")  # limestone entry platform
    for u0,u1 in ((-4.6,-3.55),(3.55,4.6)):  # plain brick pilasters: trim base + capital only, no triangular face strip
        s.box(u0-0.06,u1+0.06,-8.42,-7.9,0,0.6,"trim"); s.box(u0-0.06,u1+0.06,-8.42,-7.9,7.55,7.92,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6 m, total 9.9 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":6,"status":"held-pending-independent-rejudge","heldReason":"independent judge HELD stage 5 (see JUDGE.md); stage-6 fix applied, pending independent re-judge"}))
