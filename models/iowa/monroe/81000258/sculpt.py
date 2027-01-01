#!/usr/bin/env python3
"""Monroe County Courthouse (81000258), Main St., Albia.
Evidence: NPS nomination Text read + Photos viewed (cache-first iowa nps-cache; fetched paced sequential 2026-12-31, no 429; Hayesville photos in Text PDF, Photos PDF not digitized).
1902 courthouse, O.O. Smith architect, neoclassical derived with heavy rock-faced Richardsonian Romanesque stone exterior, clock tower with lowered roof (original spire lost, tower appears vestigial), large round-arched window above main entrance with modified Gibbs surround and decorative side panels with triangular lights, aluminium sash replacements, portion of arched window filled. Photo north elevation: symmetrical stone facade, central pedimented pavilion with paired columns, great arched window, entrance below, flanking window bays over raised basement, hip/flat roof, chimney, square clock tower behind pediment with paired arched openings and clock face under low gable cap.
Match/footprint: Footprint 13.7x15.1 m, area 183 m2 is a fragment of the courthouse roof/block (ML split); true block modelled at photo proportions (~28x20 m) centred on anchor. footprintProblem: too-small.
Sculpt origin = footprint ring vertex-mean anchor (-92.80743766666667, 41.02923066666667). No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{"gersId": "8e76dc46-1648-43e0-8fa3-5516f2d91c1a", "version": 4, "outline": [[-92.80746, 41.029295], [-92.80746, 41.029239], [-92.807508, 41.029239], [-92.807508, 41.029158], [-92.807345, 41.029158], [-92.807345, 41.029295], [-92.80746, 41.029295]]}]
REF="81000258"; NAME="Monroe County Courthouse"; GERS="8e76dc46-1648-43e0-8fa3-5516f2d91c1a"
EAVE=11.2; TOTAL=19.5
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.24, 0.3, 0.38, 1]; TEXTURE="stone"
ANCHOR=(-92.80743767,41.02923067)

import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
_kx=111320*math.cos(math.radians(ANCHOR[1]))
PTS=[[(lon-ANCHOR[0])*_kx,(lat-ANCHOR[1])*110540] for lon,lat in FOOTPRINTS[0]["outline"][:-1]]
T,_th=uv_transform(0)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06); _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11); _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.24,h0-0.04,h1+0.09,"trim",0.06); _strips(s,seg,t,w,h0,h1,"accent",0.085)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    _strips(s,seg,t,w*0.7,h1-0.75,h1-0.15,"trim",0.11)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.62
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.15)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.85
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def G(s,seg,t,w,h0,h1):  # tall Gothic lancet, pointed via stacked narrowing strips
    _strips(s,seg,t,w+0.24,h0-0.07,h1-0.5,"trim",0.06); _strips(s,seg,t,w,h0,h1-0.55,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i,ww in enumerate((w*0.82,w*0.55,w*0.26)):
        _strips(s,seg,t,ww,h1-0.55+i*0.18,h1-0.37+i*0.18,"accent",0.085,n=3)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def OCC(s,seg,t,w,h):
    _strips(s,seg,t,w+0.24,h-w/2-0.1,h+w/2+0.1,"trim",0.06,n=3); _strips(s,seg,t,w,h-w/2,h+w/2,"accent",0.09,n=3)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # stage 1: true-proportion massing centred on anchor (footprint is a fragment): stone block, north pediment pavilion, clock tower
    s.walls(-14,14,-10,10,0,11.2)
    s.roof_hip(-14,14,-10,10,11.2,12.85,inset=5.0,over=0.55)  # stage5: lighter hip, longer ridge (was heavy slab)
    s.walls(-5.2,5.2,10,11.1,0,11.2)  # central north pavilion
    s.roof_gable(-5.6,5.6,9.7,11.35,11.2,13.55,axis="v",over=0.18)  # pediment facing north
    s.walls(-2.6,2.6,-1.5,3.7,11.0,17.6)  # square clock tower behind pediment, lowered roof
    s.roof_gable(-2.95,2.95,-1.85,4.05,17.6,19.5,axis="u",over=0.22)
    s.chimney(11.5,4.5,11.8,14.6,w=1.05)
    # === STAGE2 ===
    N=((14,10),(-14,10)); S=((-14,-10),(14,-10)); E=((14,-10),(14,10)); W=((-14,10),(-14,-10)); PN=((5.2,11.1),(-5.2,11.1))
    A(s,PN,0.5,3.4,5.1,9.9)  # large round-arched window above main entrance, Gibbs surround
    for t in (0.22,0.78):
        R(s,PN,t,0.62,5.6,7.4); R(s,PN,t,0.62,8.0,9.5)  # decorative side panels
    D(s,PN,0.5,1.9,0.9,4.15)  # main entrance
    _strips(s,PN,0.5,2.2,4.25,4.85,"accent",0.1,n=5)  # transom grille
    s.steps(PN,0.5,w=4.4,top=0.9,n=4)
    for u in (-4.3,-3.35,3.35,4.3): s.column(u,11.5,0.9,10.9,r=0.42)  # stage5: paired pavilion columns, stronger
    s.band(-5.2,5.2,10,11.1,10.55,11.2,mat="trim",off=0.14)  # pavilion entablature under pediment
    for t in (0.1,0.2,0.8,0.9):
        R(s,N,t,1.35,7.6,10.15); R(s,N,t,1.35,4.35,6.7); R(s,N,t,1.15,1.15,3.1)
    for seg in (E,W):
        for t in (0.18,0.38,0.62,0.82):
            R(s,seg,t,1.3,7.6,10.15); R(s,seg,t,1.3,4.35,6.7); R(s,seg,t,1.1,1.15,3.1)
    for t in (0.14,0.3,0.5,0.7,0.86):
        R(s,S,t,1.3,7.6,10.15); R(s,S,t,1.3,4.35,6.7)
    D(s,S,0.5,1.6,0.9,3.9)
    TN=((2.6,3.7),(-2.6,3.7))
    OCC(s,TN,0.5,2.15,16.4)  # stage5: larger clock face, north
    for t in (0.32,0.68): A(s,TN,t,0.95,12.7,14.9)  # paired arched tower openings below clock
    for seg in (((2.6,-1.5),(2.6,3.7)),((-2.6,3.7),(-2.6,-1.5)),((-2.6,-1.5),(2.6,-1.5))):
        OCC(s,seg,0.5,1.7,16.35); A(s,seg,0.5,1.05,12.7,14.9)
    OCC(s,PN,0.5,1.15,12.15)  # pediment lunette
    # === STAGE3 ===
    s.band(-14,14,-10,10,0,1.15,mat="trim",off=0.14)  # stage5: raised rock-faced basement, articulated
    s.band(-14,14,-10,10,1.15,1.38,mat="trim",off=0.10)  # water table
    s.band(-14,14,-10,10,10.5,11.2,mat="trim",off=0.16)  # cornice, deeper
    s.band(-14,14,-10,10,7.15,7.5,mat="trim",off=0.08)  # string courses
    s.band(-14,14,-10,10,3.85,4.18,mat="trim",off=0.08)
    s.band(-2.6,2.6,-1.5,3.7,15.15,15.55,mat="trim",off=0.10)
    s.band(-2.6,2.6,-1.5,3.7,17.15,17.6,mat="trim",off=0.12)
    for u in (-14,-9.4,9.4,14):
        s.box(u-0.28,u+0.28,9.85,10.25,0.95,10.65,"wall")  # north pilasters
    for u in (-2.6,2.6):
        for v in (-1.5,3.7): s.box(u-0.26,u+0.26,v-0.26,v+0.26,11.0,17.6,"wall")  # stage5: tower corner pilasters
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2 m, total 19.5 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix pending re-judge; footprint too-small, coordinator rematch","footprintProblem":"too-small"}))
