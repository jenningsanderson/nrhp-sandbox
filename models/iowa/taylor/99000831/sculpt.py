#!/usr/bin/env python3
"""Bedford Oil Company Station (99000831). 1928 single-storey Mission/Spanish Colonial Revival filling station (south) + 1929 service garage (north) + connecting building; stucco, low-slope roof, decorative curved parapet at filling station; west front two arched windows + three arched doorways, south two arched windows + smaller attic arched window in parapet; porte-cochere removed 1976 leaving slender steel columns on brick bases; originally white/red trim, at nomination medium gray with dark gray trim. Photo west facade: two garage doors north, arched filling-station front south, stepped Mission parapet.
Match: Top candidate kept: NRHP point in footprint, L-shaped outline matches south filling station + north garage + connector in plan and west-front orientation. footprint_problem: none. Anchor unverified (vertex-mean).
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'fc51aa1b-0175-4b1a-b5f2-022b3b01557f', 'version': 4, 'outline': [[-94.7210959, 40.6672264], [-94.7212073, 40.6672278], [-94.721209, 40.6671497], [-94.721095, 40.6671482], [-94.7210943, 40.6671775], [-94.7210541, 40.667177], [-94.7210499, 40.6673641], [-94.7211572, 40.6673655], [-94.7211592, 40.6672731], [-94.7210949, 40.6672723], [-94.7210959, 40.6672264]]},
]
import math, sys
from pathlib import Path
REF = "99000831"; NAME = 'Bedford Oil Company Station'
GERS = "fc51aa1b-0175-4b1a-b5f2-022b3b01557f"
ANG = 0; EAVE = 4.6; TOTAL = 5.6
WALL = [0.68, 0.68, 0.66, 1]; ROOF = [0.35, 0.33, 0.31, 1]
ACCENT = [0.2, 0.2, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-94.72112168, 40.66723816)
WKB = "0103000000010000000b000000e6f16a6f26ae57c08f83b7ac67554440bcc8a94228ae57c0b3fd75b8675544402d25cb4928ae57c0a3844f2965554440c993a46b26ae57c0ea4aba1c6555444040f5b46826ae57c04390831266554440648918c025ae57c05bd2510e665544402ed27aae25ae57c02203d42f6c5544409851877027ae57c0467d923b6c55444069cdea7827ae57c01200773469554440fe33396b26ae57c06b03c12d69554440e6f16a6f26ae57c08f83b7ac67554440"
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
    s.walls(-7.3,2.3,-9.9,-1.2,0,4.6)              # filling station, south
    s.box(-7.45,2.45,-10.05,-1.05,4.6,4.85,mat="roof")
    s.walls(-3.1,6.0,-6.8,14.0,0,4.2)              # service garage, north
    s.box(-3.25,6.15,-6.95,14.15,4.2,4.45,mat="roof")
    s.walls(2.3,5.7,-9.9,-6.8,0,3.1)               # SE storage addition, shed roof
    s.roof_shed_v(2.3,5.7,-9.9,-6.8,2.9,3.5)
    s.box(-7.55,-7.05,-8.6,-2.6,4.6,5.6,mat="wall")  # Mission parapet, west
    s.box(-7.3,-3.6,-10.15,-9.65,4.6,5.45,mat="wall") # Mission parapet, south
    s.box(-7.55,-6.9,-6.4,-4.8,5.6,6.0,mat="wall")    # raised curved-parapet centre (stepped)
def openings(s):
    Wf=((-7.3,-1.2),(-7.3,-9.9)); Sf=((-7.3,-9.9),(2.3,-9.9))
    Wg=((-3.1,14.0),(-3.1,-6.8)); Ng=((-3.1,14.0),(6.0,14.0)); Eg=((6.0,-6.8),(6.0,14.0))
    for t in (0.22,0.78): win(s,Wf,t,1.35,1.15,3.55,"arch")
    for t in (0.42,0.58): win(s,Wf,t,1.05,0.15,3.15,"arch")
    win(s,Wf,0.5,1.15,0.15,3.3,"door")
    for t in (0.28,0.72): win(s,Sf,t,1.3,1.15,3.5,"arch")
    win(s,((-7.3,-9.9),(-3.6,-9.9)),0.5,0.8,4.75,5.35,"arch")  # attic parapet window
    for t in (0.30,0.62): win(s,Wg,t,2.7,0.1,3.1)               # garage doors, west
    win(s,Wg,0.86,1.0,0.1,2.5,"door"); win(s,Wg,0.12,1.0,1.4,2.8)
    for t in (0.3,0.7): win(s,Ng,t,1.1,1.5,3.0); win(s,Eg,t,1.1,1.5,3.0)
    for v in (-8.2,-3.0):                                        # porte-cochere columns remain
        s.box(-9.7,-9.0,v-0.35,v+0.35,0,0.8,mat="wall"); s.column(-9.35,v,0.8,4.3,r=0.09,mat="accent")
def refinement(s):
    s.band(-7.3,2.3,-9.9,-1.2,0,0.5,mat="trim",off=0.07)
    s.band(-7.3,2.3,-9.9,-1.2,4.25,4.6,mat="accent",off=0.08)
    s.band(-3.1,6.0,-6.8,14.0,3.9,4.2,mat="trim",off=0.07)
    s.chimney(4.8,10.5,4.3,5.5,w=0.6)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Bedford Oil Company Station: eave 4.6 m, total 5.6 m; held pending judge; footprint_problem none.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 3, "status": "held-pending-judge"}))
