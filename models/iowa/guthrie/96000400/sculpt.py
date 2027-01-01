#!/usr/bin/env python3
"""Masonic Temple Building, 1311 N. 2nd St., Stuart (96000400). Evidence: Section 7 + Photos viewed. 1894 Merrill & Smith, wall-bearing brick 48 ft wide x 90 ft deep, 3 floors+basement, small 4th floor to clock tower, fronts south on N. 2nd at west end of half-block of brick structures (party wall east), shops ground floor, offices 2nd, Masonic lodge 3rd with 18-ft ceilings, layered front: detailed windows 1st/2nd/3rd aligned, tower over entrance/2nd windows/3rd balcony, stone cornice/lintels, metal balcony bay/cap cornice, wood+decorative-metal clock tower with 1894 date, arched leaded-glass transom with Masonic emblems, dark-green trim/sash, light warm-grey brick molding, green roof tiles, stage addition north of east half, rear plain brick.
Match/footprint: see README (footprintProblem recorded there, never unchecked).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[{'gersId': '0996536d-9cdb-426d-befa-0aaf75cfe0c2', 'version': 2, 'outline': [[-94.318946, 41.505239], [-94.319046, 41.505239], [-94.319047, 41.504987], [-94.318532, 41.504985], [-94.318531, 41.50514], [-94.318612, 41.50514], [-94.318611, 41.505188], [-94.318528, 41.505185], [-94.318528, 41.505212], [-94.318709, 41.505213], [-94.318709, 41.505205], [-94.318829, 41.505205], [-94.318829, 41.505165], [-94.318864, 41.505165], [-94.318863, 41.505291], [-94.318946, 41.505292], [-94.318946, 41.505239]]}]
import math, sys
from pathlib import Path
REF='96000400'; NAME='Masonic Temple Building'; GERS='0996536d-9cdb-426d-befa-0aaf75cfe0c2'
EAVE=13.6; TOTAL=21.5
WALL=[0.52, 0.32, 0.26, 1]; ROOF=[0.3, 0.34, 0.3, 1]; ACCENT=[0.22, 0.28, 0.34, 1]; TEXTURE='brick'
ANCHOR=(-94.31875813, 41.50517819)
WKB='0103000000010000001100000029cc7b9c699457c0f6d4eaababc04440dbfae93f6b9457c0f6d4eaababc04440c3b81b446b9457c0dcf3fc69a3c04440b0ae0ad4629457c03bfc3559a3c04440c7f0d8cf629457c062f3716da8c044403e079623649457c062f3716da8c044405649641f649457c0732a1900aac044400fb743c3629457c002b7eee6a9c044400fb743c3629457c0fcc56cc9aac0444037fc6eba659457c0cc41d0d1aac0444037fc6eba659457c04963b48eaac044400c01c0b1679457c04963b48eaac044400c01c0b1679457c0bb0a293fa9c04440cbf78c44689457c0bb0a293fa9c04440e2395b40689457c048fb1f60adc0444029cc7b9c699457c018778368adc0444029cc7b9c699457c0f6d4eaababc04440'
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

def massing(s):
    s.walls(-24.0,-9.4,-21.2,6.2,0,13.6)                  # documented 48x90 ft western block
    # low/flat roof behind parapet, not a large gable/hip (stage 5)
    s.box(-24.15,-9.25,-21.35,6.35,13.6,13.92,"roof")
    s.roof_hip(-23.6,-9.8,-20.8,5.8,13.92,14.55,7.0,over=0.1)
    s.band(-24.0,-9.4,-21.2,6.2,13.55,14.25,mat="wall",off=0.14)  # parapet
    s.walls(-15.7,-8.7,6.2,12.6,0,7.5)                    # stage addition N of east half
    s.roof_hip(-15.7,-8.7,6.2,12.6,7.5,9.0,2.2,over=0.25)
    # front centre pediment gable + clock tower
    s.B.g.triangle("wall",P(s.T(-20.2,-21.25),13.6),P(s.T(-13.2,-21.25),13.6),P(s.T(-16.7,-21.25),15.6))
    s.walls(-18.7,-14.7,-21.4,-17.4,13.6,19.55,mat="trim") # wood/decorative-metal tower
    s.band(-18.7,-14.7,-21.4,-17.4,18.15,18.45,mat="roof",off=0.14)  # belfry sill band
    s.band(-18.7,-14.7,-21.4,-17.4,19.25,19.6,mat="roof",off=0.18)   # belfry cap cornice
    s.roof_gable(-19.05,-14.35,-21.75,-17.05,19.6,21.45,axis="v",over=0.12)  # gabled belfry cap, green tiles (stage 5)
    s.column(-16.7,-19.4,21.3,22.2,r=0.06,mat="trim")     # weathervane spike
    s.box(-18.0,-15.4,-21.85,-21.2,8.9,9.15,"trim")       # 3rd-floor balcony bay slab
def openings(s):
    F=((-24.0,-21.2),(-9.4,-21.2)); W=((-24.0,6.2),(-24.0,-21.2)); N=((-9.4,6.2),(-24.0,6.2))
    for t in (0.16,0.84):                                 # shopfronts
        R(s,F,t,3.6,0.5,3.9); D(s,F,t,1.3,0.2,3.2)
    D(s,F,0.5,1.9,0.2,3.6); A(s,F,0.5,2.1,3.7,4.9)       # centre entrance + arched leaded transom
    for t in (0.14,0.30,0.70,0.86): R(s,F,t,1.25,5.6,8.3)  # 2nd-floor pivot windows
    for t in (0.42,0.58): R(s,F,t,1.25,5.6,8.3)
    for c in (0.16,0.5,0.84):                             # 3rd-floor arched triples
        for dt in (-0.055,0,0.055): A(s,F,c+dt,0.95,9.6,12.6)
    for t in (0.14,0.32,0.5,0.68,0.86):                   # west side regular arched, floor-over-floor, enlarged (stage 5)
        A(s,W,t,1.35,5.5,8.4); A(s,W,t,1.35,9.5,12.5); R(s,W,t,1.35,1.1,3.9)
    # NB visible long wall in SE render is east party wall (blank by evidence); west windows are opposite elevation
    for t in (0.25,0.5,0.75): R(s,N,t,1.2,5.4,8.0); R(s,N,t,1.2,9.4,12.0)  # rear plain
    # clock faces S + W, pale discs with hands ticks
    s.B.disc(s.T(-18.7,-21.45),s.T(-14.7,-21.45),0.5,2.9,16.85,"trim",0.1,ring=True,seg=20)
    s.B.disc(s.T(-18.75,-21.4),s.T(-18.75,-17.4),0.5,2.9,16.85,"trim",0.1,ring=True,seg=20)
    s.B.disc(s.T(-14.65,-17.4),s.T(-14.65,-21.4),0.5,2.9,16.85,"trim",0.1,ring=True,seg=20)
    _strips(s,((-18.7,-21.45),(-14.7,-21.45)),0.5,0.12,16.85,17.85,"roof",0.14,n=1)
    _strips(s,((-18.7,-21.45),(-14.7,-21.45)),0.56,1.0,16.79,16.91,"roof",0.14,n=1)
    for seg in (((-18.7,-21.45),(-14.7,-21.45)),((-18.75,-21.4),(-18.75,-17.4)),((-14.65,-17.4),(-14.65,-21.4))):
        A(s,seg,0.5,1.5,18.5,19.35,mat="roof")            # louvered belfry arches S/W/E (stage 5)
    _strips(s,((-18.7,-21.45),(-14.7,-21.45)),0.5,1.7,15.15,15.55,"roof",0.13,n=4)  # 1894 date ticks on tower
    A(s,F,0.5,1.6,13.7,15.0)                              # tower-base arched window in pediment
def refinement(s):
    for h in (4.35,5.25,9.05,13.15):                      # stone cornices/bands
        s.band(-24.0,-9.4,-21.2,6.2,h,h+0.32,mat="trim",off=0.1)
    s.band(-24.0,-9.4,-21.2,6.2,0,0.6,mat="trim",off=0.09)
    for u in (-23.6,-20.2,-13.2,-9.8): s.column(u,-21.35,4.6,13.4,r=0.24,mat="trim")  # front pilasters
    _strips(s,((-24.0,-21.2),(-9.4,-21.2)),0.5,1.6,15.65,16.05,"trim",0.12,n=4)  # 1894 date band
    s.steps(((-24.0,-21.2),(-9.4,-21.2)),0.5,w=2.6,top=0.35,n=2)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Masonic Temple Building: eave 13.6 m, total 21.5 m; held pending re-judge (stage 5); footprint_problem too-big.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":'too-big'}))
