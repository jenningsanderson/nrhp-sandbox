#!/usr/bin/env python3
"""Gillette, Guy M. and Rose (Freeman), House (100004427). ca.1898 two-storey frame vernacular Queen Anne, modified pinwheel plan: pyramidal-roofed SE section, gable-roofed north section/projections, hip-roofed west/southwest section, one-storey enclosed porch across east front wrapping SE corner, one-storey gabled carport on north with Doric posts/dentilled entablature, granite ashlar foundation, white imitation lap siding, dark shutters in photos, cottage window with leaded upper sash on east, paired/tripled 1/1 windows, corbelled brick chimney on north slope. Assessor overall 44 ft EW x 31 ft NS incl. projections.
Match: Top candidate kept (point in footprint, SW corner of N. 11th/W. Willow) but outline is a plain 18.4x10.5 m rectangle vs documented 13.4x9.45 m pinwheel with porch/carport: footprint_problem too-big. Model built to documented dimensions centred on anchor, porch east and carport north as documented. Anchor unverified (vertex-mean).
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '382e4026-f44d-48d2-a55d-8bde5eea313f', 'version': 4, 'outline': [[-95.56472, 42.750536], [-95.564945, 42.750536], [-95.564945, 42.750441], [-95.56472, 42.750441], [-95.56472, 42.750536]]},
]
import math, sys
from pathlib import Path
REF = "100004427"; NAME = 'Gillette, Guy M. and Rose (Freeman), House'
GERS = "382e4026-f44d-48d2-a55d-8bde5eea313f"
ANG = 0; EAVE = 6.4; TOTAL = 9.6
WALL = [0.92, 0.91, 0.87, 1]; ROOF = [0.35, 0.33, 0.32, 1]
ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-95.5648325, 42.7504885)
WKB = "010300000001000000050000006ad95a5f24e457c03e3c4b90116045407ac2120f28e457c03e3c4b90116045407ac2120f28e457c0ed4960730e6045406ad95a5f24e457c0ed4960730e6045406ad95a5f24e457c03e3c4b9011604540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.2)
    s.B.c = s.T(0, 0)
    return s

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    # regular rectangle as vertical strips: no bowtie/X fan overdraw in render
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def win(s,seg,t,w,h0,h1,kind="rect",mat="accent"):
    if kind=="arch":
        a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.55
        o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
        s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
        _strips(s,seg,t,w,h0,spring,mat,0.085)
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
        for i in range(5):
            x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
            _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
        _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
        _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)
    elif kind=="door":
        _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,"accent",0.085)
        _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
        if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    elif kind=="disc":  # square clock face, regular strips
        _strips(s,seg,t,w+0.24,h0-0.1,h1+0.1,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,"accent",0.085)
        _strips(s,seg,t,0.09,(h0+h1)/2,h1-0.15,"trim",0.11,n=1)
        _strips(s,seg,t,w*0.55,(h0+h1)/2-0.045,(h0+h1)/2+0.045,"trim",0.11)
    else:
        _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,mat,0.085)
        _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
        _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)

def massing(s):
    s.walls(-7.2,5.4,-4.7,4.7,0,EAVE)               # documented 44x31 ft incl. porch
    s.roof_hip(-7.2,5.4,-4.7,4.7,EAVE,8.55,3.2)     # central hip under-roof, lower pitch
    s.pyramid(2.7,-2.35,2.9,2.55,EAVE,9.4)          # pyramidal SE section
    s.roof_gable(-2.5,2.5,0.4,4.7,EAVE,9.15,axis="v")  # gabled north wing/projection
    s.roof_gable(-7.2,-2.8,-3.6,1.6,EAVE,8.95,axis="u")  # gabled west wing
    s.walls(5.4,7.8,-4.7,0.2,0,3.2)                 # enclosed porch, east/SE
    s.roof_shed_u(5.4,7.8,-4.7,0.2,3.9,3.25)
    s.box(-2.4,1.8,4.7,8.0,3.05,3.35,mat="roof")    # north carport roof
    for u in (-2.1,1.5): s.column(u,7.7,0,3.05,r=0.14)
    s.box(-2.4,1.8,7.75,8.0,2.75,3.05,mat="trim")   # carport entablature
def shuttered(s,seg,t,w,h0,h1):
    win(s,seg,t,w,h0,h1)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for d in (-1,1): _strips(s,seg,t+d*(w/2+0.26)/L,0.32,h0,h1,"roof",0.07,n=1)  # dark shutters, distinct from glazing
def openings(s):
    E=((5.4,-4.7),(5.4,4.7)); Ep=((7.8,-4.7),(7.8,0.2)); S=((5.4,-4.7),(-7.2,-4.7))
    Sp=((7.8,-4.7),(5.4,-4.7)); W=((-7.2,4.7),(-7.2,-4.7)); N=((-7.2,4.7),(5.4,4.7))
    shuttered(s,E,0.78,1.15,1.0,3.0); shuttered(s,E,0.72,1.05,4.0,5.9); win(s,E,0.78,0.8,6.9,8.1)
    shuttered(s,E,0.42,0.95,4.0,5.9)
    for t in (0.30,0.72): win(s,Ep,t,1.05,1.0,2.75)
    win(s,Ep,0.92,1.0,0.15,2.7,"door")
    for t in (0.25,0.75): win(s,Sp,t,1.0,1.0,2.75)
    for t in (0.30,0.52,0.74):
        shuttered(s,S,t,0.95,1.05,2.95); shuttered(s,S,t,0.95,4.0,5.9)
    shuttered(s,S,0.88,1.05,1.05,2.95); shuttered(s,S,0.88,0.95,4.0,5.9); win(s,S,0.88,0.7,6.8,7.9)
    for t in (0.28,0.52,0.76): shuttered(s,W,t,0.95,4.0,5.9)
    win(s,W,0.52,1.7,0.2,2.8,"door")
    for t in (0.16,0.38,0.82): shuttered(s,N,t,0.95,1.05,2.95); shuttered(s,N,t,0.95,4.0,5.9)
def refinement(s):
    s.band(-7.2,5.4,-4.7,4.7,0,0.65,mat="trim",off=0.09)   # granite ashlar foundation
    s.band(-7.2,5.4,-4.7,4.7,3.35,3.6,off=0.07)            # storey band (1948 photo)
    s.chimney(-1.5,3.4,7.6,9.55,w=0.75)                     # corbelled brick chimney, north slope
    s.chimney(0.6,-5.05,0,7.6,w=0.65)                       # modern south chimney
    s.steps(((7.8,-4.7),(7.8,0.2)),0.92,w=1.6,top=0.55,n=3)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Gillette, Guy M. and Rose (Freeman), House: eave 6.4 m, total 9.6 m; stage-5 fix, held pending re-judge; footprint_problem too-big.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
