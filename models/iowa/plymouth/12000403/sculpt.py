#!/usr/bin/env python3
"""Akron Opera House (12000403). Evidence: NPS nomination Text Section 7 read + Photos viewed (paced fetch 2026-12-31, no 429; cache iowa-2026-12-31/nps-cache). 1905-06 Late 19th/20th Century Revival opera house/commercial block, NW corner Reed and 2nd, rectangular three stories 46x90ft, front height 48ft, flat roof with two-foot corbelled cornice. Street walls south and east tan/pressed brick, west/north common red brick (west later stucco). Round windows, brick quoining, commercial storefronts large glass, cast-iron columns, flat brick arches. First floor two commercial spaces entered from front, storefront entry south and east; grand central staircase/box office. Photos in Text PDF (Photos PDF not digitized): south front six tall second-floor windows, three round third-floor windows, sign band 'Ye Olde Opera House', storefronts; east side tall windows, round windows, fire escape to balcony/second floor, taller blank stage house at north rear. Match: Assumptive candidate 73a571bc score 22.5 dist 17.5m area 116.7m2 rectangle 9.9x11.7m vs documented 14.0x27.4m (384m2): footprint covers only SE portion. Modelled at documented size with SE corner on footprint corner, extending north-west toward NRHP point. footprintProblem too-small. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix applied; HELD pending independent re-judge."""
FOOTPRINTS=[{'gersId': '73a571bc-d4e9-4c68-b424-eadc414db28c', 'version': 4, 'outline': [[-96.559889, 42.830603], [-96.56001, 42.830603], [-96.56001, 42.830497], [-96.559889, 42.830497], [-96.559889, 42.830603]]}]
import json, math, sys
from pathlib import Path
REF="12000403"; NAME="Akron Opera House"; GERS="73a571bc-d4e9-4c68-b424-eadc414db28c"
ANG=0; EAVE=14.6; TOTAL=16.0
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.5, 0.27, 0.21, 1]; TEXTURE="brick"  # common red brick west/north; glass/fire-escape use dark roof mat; TEXTURE="brick"
ANCHOR=(-96.5599495, 42.83055)
WKB="01030000000100000005000000f818ac38d52358c0d17af832516a4540b6db2e34d72358c0d17af832516a4540b6db2e34d72358c08b36c7b94d6a4540f818ac38d52358c08b36c7b94d6a4540f818ac38d52358c0d17af832516a4540"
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
def SILL(s,seg,t,w,h0,n_uv=None,off=0.0): _panel(s,seg,t,w+0.3,h0-0.16,h0-0.04,"trim",0.2+off,n_uv)  # stone sill; flat arch is trim head in R frame

def massing(s):
    s.walls(-9.1,4.94,-5.86,12.0,0,14.6)   # front block: documented 46ft wide, front height 48ft=14.6m, SE corner on footprint
    s.walls(-9.1,4.94,12.0,21.54,0,16.0)   # taller blank stage house, north rear (total depth 90ft)
    s.box(-9.0,4.84,-5.76,11.9,14.55,14.75,"roof")  # flat roof, front block (cornice band in refinement)
    s.box(-9.3,5.14,11.8,21.74,16.0,16.35,"roof")    # flat stage-house roof
    s.box(-9.18,-9.06,-5.86,12.0,0,14.6,"accent"); s.box(-9.18,-9.06,12.0,21.54,0,16.0,"accent")  # west common red brick (later stucco noted)
    s.box(-9.1,4.94,21.5,21.62,0,16.0,"accent")  # north common red brick; south/east stay tan pressed brick

def openings(s):
    S=((-9.1,-5.86),(4.94,-5.86)); E=((4.94,-5.86),(4.94,21.54)); N=((4.94,21.54),(-9.1,21.54)); W=((-9.1,21.54),(-9.1,-5.86))
    for t in (0.16,0.38,0.62,0.84): R(s,S,t,2.5,0.25,3.6,mat="roof")  # south storefront glass panels
    D(s,S,0.5,1.6,0.1,3.2,mat="roof")                                  # central theatre/box-office entry
    for i in range(6): R(s,S,(i+0.5)/6,1.15,6.2,10.4,mat="roof")       # six tall second-floor front windows (photo)
    for t in (0.25,0.5,0.75): DISC(s,S,t,1.25,12.22,mat="roof")  # three round third-floor windows
    for t in (0.08,0.2): R(s,E,t,2.4,0.25,3.6,mat="roof")              # east storefronts
    for t in (0.1,0.22,0.34,0.46): R(s,E,t,1.15,6.2,10.4,mat="roof")  # east tall windows
    for t in (0.14,0.3): DISC(s,E,t,1.15,12.18,mat="roof")  # east round windows
    for t in (0.58,0.72): R(s,E,t,0.95,8.5,11.0,mat="roof")            # stage-house east windows, sparse
    for t in (0.3,0.7): R(s,N,t,1.0,9.0,11.5,mat="roof",off=0.1)       # north rear windows, proud of red overlay
    D(s,E,0.3,1.2,0.1,2.8,mat="roof")

def refinement(s):
    s.band(-9.1,4.94,-5.86,21.54,13.9,14.6,mat="trim",off=0.14)  # two-foot corbelled cornice band
    for i in range(16): s.box(-8.7+i*0.85,-8.38+i*0.85,-6.12,-5.9,13.52,13.9,"trim")  # corbel dentils, south
    for i in range(20): s.box(4.9,5.12,-5.2+i*0.85,-4.88+i*0.85,13.52,13.9,"trim")     # corbel dentils, east
    _panel(s,((-9.1,-5.86),(4.94,-5.86)),0.5,12.6,4.55,5.65,"roof",0.13)  # sign band, south front only
    for i in range(15):  # pale lettering ticks on sign band (simplified, no texture lettering)
        if i in (3,7,11): continue
        _panel(s,((-9.1,-5.86),(4.94,-5.86)),0.16+i*0.045,0.34,4.82,5.38,"trim",0.22)
    s.band(-9.1,4.94,-5.86,21.54,0,0.5,mat="trim",off=0.08)      # stone foundation
    for cx,cy in [(-9.1,-5.86),(4.94,-5.86),(4.94,12.0)]:        # alternating brick quoins, street corners
        for i in range(12):
            ext=0.36 if i%2 else 0.26; s.box(cx-ext,cx+ext,cy-ext,cy+ext,i*1.22,i*1.22+0.95,"trim")
    for cx in (-8.6,-5.2,-1.8,1.6,4.5): s.column(cx,-6.08,0.1,4.55,r=0.12,mat="roof")  # cast-iron storefront columns
    for hz in (5.9,9.9):  # east fire escape: OPEN slatted platforms/rails, windows visible through
        s.box(5.74,5.86,1.5,7.5,hz,hz+0.12,"roof")  # outer edge beam only, no solid deck
        for i in range(11): s.box(4.96,5.84,1.55+i*0.58,1.64+i*0.58,hz,hz+0.07,"roof")  # deck slats
        s.box(5.78,5.86,1.5,7.5,hz+0.98,hz+1.08,"roof"); s.box(5.78,5.86,1.5,7.5,hz+0.52,hz+0.6,"roof")  # rails
        for i in range(6): s.box(5.78,5.86,1.55+i*1.18,1.63+i*1.18,hz,hz+1.08,"roof")  # rail posts
    for i in range(9):  # open stair flight between platforms, stepped treads
        s.box(5.02,5.8,2.0+i*0.58,2.48+i*0.58,6.25+i*0.42,6.34+i*0.42,"roof")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6); s.B.c=tuple(s.T(*(-2.08, 7.84)))  # outward() reference = building centre, not footprint centroid (stage-5)
    massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1905-06 Late 19th/20th Century Revival opera house/commercial block, NW corner Reed and 2nd, rectangular three stories 46x90ft, front height 48ft, flat roof with two-foot corbelled')
if __name__=="__main__":
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-independent-rejudge","footprintProblem":"too-small"})
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())  # stage-5 baseColorFactor: trim is fixed warm cream in writer
    for _m in _d["materials"]:
        if _m["name"] in {'trim': [0.85, 0.76, 0.6, 1]}: _m["pbrMetallicRoughness"]["baseColorFactor"]={'trim': [0.85, 0.76, 0.6, 1]}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":"))); print(res)
