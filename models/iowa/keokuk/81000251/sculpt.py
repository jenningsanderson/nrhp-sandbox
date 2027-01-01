#!/usr/bin/env python3
"""Keokuk County Courthouse (81000251), Main St., Sigourney.
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch 2026-12-31, no 429).
1909-11 Neoclassical courthouse (Wetherell & Gage), well sited on public square, each facade frontispiece with giant engaged Ionic columns set in antis above first floor, stone exterior, aluminum sash/entrance later. Photo north+west elevations: rusticated first floor, two upper floors behind giant columns, entablature/cornice, low hipped roof, central square clock tower with arched belfry openings, pyramidal spire and finial, pedimented central pavilions. Footprint shows central north/south pavilion projections.
Match/footprint: Footprint 30.4x28.4 m with central N/S projections, point-in-footprint and name match 'Keokuk County Courthouse' score 115. footprintProblem: none.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures. HELD: independent judge held stage 5; stage-6 fix
pending independent re-judge (see README/JUDGE.md)."""
FOOTPRINTS=[{'gersId': 'f26e3858-8576-4bd0-96b9-d3125070156d', 'version': 2, 'outline': [[-92.204722, 41.3333407], [-92.2047208, 41.3331376], [-92.2046532, 41.3331379], [-92.204653, 41.333112], [-92.2044342, 41.3331127], [-92.2044343, 41.3331363], [-92.2043586, 41.3331366], [-92.2043599, 41.3333384], [-92.2044316, 41.3333381], [-92.2044318, 41.333369], [-92.2046723, 41.3333681], [-92.2046721, 41.3333409], [-92.204722, 41.3333407]]}]
import math, sys
from pathlib import Path
REF="81000251"; NAME="Keokuk County Courthouse"; GERS="f26e3858-8576-4bd0-96b9-d3125070156d"
ANG=0; EAVE=13.0; TOTAL=26.3
WALL=[0.84, 0.79, 0.68, 1]; ROOF=[0.36, 0.38, 0.36, 1]; ACCENT=[0.28, 0.36, 0.42, 1]; TEXTURE="ashlar"
ANCHOR=(-92.20454532,41.33323903)
WKB="0103000000010000000d00000064b14d2a1a0d57c07f7676e8aaaa4440e73345251a0d57c0b288bc40a4aa44406441bc09190d57c070c74043a4aa4440cf81e508190d57c0dcf3fc69a3aa4440c5cb2e73150d57c0ee30dc6fa3aa4440902b9a73150d57c023ced435a4aa444002ea1736140d57c0e20c5938a4aa444049c78b3b140d57c020402bd5aaaa444037114768150d57c06101a7d2aaaa4440cbd01d69150d57c00740dcd5abaa44406ab9d859190d57c0cc834fceabaa4440d5f90159190d57c0a9f523eaaaaa444064b14d2a1a0d57c07f7676e8aaaa4440"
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

    s.walls(-14.6,15.5,-11.2,11.0,0,13.0)
    s.walls(-10.4,9.4,11.0,14.25,0,13.5)  # north pavilion
    s.walls(-8.9,9.2,-14.0,-11.2,0,13.5)  # south pavilion
    s.walls(15.5,16.35,-6.2,6.2,0,13.5)  # east frontispiece projection (each facade, photo/text)
    s.walls(-15.45,-14.6,-6.2,6.2,0,13.5)  # west frontispiece projection
    s.roof_hip(-14.6,15.5,-11.2,11.0,13.0,15.15,6.5,over=0.15)  # low hip, tight eaves (no dark slab overhang)
    s.roof_gable(-10.4,9.4,10.6,14.25,13.5,15.2,axis="v",over=0.15)  # north pavilion roof
    s.roof_gable(-8.9,9.2,-14.0,-10.8,13.5,15.2,axis="v",over=0.15)  # south pavilion roof
    # explicit pediment triangles on all four pavilions
    s.B.g.triangle("trim",P(s.T(-6.2,14.38),13.5),P(s.T(5.4,14.38),13.5),P(s.T(-0.4,14.38),15.55))
    s.B.g.triangle("trim",P(s.T(5.6,-14.13),13.5),P(s.T(-5.8,-14.13),13.5),P(s.T(-0.1,-14.13),15.55))
    s.B.g.triangle("trim",P(s.T(16.48,-6.2),13.5),P(s.T(16.48,6.2),13.5),P(s.T(16.48,0),15.35))
    s.B.g.triangle("trim",P(s.T(-15.58,6.2),13.5),P(s.T(-15.58,-6.2),13.5),P(s.T(-15.58,0),15.35))
    s.walls(-1.7,2.5,-2.1,2.1,13.2,18.4)  # central tower shaft, narrower/taller
    s.walls(-1.35,2.15,-1.75,1.75,18.4,21.1)  # clock/belfry stage
    s.band(-1.35,2.15,-1.75,1.75,20.85,21.2,mat="trim",off=0.14)
    s.pyramid(0.4,0,2.35,2.35,21.1,25.3,mat="roof")  # tall pyramidal spire
    s.box(0.33,0.47,-0.07,0.07,25.3,26.3,"trim")  # finial
    # === STAGE2 ===
    N=((-10.4,14.25),(9.4,14.25)); S=((9.2,-14.0),(-8.9,-14.0)); E=((15.5,-11.2),(15.5,11.0)); W=((-14.6,11.0),(-14.6,-11.2))
    for seg,ts in ((N,(0.12,0.31,0.5,0.69,0.88)),(S,(0.12,0.31,0.5,0.69,0.88)),(E,(0.16,0.38,0.62,0.84)),(W,(0.16,0.38,0.62,0.84))):
        for t in ts:
            R(s,seg,t,1.25,5.3,8.4); R(s,seg,t,1.25,9.2,12.2); R(s,seg,t,1.15,1.3,3.7)
    D(s,N,0.5,2.0,0.5,3.9); D(s,S,0.5,2.0,0.5,3.9)
    for u in (-7.5,-3.8,0.0,3.8,7.5):  # giant engaged Ionic columns, N/S frontispieces
        s.column(u-0.5,14.55,4.6,12.75,r=0.46); s.column(u+0.15,-14.3,4.6,12.75,r=0.46)
    for v in (-6.5,-2.2,2.2,6.5):  # E/W frontispieces (applied, no footprint projection)
        s.column(16.65,v,4.6,12.75,r=0.46); s.column(-15.75,v,4.6,12.75,r=0.46)  # on E/W projections
    TN=((-1.35,1.75),(2.15,1.75)); TS=((2.15,-1.75),(-1.35,-1.75)); TE=((2.15,-1.75),(2.15,1.75)); TW=((-1.35,1.75),(-1.35,-1.75))
    for seg in (TN,TS,TE,TW):
        s.win(seg,0.5,1.35,19.25,20.6,kind="disc",mat="trim")  # clock face high in belfry stage
        A(s,seg,0.5,0.8,15.6,18.15)  # tall narrow belfry slit below clock
    s.steps(N,0.5,w=4.4,top=0.5,n=4); s.steps(S,0.5,w=4.4,top=0.5,n=4)
    # === STAGE3 ===
    s.band(-14.6,15.5,-11.2,11.0,0,4.35,mat="trim",off=0.06)  # rusticated first floor read
    s.band(-14.6,15.5,-11.2,11.0,12.65,13.35,mat="trim",off=0.12)  # entablature
    s.band(-10.4,9.4,11.0,14.25,12.95,13.6,mat="trim",off=0.12)
    s.band(-8.9,9.2,-14.0,-11.2,12.95,13.6,mat="trim",off=0.12)
    s.band(-1.7,2.5,-2.1,2.1,18.15,18.5,mat="trim",off=0.12)
    s.band(-14.6,15.5,-11.2,11.0,4.35,4.72,mat="trim",off=0.1)
    for seg in (((-14.6,11.0),(15.5,11.0)),((15.5,-11.2),(-14.6,-11.2))):
        for i in range(4): s.seg(seg[0],seg[1],0.8+i*0.95,0.9+i*0.95,"roof",0.03)  # rustication joints
    # stage-5 fix (same-agent review vs nomination photos)
    for u,v in ((-1.7,-2.1),(2.5,-2.1),(-1.7,2.1),(2.5,2.1)): s.box(u-0.14,u+0.14,v-0.14,v+0.14,13.2,18.4,"trim")  # tower corner pilasters
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0 m, total 26.3 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":6,"status":"held-pending-independent-rejudge","heldReason":"independent judge HELD stage 5 (see JUDGE.md); stage-6 fix applied, pending independent re-judge"}))
