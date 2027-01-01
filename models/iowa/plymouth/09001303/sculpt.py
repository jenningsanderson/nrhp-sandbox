#!/usr/bin/env python3
"""Sacred Heart Hospital (09001303). Evidence: NPS nomination Text Section 7 read + Photos viewed (paced fetch 2026-12-31, no 429; cache iowa-2026-12-31/nps-cache). 1923 Stripped Classicism hospital by William LaBarthe Steele, five-story asymmetrical brick-and-stone, matte face brick (dark brick, white mortar) with Bedford stone trim, front entrance west with stone columns, stone steps, circular drive. Stone belt course at top all sides, simple brick accent between second- and third-story windows, slightly recessed windows with stone sills. West facade four sections, 1st/3rd recessed with four single windows per floor, 2nd/4th with three double windows; north facade three single windows, south facade eight windows, east similar to west. Single-story senior-center addition east side. Photos embedded in Text PDF (Photos PDF not digitized, 1924-byte placeholder): photo looking NE shows long five-story dark-brick block, flat roof, regular window grid, entrance pavilion west. Match: Assumptive candidate f1aa0bf9 score 24.4 dist 15.6m area 189.9m2 L-shape 17.0x12.2m, Overture height 5.5m: far smaller and lower than five-story hospital in text/photos (west facade alone ~14 window bays). Footprint is at most a fragment/addition. Modelled at photo/text scale centred on footprint, placement approximate. footprintProblem too-small. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix applied; HELD pending independent re-judge."""
FOOTPRINTS=[{'gersId': 'f1aa0bf9-4157-49b3-b3fc-d1c317c6fa1f', 'version': 2, 'outline': [[-96.158062, 42.793606], [-96.158116, 42.793606], [-96.158116, 42.793533], [-96.157908, 42.793533], [-96.157908, 42.793643], [-96.158062, 42.793643], [-96.158062, 42.793606]]}]
import json, math, sys
from pathlib import Path
REF="09001303"; NAME="Sacred Heart Hospital"; GERS="f1aa0bf9-4157-49b3-b3fc-d1c317c6fa1f"
ANG=0; EAVE=17.5; TOTAL=18.2
WALL=[0.38, 0.24, 0.2, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.3, 0.34, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-96.15802867, 42.793594)
WKB="01030000000100000007000000622f14b01d0a58c066f4a3e1946545405c3e92921e0a58c066f4a3e1946545405c3e92921e0a58c0fca5457d92654540b7f1272a1b0a58c0fca5457d92654540b7f1272a1b0a58c084d9041896654540622f14b01d0a58c084d9041896654540622f14b01d0a58c066f4a3e194654540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,3.2])  # stage-5: wall panels finer than stage-3 6.4 so painter sort cannot swallow proud window panels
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
def SILL(s,seg,t,w,h0,n_uv=None,off=0.0): _panel(s,seg,t,w+0.34,h0-0.2,h0-0.06,"trim",0.2+off,n_uv)  # Bedford stone sill

def massing(s):
    # five-storey block estimated from bay counts: depth E-W 26m, west frontage N-S 38m
    s.walls(-12.2,13.0,-19.0,-9.5,0,17.5)   # section 1 (south): RECESSED west face, four singles/floor
    s.walls(-13.4,13.0,-9.5,0.0,0,17.5)     # section 2: projecting, three doubles/floor, entrance
    s.walls(-12.2,13.0,0.0,9.5,0,17.5)      # section 3: recessed, four singles/floor
    s.walls(-13.4,13.0,9.5,19.0,0,17.5)     # section 4 (north): projecting, three doubles/floor
    s.box(-13.7,13.3,-19.3,19.3,17.5,18.2,"roof")  # flat roof slab / parapet cap
    s.walls(13.0,20.0,-8.0,8.0,0,3.6)       # single-storey senior-centre addition, east
    s.box(12.8,20.2,-8.2,8.2,3.6,3.95,"roof")

def openings(s):
    W1=((-12.2,-9.5),(-12.2,-19.0)); W2=((-13.4,0.0),(-13.4,-9.5)); W3=((-12.2,9.5),(-12.2,0.0)); W4=((-13.4,19.0),(-13.4,9.5))
    S=((-12.2,-19.0),(13.0,-19.0)); N=((13.0,19.0),(-13.4,19.0)); E=((13.0,-19.0),(13.0,19.0))
    for f in range(5):
        h0=1.3+f*3.3; h1=h0+1.95
        for t in (0.14,0.38,0.62,0.86): R(s,W1,t,1.1,h0,h1); R(s,W3,t,1.1,h0,h1)  # recessed 1st/3rd: four singles/floor
        for t in (0.2,0.5,0.8): R(s,W2,t,1.9,h0,h1); R(s,W4,t,1.9,h0,h1)          # projecting 2nd/4th: three doubles/floor
        for i in range(8): R(s,S,(i+0.5)/8,1.15,h0,h1)                            # south facade eight windows
        for t in (0.25,0.5,0.75): R(s,N,t,1.15,h0,h1)                             # north three singles (per text)
        for i in range(10): R(s,E,(i+0.5)/10,1.15,h0,h1)                          # east similar to west
    D(s,W2,0.5,2.0,0.5,3.35)  # west front entrance in projecting section 2
    s.steps(W2,0.5,w=3.4,top=0.5,n=4)  # stone steps
    for t in (0.25,0.5,0.75): R(s,((20.0,-8.0),(20.0,8.0)),t,1.7,1.1,2.9)  # senior-centre addition, subordinate

def refinement(s):
    for u0,v0,v1 in ((-12.2,-19.0,-9.5),(-13.4,-9.5,0.0),(-12.2,0.0,9.5),(-13.4,9.5,19.0)):  # bands follow section offsets
        s.band(u0,13.0,v0,v1,16.65,17.5,mat="trim",off=0.13)  # stone belt course at top, all sides
        s.band(u0,13.0,v0,v1,7.5,7.95,mat="trim",off=0.08)    # accent between 2nd-3rd floors
        s.band(u0,13.0,v0,v1,0,0.9,mat="trim",off=0.1)        # stone base
    s.box(-15.2,-13.4,-6.9,-2.6,3.6,3.92,"trim")  # entrance entablature on columns
    for cy in (-6.55,-4.75,-2.95): s.column(-14.95,cy,0.5,3.6,r=0.23,mat="trim")  # legible stone entrance columns

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6); s.B.c=tuple(s.T(*(0, 0)))  # outward() reference = building centre, not footprint centroid (stage-5)
    massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1923 Stripped Classicism hospital by William LaBarthe Steele, five-story asymmetrical brick-and-stone, matte face brick (dark brick, white mortar) with Bedford stone trim, front en')
if __name__=="__main__":
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-independent-rejudge","footprintProblem":"too-small"})
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())  # stage-5 baseColorFactor: trim is fixed warm cream in writer
    for _m in _d["materials"]:
        if _m["name"] in {'trim': [0.84, 0.8, 0.71, 1]}: _m["pbrMetallicRoughness"]["baseColorFactor"]={'trim': [0.84, 0.8, 0.71, 1]}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":"))); print(res)
