#!/usr/bin/env python3
"""Plymouth County Courthouse, Le Mars (81000263). Evidence: NPS nomination Text Section 7 read + Photos viewed (cache-first, paced fetch 2026-12-31, no 429). 1901-02, Emil Miller builder, Portage-entry red sandstone facing entire building, giant pedimented tetrastyle Ionic portico principal feature, clock tower/cupola removed 1932 (not modelled), aluminum sash. Photo: raised basement + two floors, four giant columns, pediment, oculi between columns, paired windows in wings, wide entrance stair, heavy cornice/parapet. Match: Top candidate 2e6f5f4d (score 34.7, dist 5.3m, 978m2, 31.3x39.5m, Overture height 10.48m) shape matches photo: main block, south-central portico projection, small north rear projection: footprintProblem none. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{'gersId': '2e6f5f4d-d2ec-4399-a8e4-6c2ce940b88d', 'version': 2, 'outline': [[-96.161626, 42.789844], [-96.161627, 42.789732], [-96.161414, 42.789731], [-96.161413, 42.789845], [-96.161322, 42.789845], [-96.161321, 42.79005], [-96.161439, 42.79005], [-96.161439, 42.790087], [-96.161581, 42.790088], [-96.161581, 42.790048], [-96.161702, 42.790049], [-96.161703, 42.789844], [-96.161626, 42.789844]]}]
import math, sys
from pathlib import Path
REF="81000263"; NAME='Plymouth County Courthouse'; GERS="2e6f5f4d-d2ec-4399-a8e4-6c2ce940b88d"
ANG=0; EAVE=11.6; TOTAL=15.0
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-96.16151400, 42.78993442)
WKB="0103000000010000000d000000bb0b9414580a58c08e78b29b19654540a3c9c518580a58c0664d2cf01565454075c7629b540a58c096d1c8e7156545408d093197540a58c05ef415a41965454005888219530a58c05ef415a4196545401dca5015530a58c0371ac05b2065454022533e04550a58c0371ac05b2065454022533e04550a58c054ff209221654540eba9d557570a58c0247b849a21654540eba9d557570a58c09622f94a20654540a96c5853590a58c0679e5c5320654540912a8a57590a58c08e78b29b19654540bb0b9414580a58c08e78b29b19654540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.2,h0-0.06,h1+0.06,"trim",0.055); _strips(s,seg,t,w,h0,h1,mat,0.08)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.105); _strips(s,seg,t,0.07,h0,h1,"trim",0.105,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.2,h0-0.03,h1+0.07,"trim",0.055); _strips(s,seg,t,w,h0,h1,"accent",0.08)
    _strips(s,seg,t,w*0.6,h1-0.8,h1-0.16,"trim",0.105)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.105,n=1)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.9
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.16)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.26,o,"trim",0.04); _strips(s,seg,t,w,h0,spring,"accent",0.08)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.92
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.08,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.105,n=1)

def massing(s):
    s.walls(-15.4,15.8,-10.0,12.7,0,11.6)             # main sandstone block
    for i in range(8): s.box(-15.4+i*3.9,-11.5+i*3.9,-10.0,12.7,11.45,11.65,"roof")  # flat roof strips
    s.walls(-5.5,6.1,12.7,17.0,0,10.4)                # north rear projection in footprint
    s.box(-5.5,6.1,12.7,17.0,10.4,10.65,"roof")
    s.box(-9.2,8.3,-17.2,-10.0,11.3,12.15,"trim")     # portico entablature, south
    s.pyramid(-0.45,-13.6,8.9,3.7,12.15,15.0,mat="wall")  # giant pediment
    for x in (-7.6,-2.7,2.2,7.1): s.column(x,-16.6,2.6,11.3,r=0.55)  # tetrastyle Ionic portico

def openings(s):
    S=((15.8,-10.0),(-15.4,-10.0)); N=((-15.4,12.7),(15.8,12.7))
    E=((15.8,-10.0),(15.8,12.7)); W=((-15.4,12.7),(-15.4,-10.0))
    for u in (-13.2,-10.6,10.8,13.4):                 # paired wing windows, photo
        t=(15.8-u)/31.2; R(s,S,t,1.25,0.7,2.5); R(s,S,t,1.25,3.6,6.4); R(s,S,t,1.25,7.6,10.4)
    for u in (-5.1,0.0,4.7):                          # centre bays behind portico + oculi
        t=(15.8-u)/31.2; R(s,S,t,1.3,3.8,6.6); R(s,S,t,1.3,7.7,10.3)
        s.win(S,t,0.95,10.55,11.4,"disc")
    D(s,S,(15.8+0.2)/31.2,1.9,2.6,5.6)
    s.steps(((-9.2,-17.2),(8.3,-17.2)),0.5,w=11.0,top=2.6,n=7)  # wide entrance stair
    for seg in (E,W):
        for t in (0.16,0.36,0.56,0.76,0.92):
            R(s,seg,t,1.3,3.6,6.4); R(s,seg,t,1.3,7.6,10.4); R(s,seg,t,1.1,0.7,2.5)
    for t in (0.12,0.28,0.72,0.88): R(s,N,t,1.3,3.6,6.4); R(s,N,t,1.3,7.6,10.4)

def refinement(s):
    s.band(-15.4,15.8,-10.0,12.7,0,2.6,mat="trim",off=0.12)   # raised basement
    for h in (2.6,6.9,10.9): s.band(-15.4,15.8,-10.0,12.7,h,h+0.34,off=0.13)
    s.band(-15.4,15.8,-10.0,12.7,11.15,11.65,off=0.30)        # heavy cornice
    for x in (-15.1,-8.9,9.3,15.5): s.box(x-0.4,x+0.4,-10.35,-9.95,2.6,11.15,"trim")  # front pilasters
    for x in (-7.6,-2.7,2.2,7.1): s.box(x-0.75,x+0.75,-17.35,-15.85,1.7,2.65,"trim")  # column pedestals

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1901-02, Emil Miller builder, Portage-entry red sandstone facing entire building, giant pedimented tetrastyle Ionic portico principal feature, clock tower/cupola removed 1932 (not ')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"held-pending-independent-judge","footprintProblem":"none"}))
