#!/usr/bin/env python3
"""Boughton, Lemuel C. and Mary (Vaughn), House (100004428). 1891 two-storey frame Queen Anne: main section 28x28 ft, gabled projections over two-storey three-sided bay windows on south (front) and east, 1.5-storey rear wing 16x28 ft with hipped roof/centre gable, wraparound front porch 36 ft across projecting 12 ft with low hipped roof and massive rock-faced concrete-block posts/piers, clapboard with imbricated shingle band between storeys and in gable fields, cottage windows on bays, concrete-block foundation, complex composition-shingle roof, pyramidal main roof.
Match: Top candidate kept (NE corner W. Cedar/N. 8th, point on west edge) but plain 10.7x13.7 m rectangle is shorter than documented porch+main+rear-wing depth (~17 m) and omits bays/porch: footprint_problem too-small. Model compresses rear wing to fit outline, bays/porch as documented. Anchor unverified (vertex-mean).
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '74d58aa4-1a88-44a2-87e2-40af70b65bc0', 'version': 4, 'outline': [[-95.559981, 42.75209], [-95.560112, 42.75209], [-95.560112, 42.751966], [-95.559981, 42.751966], [-95.559981, 42.75209]]},
]
import math, sys
from pathlib import Path
REF = "100004428"; NAME = 'Boughton, Lemuel C. and Mary (Vaughn), House'
GERS = "74d58aa4-1a88-44a2-87e2-40af70b65bc0"
ANG = 0; EAVE = 6.6; TOTAL = 10.2
WALL = [0.85, 0.82, 0.72, 1]; ROOF = [0.32, 0.3, 0.29, 1]
ACCENT = [0.25, 0.32, 0.36, 1]; TEXTURE = "clapboard"
ANCHOR = (-95.5600465, 42.752028)
WKB = "0103000000010000000500000068588cbad6e357c007d3307c44604540388600e0d8e357c007d3307c44604540388600e0d8e357c01bda006c4060454068588cbad6e357c01bda006c4060454068588cbad6e357c007d3307c44604540"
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
    s.walls(-4.3,4.3,-4.2,3.8,0,EAVE)               # main 28 ft section (compressed N-S)
    s.pyramid(0,-0.2,4.65,4.35,EAVE,10.2)           # pyramidal main roof
    s.prism([(0.6,-4.2),(4.3,-4.2),(4.9,-5.1),(3.9,-6.0),(1.6,-6.0),(0.4,-5.1)],0,EAVE)  # south bay
    s.roof_gable(0.4,4.9,-6.0,-4.2,EAVE,8.9,axis="v")   # gable over south bay
    s.prism([(4.3,-1.8),(5.25,-0.9),(5.25,1.6),(4.3,2.5)],0,EAVE)  # east bay
    s.roof_gable(4.3,5.25,-1.8,2.5,EAVE,8.9,axis="u")   # gable over east bay
    s.walls(-4.3,4.3,3.8,7.6,0,4.9)                 # 1.5-storey rear wing (depth partly restored)
    s.roof_hip(-4.3,4.3,3.8,7.6,4.9,7.4,2.2)
    s.walls(-0.7,0.7,6.1,7.6,4.6,5.9)               # rear centre gable dormer
    s.roof_gable(-0.7,0.7,6.1,7.6,5.9,6.7,axis="v")
    s.box(-5.35,5.35,-6.85,-4.2,0,0.75,mat="trim")  # wraparound porch block base
    s.box(-5.35,5.35,-6.85,-6.1,3.22,3.58,mat="trim")  # porch entablature seated on posts
    s.box(-5.35,-4.6,-6.85,-4.2,3.22,3.58,mat="trim"); s.box(4.6,5.35,-6.85,-4.2,3.22,3.58,mat="trim")
    s.roof_hip(-5.2,5.2,-6.7,-4.0,3.58,4.32,2.2,over=0.12)  # low hipped porch roof, full 36 ft front
    s.box(4.3,5.35,-4.2,-1.8,0,0.75,mat="trim")
    s.roof_shed_u(4.15,5.4,-4.25,-1.7,4.2,3.58,over=0.1)  # east wrap porch roof on its posts
def openings(s):
    S=((4.3,-4.2),(-4.3,-4.2)); W=((-4.3,3.8),(-4.3,-4.2)); N=((-4.3,7.6),(4.3,7.6))
    Sb=((1.6,-6.0),(3.9,-6.0)); Eb=((5.25,-0.9),(5.25,1.6))
    win(s,S,0.78,1.0,0.9,3.0,"door"); win(s,S,0.60,0.95,1.1,2.9); win(s,S,0.78,0.8,4.0,5.9)
    for seg in (Sb,Eb):  # regular cottage windows, not slabs
        win(s,seg,0.5,1.05,1.05,2.95); win(s,seg,0.5,1.05,4.0,5.9)
    for seg in (((0.4,-5.1),(1.6,-6.0)),((3.9,-6.0),(4.9,-5.1)),((4.3,-1.8),(5.25,-0.9)),((5.25,1.6),(4.3,2.5))):
        win(s,seg,0.5,0.55,1.15,2.85); win(s,seg,0.5,0.55,4.1,5.8)  # bay side lights
    for t in (0.30,0.62):
        win(s,W,t,0.95,1.05,2.95); win(s,W,t,0.95,4.0,5.9)
    for t in (0.28,0.72): win(s,N,t,0.95,1.05,2.95)
    win(s,N,0.5,1.7,0.15,2.9,"door")
    for u in (-4.9,-1.7,1.7,4.9):                    # massive concrete-block porch posts
        s.box(u-0.30,u+0.30,-6.75,-6.15,0.75,3.55,mat="trim")
    for v in (-3.6,-2.2): s.box(4.75,5.35,v-0.30,v+0.30,0.75,3.55,mat="trim")
    s.rail(((-5.2,-6.6),(5.2,-6.6)),0.75,1.65,n=17)
    s.steps(((5.35,-6.85),(-5.35,-6.85)),0.72,w=1.9,top=0.75,n=4)
def refinement(s):
    s.band(-4.3,4.3,-4.2,3.8,0,0.6,mat="trim",off=0.09)     # concrete-block foundation
    s.band(-4.3,4.3,-4.2,3.8,3.25,3.8,mat="accent",off=0.14)  # imbricated shingle band, legible
    s.band(-4.3,4.3,-4.2,3.8,6.05,6.55,mat="accent",off=0.11)  # shingle frieze under eave
    _strips(s,((1.6,-6.0),(3.9,-6.0)),0.5,2.0,6.0,6.6,"accent",0.1)  # south gable shingle field
    _strips(s,((5.25,-0.9),(5.25,1.6)),0.5,2.1,6.0,6.6,"accent",0.1)  # east gable shingle field
    s.brackets(((1.6,-6.0),(3.9,-6.0)),6.55,n=5)
    s.brackets(((5.25,-0.9),(5.25,1.6)),6.55,n=5)
    s.chimney(4.75,2.9,0,8.2,w=0.65)                        # modern east chimney

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Boughton, Lemuel C. and Mary (Vaughn), House: eave 6.6 m, total 10.2 m; stage-5 fix, held pending re-judge; footprint_problem too-small.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
