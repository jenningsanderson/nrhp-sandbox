#!/usr/bin/env python3
"""Ingemann Danish Evangelical Lutheran Church and Cemetery (12000779). Evidence: NPS nomination Text Section 7 read + Photos viewed (paced fetch 2026-12-31, no 429; cache iowa-2026-12-31/nps-cache). 1884 white frame church 36x24ft facing southeast, front-gabled asphalt roof, parged brick foundation, horizontal wood siding, four 1/1 double-hung windows each side. 1904 oversized three-story frame entry tower at front gable: clapboard, steeply pitched four-sided spire flaring at eaves clad in silver-painted metal shingles, round-arched belfry openings with bell and turned balustrade, circular rose windows front and south below belfry, front-gabled entry projection, four-panel double doors, concrete stoop with two steps, single 1/1 windows flanking entry. Brick chimney pierces east roof slope. Cemetery east/southeast not modelled (building only). Photo 1: white tower with rose windows rising over cemetery, nave behind trees. Match: Candidate dce1d70a score 37.2 dist 32.8m area 92.2m2 named Ingemann Church, polygon-overlap 1.00; diagonal NW-SE outline matches 36x24ft nave plus SE tower. footprintProblem none. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix applied; HELD pending independent re-judge."""
FOOTPRINTS=[{'gersId': 'dce1d70a-3ae0-43f1-8450-dc2b543e3daa', 'version': 2, 'outline': [[-95.9268246, 41.9385326], [-95.9268038, 41.9385185], [-95.9267781, 41.9385424], [-95.9267995, 41.9385608], [-95.9267848, 41.9385742], [-95.9268718, 41.9386379], [-95.9269385, 41.9385889], [-95.9268424, 41.9385179], [-95.9268246, 41.9385326]]}]
import json, math, sys
from pathlib import Path
REF="12000779"; NAME="Ingemann Danish Evangelical Lutheran Church and Cemetery"; GERS="dce1d70a-3ae0-43f1-8450-dc2b543e3daa"
ANG=135; EAVE=3.4; TOTAL=12.0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.35, 0.42, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-95.92683044, 41.93855915)
WKB="010300000001000000090000003688201851fb57c06c9d13d621f84440bfb3e2c050fb57c07218cc5f21f844408a89175550fb57c066f4482822f84440bf9cd9ae50fb57c05fa7a2c222f84440839b317150fb57c047ef0a3323f844406b2519de51fb57c0a0a4654925f84440d0b9dbf552fb57c0bef15aae23f84440f422c96251fb57c0f59ac35a21f844403688201851fb57c06c9d13d621f84440"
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
def SILL(s,seg,t,w,h0,n_uv=None,off=0.0): pass  # plain 1/1 sash, no stone sill

def massing(s):
    s.walls(-2.4,8.6,-3.65,3.65,0,3.4)  # nave 11.0x7.3m = 36x24ft documented, u=NW axis
    s.roof_gable(-2.4,8.6,-3.65,3.65,3.4,6.1,axis="u",over=0.35)
    s.walls(-4.7,-2.4,-1.9,1.9,0,7.0)   # 1904 three-storey entry tower, SE front
    s.walls(-4.7,-2.4,-1.9,1.9,7.0,8.8) # belfry stage
    s.pyramid(-3.55,0,2.18,2.18,8.62,9.2,mat="trim")  # flared spire eave skirt (silver-painted metal shingles)
    s.pyramid(-3.55,0,1.92,1.92,9.0,12.0,mat="trim")  # steep four-sided spire, narrower than stage-3 plain pyramid
    s.walls(-5.6,-4.7,-2.15,2.15,0,2.9) # front-gabled entry projection, wider than tower
    s.roof_gable(-5.6,-4.7,-2.15,2.15,2.9,4.1,axis="u",over=0.25)

def openings(s):
    for t in (0.16,0.39,0.62,0.85):
        R(s,((-2.4,-3.65),(8.6,-3.65)),t,0.85,1.1,2.9)  # four 1/1 windows, SW side
        R(s,((8.6,3.65),(-2.4,3.65)),t,0.85,1.1,2.9)   # four 1/1 windows, NE side
    D(s,((-5.6,2.15),(-5.6,-2.15)),0.5,1.5,0.35,2.55)  # four-panel double doors, SE front
    R(s,((-5.6,-2.15),(-4.7,-2.15)),0.5,0.7,1.1,2.5); R(s,((-4.7,2.15),(-5.6,2.15)),0.5,0.7,1.1,2.5)
    s.steps(((-5.6,2.15),(-5.6,-2.15)),0.5,w=2.2,top=0.35,n=2)  # concrete stoop, two steps
    for seg in [((-4.7,-1.9),(-2.4,-1.9)),((-2.4,1.9),(-4.7,1.9)),((-4.7,1.9),(-4.7,-1.9))]:
        A(s,seg,0.5,1.15,7.25,8.65,mat="roof")  # dark round-arched belfry opening (east side meets nave roof)
        BELL(s,seg,0.5,7.62)  # visible bell + turned-balustrade rail
    DISC(s,((-4.7,1.9),(-4.7,-1.9)),0.5,1.0,5.8)  # rose window front, below belfry
    DISC(s,((-4.7,-1.9),(-2.4,-1.9)),0.5,1.0,5.8) # rose window south side
    R(s,((-4.7,1.9),(-4.7,-1.9)),0.5,0.75,3.4,5.0)

def refinement(s):
    s.band(-2.4,8.6,-3.65,3.65,0,0.55,mat="trim",off=0.09)  # parged brick foundation
    s.band(-4.7,-2.4,-1.9,1.9,6.85,7.05,mat="trim",off=0.09)  # tower crown-moulded soffit band
    s.band(-4.7,-2.4,-1.9,1.9,8.65,8.85,mat="trim",off=0.12)  # flared spire eave
    s.prism([(6.5,1.2),(7.1,1.2),(7.1,1.8),(6.5,1.8)],5.2,6.9,mat="roof",cap="trim")  # brick chimney, not white wall mat  # brick chimney through east (NE) roof slope

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6); s.B.c=tuple(s.T(*(0.5, 0)))  # outward() reference = building centre, not footprint centroid (stage-5)
    massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1884 white frame church 36x24ft facing southeast, front-gabled asphalt roof, parged brick foundation, horizontal wood siding, four 1/1 double-hung windows each side. 1904 oversized')
if __name__=="__main__":
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-independent-rejudge","footprintProblem":"none"})
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())  # stage-5 baseColorFactor: trim is fixed warm cream in writer
    for _m in _d["materials"]:
        if _m["name"] in {'trim': [0.8, 0.84, 0.87, 1]}: _m["pbrMetallicRoughness"]["baseColorFactor"]={'trim': [0.8, 0.84, 0.87, 1]}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":"))); print(res)
