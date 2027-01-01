#!/usr/bin/env python3
"""Lenox Township Church of the New Jersalem (83000370), S of Norway, Norway.
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch 2026-12-31, no 429).
40x28 ft (12.2x8.5 m) rectangular frame church, gable roof, projecting square bell tower 10x10 ft centered on east end, entrance east, clapboard, bullseye window with rounded hood above entrance (later filled), tower recessed upper stage capped by concave hip roof, paired round-arch louvered belfry windows separated by mullions each side, broad curved arches over entrance and ground windows, two-light transom, four narrow double-hung windows symmetrically on each side (photo north elevation), west interior brick chimney between two attic windows, cement steps. Photos: east elevation, east+south, east+north.
Match/footprint: Footprint 14.2x9.5 m E-W rectangle includes nave+tower projection, ~1 m ML width inflation vs 12.2x8.5 m nave; axis/entrance east converge. footprintProblem: none (close enough to build on).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures. HELD: independent judge held stage 5; stage-6 fix
pending independent re-judge (see README/JUDGE.md)."""
FOOTPRINTS=[{'gersId': 'c8b5113c-2269-43d0-8bd7-d71f9def9308', 'version': 4, 'outline': [[-91.9287852, 41.8473375], [-91.9287829, 41.8472516], [-91.928614, 41.847254], [-91.9286162, 41.8473399], [-91.9287852, 41.8473375]]}]
import math, sys
from pathlib import Path
REF="83000370"; NAME="Lenox Township Church of the New Jersalem"; GERS="c8b5113c-2269-43d0-8bd7-d71f9def9308"
ANG=0; EAVE=4.3; TOTAL=11.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.3, 0.38, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-91.92869957,41.84729575)
WKB="0103000000010000000500000090c07a3771fb56c05396218e75ec44406125d52d71fb56c0e9bd8cbd72ec4440e5266a696efb56c0ddb3aed172ec44404a62a4726efb56c0478c43a275ec444090c07a3771fb56c05396218e75ec4440"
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

    s.walls(-6.8,4.6,-4.25,4.25,0,4.3)
    s.roof_gable(-6.8,4.6,-4.25,4.25,4.3,6.9,axis="u",over=0.35)
    s.walls(4.6,7.0,-1.55,1.55,0,7.6)  # projecting east tower, lower stage
    s.walls(4.85,6.85,-1.3,1.3,7.6,9.6)  # recessed belfry stage
    s.roof_hip(4.7,7.0,-1.45,1.45,9.6,10.05,0.38,over=0.22)  # concave hip: flared shallow skirt
    s.roof_hip(5.08,6.62,-1.07,1.07,10.05,11.05,0.72,over=0.02)  # concave hip: steep upper stage
    s.box(5.78,5.92,-0.07,0.07,11.0,11.35,"trim")
    # === STAGE2 ===
    E=((7.0,-1.55),(7.0,1.55)); BE=((6.85,-1.3),(6.85,1.3)); BN=((4.85,1.3),(6.85,1.3)); BS=((6.85,-1.3),(4.85,-1.3))
    # paired white doors under broad segmental-arch dark transom (photo p.1);
    # solid arch poly + door strips, no A() trim fan / triangular infill
    _arch=[(-.5,2.72),(.5,2.72)]+[(0.5*math.cos(math.pi*i/10),2.72+0.78*math.sin(math.pi*i/10)) for i in range(1,10)]
    s.B.poly(s.T(*E[0]),s.T(*E[1]),0.5,2.05,_arch,"trim",0.07)
    s.B.poly(s.T(*E[0]),s.T(*E[1]),0.5,1.85,_arch,"accent",0.11)
    _strips(s,E,0.5,1.85,0.35,2.72,"trim",0.12,n=2)  # paired white door leaves
    _strips(s,E,0.5,0.07,0.35,2.72,"accent",0.16,n=1)
    s.win(E,0.5,0.95,4.92,5.88,kind="disc",mat="wall")  # filled round bullseye, pale, ringed
    for _i in range(5):  # rounded hood ticks over bullseye
        _a=math.pi*(0.15+0.175*_i); _v=0.62*math.cos(_a); _h=5.4+0.62*math.sin(_a)
        s.box(7.0,7.1,_v-0.13,_v+0.13,_h-0.05,_h+0.05,"trim")
    for seg in (BE,BN,BS):
        A(s,seg,0.32,0.62,7.95,9.35,mat="roof"); A(s,seg,0.68,0.62,7.95,9.35,mat="roof")  # paired louvered arches
    N=((4.6,4.25),(-6.8,4.25)); S=((-6.8,-4.25),(4.6,-4.25)); W=((-6.8,4.25),(-6.8,-4.25))
    for seg in (N,S):
        for t in (0.16,0.39,0.62,0.85): A(s,seg,t,0.66,1.35,3.35)  # narrow side sash (photo)
    for t in (0.3,0.7): R(s,W,t,0.7,4.7,5.9)  # west attic windows flanking chimney
    s.chimney(-6.55,0,5.6,7.6,w=0.55,mat="accent")
    s.steps(E,0.5,w=2.2,top=0.35,n=3)
    # === STAGE3 ===
    for seg in (((-6.8,4.25),(4.6,4.25)),((4.6,-4.25),(-6.8,-4.25)),((7.0,1.55),(7.0,-1.55))):
        for i in range(5): s.seg(seg[0],seg[1],0.75+i*0.72,0.82+i*0.72,"roof",0.025)  # clapboard lines
    s.band(-6.8,4.6,-4.25,4.25,0,0.45,mat="trim",off=0.07)
    s.band(4.6,7.0,-1.55,1.55,7.35,7.62,mat="trim",off=0.09)
    s.band(4.85,6.85,-1.3,1.3,9.38,9.62,mat="trim",off=0.09)
    s.band(4.6,7.0,-1.55,1.55,4.05,4.28,mat="trim",off=0.07)
    # stage-5 fix (same-agent review vs nomination photos)
    for v in (-1.55,1.55): s.box(6.92,7.08,v-0.09,v+0.09,0,7.6,"trim")  # tower corner boards
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3 m, total 11.2 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":6,"status":"held-pending-independent-rejudge","heldReason":"independent judge HELD stage 5 (see JUDGE.md); stage-6 fix applied, pending independent re-judge"}))
