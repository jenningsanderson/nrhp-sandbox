#!/usr/bin/env python3
"""Monona County Courthouse (81000257). Evidence: NPS nomination Text Section 7 read + Photos viewed (paced fetch 2026-12-31, no 429; cache iowa-2026-12-31/nps-cache). 1891-92 Victorian Romanesque courthouse, brick and stone, exterior painted yellow with white trim, aluminium sash, one-story additions on each side (inventory). Light in colour vs Adair County twin; small recent brick addition. Photo 1: two-and-a-half/three-story block facing south to Iowa Avenue, steep dark hipped roof, tall central tower with arched belfry openings and pyramidal spire, projecting corner pavilions with gables, round/segmental-arched windows in regular bays on two floors, central arched entrance, low side additions. Nomination text is a thin Iowa Site Inventory; form taken chiefly from photo + footprint. Match: Candidate 7418d582 score 61.7 dist 3.3m area 562.9m2 named Monona County Courthouse; L outline = main block 18.7x26.2m plus SE one-story addition. footprintProblem none. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{'gersId': '7418d582-eac3-4cde-849e-525b754cfea9', 'version': 1, 'outline': [[-96.0924086, 42.0272411], [-96.0926304, 42.0272433], [-96.0926348, 42.0270055], [-96.0923244, 42.0270024], [-96.0923227, 42.027097], [-96.0924112, 42.0270979], [-96.0924086, 42.0272411]]}]
import math, sys
from pathlib import Path
REF="81000257"; NAME="Monona County Courthouse"; GERS="7418d582-eac3-4cde-849e-525b754cfea9"
ANG=0; EAVE=9.6; TOTAL=21.0
WALL=[0.82, 0.72, 0.5, 1]; ROOF=[0.26, 0.24, 0.23, 1]; ACCENT=[0.22, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-96.09245535, 42.02711453)
WKB="01030000000100000007000000a0b7c205ea0558c0b4cde8a27c03454063a70ea8ed0558c07f445db57c0345402d1e83baed0558c0f4a78dea74034540dca799a4e80558c0ee748cd0740345406b4b789de80558c0ec681cea770345402f72aa10ea0558c02825a9f177034540a0b7c205ea0558c0b4cde8a27c034540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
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
    s.walls(-14.8,3.9,-12.0,14.2,0,9.6)   # main block, front south to Iowa Ave
    s.roof_hip(-14.8,3.9,-12.0,14.2,9.6,14.2,inset=6.5,over=0.45)  # steep dark hipped roof
    s.walls(-14.8,-11.2,-12.7,-8.6,0,10.4); s.roof_gable(-14.8,-11.2,-12.7,-8.6,10.4,12.6,axis="v",over=0.3)  # SW corner pavilion
    s.walls(0.3,3.9,-12.7,-8.6,0,10.4); s.roof_gable(0.3,3.9,-12.7,-8.6,10.4,12.6,axis="v",over=0.3)        # SE corner pavilion
    s.walls(-8.1,-2.8,-1.6,3.7,9.6,16.2)  # central tower rising through roof
    s.pyramid(-5.45,1.05,3.0,3.0,16.2,21.0,mat="roof")  # pyramidal spire
    s.walls(3.9,11.0,-12.4,-1.9,0,4.0)    # one-story east addition in footprint
    s.roof_hip(3.9,11.0,-12.4,-1.9,4.0,5.4,inset=2.6,over=0.3)

def openings(s):
    S=((-14.8,-12.0),(3.9,-12.0)); N=((3.9,14.2),(-14.8,14.2)); W=((-14.8,14.2),(-14.8,-12.0)); E=((3.9,-1.9),(3.9,14.2))
    A(s,S,0.5,2.4,0.6,4.4); D(s,S,0.5,1.7,0.6,3.4)  # central arched entrance
    s.steps(S,0.5,w=3.0,top=0.6,n=4)
    for t in (0.14,0.3,0.7,0.86):
        A(s,S,t,1.25,1.6,4.4); A(s,S,t,1.25,5.6,8.6)  # two floors of arched bays, front
        A(s,N,t,1.25,1.6,4.4); A(s,N,t,1.25,5.6,8.6)
    for t in (0.16,0.38,0.62,0.84):
        A(s,W,t,1.25,1.6,4.4); A(s,W,t,1.25,5.6,8.6)
    for t in (0.25,0.55,0.85):
        A(s,E,t,1.25,1.6,4.4); A(s,E,t,1.25,5.6,8.6)
    for seg in [((-8.1,-1.6),(-2.8,-1.6)),((-2.8,3.7),(-8.1,3.7)),((-8.1,3.7),(-8.1,-1.6)),((-2.8,-1.6),(-2.8,3.7))]:
        A(s,seg,0.32,1.0,13.6,15.7); A(s,seg,0.68,1.0,13.6,15.7)  # paired belfry arches
    for t in (0.25,0.5,0.75): R(s,((3.9,-12.4),(11.0,-12.4)),t,1.3,1.2,3.2)
    D(s,((11.0,-12.4),(11.0,-1.9)),0.5,1.2,0.1,2.6)

def refinement(s):
    s.band(-14.8,3.9,-12.0,14.2,0,1.1,mat="trim",off=0.1)    # stone foundation / white trim
    s.band(-14.8,3.9,-12.0,14.2,4.9,5.15,mat="trim",off=0.08) # string course between floors
    s.band(-14.8,3.9,-12.0,14.2,9.15,9.6,mat="trim",off=0.12) # cornice
    s.band(-8.1,-2.8,-1.6,3.7,15.9,16.25,mat="trim",off=0.14) # tower cornice below spire
    s.box(-7.2,-3.7,-13.1,-12.0,4.5,4.75,"trim")  # entrance porch roof
    for cx in (-6.9,-4.0): s.column(cx,-12.95,0.6,4.5,r=0.16,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1891-92 Victorian Romanesque courthouse, brick and stone, exterior painted yellow with white trim, aluminium sash, one-story additions on each side (inventory). Light in colour vs ')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":3,"status":"held-pending-independent-judge","footprintProblem":"none"}))
