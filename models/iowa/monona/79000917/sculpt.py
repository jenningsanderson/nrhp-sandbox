#!/usr/bin/env python3
"""Onawa Public Library (79000917). Evidence: NPS nomination Text Section 7 read + Photos viewed (paced fetch 2026-12-31, no 429; cache iowa-2026-12-31/nps-cache). 1916-17 Prairie School library, rectangular 63x43ft, two stories, main floor several feet above grade, south side of Iowa Avenue facing north. Mottled reddish-brown paving brick over reddish Sioux Falls granite random-rubble basement to first-floor sills, white limestone watertable. Wide centre entrance, limestone frame curving up, double door with side/toplights in round-arched frame, suspended canopy, three-step stoop. Corner buttress piers curving from watertable to near second floor. Broad round-arched reading-room windows either side of entrance and along sides, three lights, dark-brown frames, coloured leaded glass. Second-story rectangular windows grouped in twos and threes, limestone sills, heads under widely overhanging eaves. Highly pitched hipped tile roof to a ridge; brick chimney at rear (photo). Photo 5 exterior: hip roof, arched ground windows, grouped upper windows. Match: Candidate 197c2781 score 90.0 point-in-footprint but area 1345m2, bbox 33.5x50.3m vs documented 19.2x13.1m (252m2): footprint merges library with large masses to south/east/west (additions/neighbours). Library modelled at documented size in north block against Iowa Ave frontage; merged southern mass not modelled. footprintProblem too-big. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix applied; HELD pending independent re-judge."""
FOOTPRINTS=[{'gersId': '197c2781-64d5-478a-a712-2ade16c32818', 'version': 4, 'outline': [[-96.0933315, 42.0262599], [-96.093369, 42.02626], [-96.0933688, 42.0263844], [-96.0936386, 42.0263847], [-96.093639, 42.0261915], [-96.0936604, 42.0261915], [-96.0936606, 42.0261448], [-96.0937072, 42.0261448], [-96.0937076, 42.0259575], [-96.0935751, 42.0259574], [-96.0935752, 42.0259295], [-96.0934331, 42.0259293], [-96.093433, 42.0259561], [-96.0933026, 42.025956], [-96.0933022, 42.0261413], [-96.0934363, 42.0261414], [-96.0934363, 42.0261784], [-96.0933316, 42.0261782], [-96.0933315, 42.0262599]]}]
import json, math, sys
from pathlib import Path
REF="79000917"; NAME="Onawa Public Library"; GERS="197c2781-64d5-478a-a712-2ade16c32818"
ANG=0; EAVE=7.4; TOTAL=10.6
WALL=[0.46, 0.29, 0.23, 1]; ROOF=[0.56, 0.33, 0.25, 1]; ACCENT=[0.15, 0.12, 0.1, 1]; TEXTURE="brick"  # dark-brown frames / leaded glass; TEXTURE="brick"
ANCHOR=(-96.09349489, 42.02612704)
WKB="01030000000100000013000000f20baf24f90558c01ed9017c5c034540745df8c1f90558c0b398d87c5c034540df9d21c1f90558c0f28f6390600345402b29c12cfe0558c0b1cee7926003454054a86e2efe0558c073f7393e5a0345408abb3088fe0558c073f7393e5a0345401f7b0789fe0558c0f07a7ab65803454095d97b4cff0558c0f07a7ab658034540bf58294eff0558c0ffca4a9352034540138e6a22fd0558c06b0b749252034540deedd522fd0558c0354069a8510345404a37d3cefa0558c00cc1bba65103454080d767cefa0558c0dc508c87520345406fe877abf80558c04791b586520345404569caa9f80558c097491e995803454097303fdcfa0558c02c09f5995803454097303fdcfa0558c049ee55d059034540bc6b1a25f90558c01f6fa8ce59034540f20baf24f90558c01ed9017c5c034540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Stage-5 fix: openings as solid box panels proud of the wall plane.
# Fan-triangulated poly openings rendered as bowties/shards in the painter
# renderer; regular rectangular panels (stepped tiers for arches/lancets/
# discs) read cleanly and are true 3D geometry in the glTF.
def _panel(s,seg,t,w,h0,h1,mat,off=0.14,n_uv=None):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
    d=((b[0]-a[0])/L,(b[1]-a[1])/L)
    if n_uv is not None:
        p,q=s.T(*n_uv),s.T(0,0); n=(p[0]-q[0],p[1]-q[1]); nl=math.hypot(*n) or 1; n=(n[0]/nl,n[1]/nl)
    else: n,_=s.B.outward(a,b)
    cx=a[0]+(b[0]-a[0])*t+n[0]*off; cy=a[1]+(b[1]-a[1])*t+n[1]*off
    s.B.g.box(mat,[cx,(h0+h1)/2,-cy],[w,h1-h0,0.12],yaw=-math.atan2(d[1],d[0]))
def _mull(s,seg,t,w,h0,h1,dxs,n_uv=None,off=0.24):
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for dx in dxs: _panel(s,seg,t+dx/L,0.07,h0,h1,"trim",off,n_uv)
def R(s,seg,t,w,h0,h1,mat="accent",n_uv=None,off=0.0):
    _panel(s,seg,t,w+0.22,h0-0.08,h1+0.08,"trim",0.10+off,n_uv)
    _panel(s,seg,t,w,h0,h1,mat,0.17+off,n_uv)
    _panel(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.24+off,n_uv)
    _mull(s,seg,t,w,h0,h1,[0] if w<=1.8 else [-w/6,w/6],n_uv,0.24+off)
    SILL(s,seg,t,w,h0,n_uv,off)
def D(s,seg,t,w,h0,h1,mat="accent",n_uv=None,off=0.0):
    _panel(s,seg,t,w+0.22,h0-0.03,h1+0.09,"trim",0.10+off,n_uv)
    _panel(s,seg,t,w,h0,h1,mat,0.17+off,n_uv)
    _panel(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim" if mat!="trim" else "accent",0.24+off,n_uv)
    if w>1.25: _mull(s,seg,t,w,h0,h1,[0],n_uv,0.24+off)
def _tiers(s,seg,t,w,h0,h1,mat,fracs,spring,n_uv=None,off=0.0):
    _panel(s,seg,t,w+0.26,h0-0.08,spring+0.08,"trim",0.10+off,n_uv)
    _panel(s,seg,t,w,h0,spring,mat,0.17+off,n_uv)
    for i,fr in enumerate(fracs):
        a=spring+(h1-spring)*i/len(fracs); b=spring+(h1-spring)*(i+1)/len(fracs)
        _panel(s,seg,t,w*fr+0.2,a,b+0.03,"trim",0.10+off,n_uv)
        _panel(s,seg,t,w*fr,a,b,mat,0.17+off,n_uv)
    _panel(s,seg,t,w+0.32,h0-0.18,h0-0.05,"trim",0.20+off,n_uv)  # sill
def A(s,seg,t,w,h0,h1,mat="accent",n_uv=None,off=0.0):
    _tiers(s,seg,t,w,h0,h1,mat,(0.88,0.66,0.38),h1-w*0.42,n_uv,off)
    _mull(s,seg,t,w,h0,h1-w*0.22,[-w/6,w/6] if w>2 else [0],n_uv,0.24+off)
def G(s,seg,t,w,h0,h1,mat="accent",n_uv=None,off=0.0):
    _tiers(s,seg,t,w,h0,h1,mat,(0.8,0.52,0.22),h1-w*0.58,n_uv,off)
    _mull(s,seg,t,w,h0,h1-w*0.35,[0],n_uv,0.24+off)
def DISC(s,seg,t,diam,hc,mat="accent",n_uv=None,off=0.0):
    for i,fr in enumerate((0.6,0.9,1.0,0.9,0.6)):
        a=hc-diam/2+diam*i/5; b=hc-diam/2+diam*(i+1)/5
        _panel(s,seg,t,diam*fr+0.2,a-0.02,b+0.02,"trim",0.10+off,n_uv)
        _panel(s,seg,t,diam*fr,a,b,mat,0.17+off,n_uv)
    _mull(s,seg,t,diam,hc-diam/2,hc+diam/2,[0],n_uv,0.24+off)
    _panel(s,seg,t,diam,hc-0.035,hc+0.035,"trim",0.24+off,n_uv)
def BELL(s,seg,t,h0,n_uv=None):
    _panel(s,seg,t,0.36,h0+0.28,h0+0.78,"trim",0.30,n_uv)   # bell body
    _panel(s,seg,t,0.54,h0+0.05,h0+0.3,"trim",0.30,n_uv)    # bell flare
    _panel(s,seg,t,1.05,h0-0.02,h0+0.08,"trim",0.32,n_uv)   # balustrade rail
    _mull(s,seg,t,1.05,h0-0.34,h0-0.02,[-0.42,-0.21,0,0.21,0.42],n_uv,0.32)
def SILL(s,seg,t,w,h0,n_uv=None,off=0.0): _panel(s,seg,t,w+0.34,h0-0.2,h0-0.06,"trim",0.2+off,n_uv)  # limestone sill

def massing(s):
    s.walls(-10.5,8.7,14.0,27.1,0,7.4)  # documented 63x43ft = 19.2x13.1m, front north to Iowa Ave
    s.roof_hip(-10.5,8.7,14.0,27.1,7.4,10.6,inset=5.2,over=0.85)  # highly pitched hipped tile roof, wide eaves

def openings(s):
    N=((8.7,27.1),(-10.5,27.1)); S=((-10.5,14.0),(8.7,14.0)); E=((8.7,14.0),(8.7,27.1)); W=((-10.5,27.1),(-10.5,14.0))
    A(s,N,0.5,2.7,1.5,4.65)             # limestone round-arched entrance frame/toplight
    D(s,N,0.5,1.6,0.55,3.15,off=0.1)    # double door proud of arch panel
    R(s,N,0.5-1.18/19.2,0.55,0.7,3.1,off=0.1); R(s,N,0.5+1.18/19.2,0.55,0.7,3.1,off=0.1)  # sidelights
    s.steps(N,0.5,w=2.6,top=0.55,n=3)   # three-step stoop
    for t in (0.18,0.82): A(s,N,t,3.2,1.7,4.7)  # broad arched reading-room windows flanking entrance
    for t in (0.3,0.7): A(s,E,t,2.8,2.2,4.7); A(s,W,t,2.8,2.2,4.7)  # side arched windows, glazed high
    for t,w in ((0.18,1.7),(0.5,2.55),(0.82,1.7)):  # grouped in twos, centre three, under eaves
        R(s,N,t,w,5.3,7.0); R(s,S,t,w,5.3,7.0)
    for t in (0.3,0.7): R(s,E,t,1.7,5.3,7.0); R(s,W,t,1.7,5.3,7.0)  # side groups of two
    R(s,S,0.5,2.6,1.9,4.6)

def refinement(s):
    s.band(-10.5,8.7,14.0,27.1,0,1.6,mat="roof",off=0.09)   # reddish Sioux Falls granite rubble basement (roof mat = red-brown)
    s.band(-10.5,8.7,14.0,27.1,1.6,1.92,mat="trim",off=0.16)  # strong white limestone watertable
    for cx,cy in [(-10.5,27.1),(8.7,27.1),(-10.5,14.0),(8.7,14.0)]:  # corner buttress piers, curving/stepped profile
        for half,h0,h1 in ((0.52,1.85,3.2),(0.42,3.2,4.6),(0.3,4.6,5.65)):
            s.box(cx-half,cx+half,cy-half,cy+half,h0,h1,"wall")
        s.box(cx-0.36,cx+0.36,cy-0.36,cy+0.36,5.65,5.82,"trim")  # limestone pier cap
    s.box(-2.5,0.7,27.1,28.25,3.92,4.1,"trim")  # suspended entrance canopy
    for rx in (-2.3,0.5): s.box(rx-0.035,rx+0.035,28.12,28.19,4.1,5.25,"accent")  # canopy hanger rods
    s.chimney(6.4,16.2,8.6,11.4,w=1.0,mat="wall")  # rear brick chimney (photo)
    s.brackets(((8.7,27.1),(-10.5,27.1)),7.35,n=12)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6); s.B.c=tuple(s.T(*(-0.9, 20.55)))  # outward() reference = building centre, not footprint centroid (stage-5)
    massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1916-17 Prairie School library, rectangular 63x43ft, two stories, main floor several feet above grade, south side of Iowa Avenue facing north. Mottled reddish-brown paving brick ov')
if __name__=="__main__":
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-independent-rejudge","footprintProblem":"too-big"})
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())  # stage-5 baseColorFactor: trim is fixed warm cream in writer
    for _m in _d["materials"]:
        if _m["name"] in {'trim': [0.93, 0.91, 0.85, 1]}: _m["pbrMetallicRoughness"]["baseColorFactor"]={'trim': [0.93, 0.91, 0.85, 1]}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":"))); print(res)
