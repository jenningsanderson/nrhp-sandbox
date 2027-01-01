#!/usr/bin/env python3
"""Trinity Memorial Episcopal Church (90001217). Evidence: NPS nomination Text Section 7 read + Photos viewed (paced fetch 2026-12-31, no 429; cache iowa-2026-12-31/nps-cache). Victorian Gothic/Romanesque church 33x63ft, reddish brick trimmed brown sandstone, rusticated stone foundation/entry/belfry quoins, pointed-arch stained glass with stone drip molds, wall buttresses. Entrance west double door in tower; small portico sandstone pillars and arch, five cut-stone steps, tin gabled porch roof, dentil frieze. NW-corner tower castellated, flat roof, pointed-arch bell openings three sides, bell visible. Front gable large central stained window flanked by small singles, trefoil window in peak, cross-shaped sandstone finials each gable. Medium window centre of north and south sides flanked by buttress pilasters, small windows beside; cross-gabled roof, steep asphalt shingles, parapeted gable ends, north organ extension and south sacristy extension, east apse with hipped roof and four small windows, triangular eyebrow dormers 2 north / 3 south. Photo 1 confirms castellated tower, portico, front lancets. Match: Candidate 02571336 score 35.5 dist 4.5m area 154.7m2 rectangle 16.8x9.2m vs documented 19.2x10.1m and no transept/apse/tower projection: main rectangle only. Modelled at documented size centred on footprint. footprintProblem too-small. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix applied; HELD pending independent re-judge."""
FOOTPRINTS=[{'gersId': '02571336-4a25-477b-808f-6e6f2c235bde', 'version': 4, 'outline': [[-95.788406, 42.163099], [-95.788609, 42.163099], [-95.788609, 42.163016], [-95.788406, 42.163016], [-95.788406, 42.163099]]}]
import json, math, sys
from pathlib import Path
REF="90001217"; NAME="Trinity Memorial Episcopal Church"; GERS="02571336-4a25-477b-808f-6e6f2c235bde"
ANG=0; EAVE=5.2; TOTAL=10.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.24, 0.3, 0.42, 1]; TEXTURE="brick"  # stained glass, muted blue (not purple); TEXTURE="brick"
ANCHOR=(-95.7885075, 42.1630575)
WKB="01030000000100000005000000177e703e75f257c05281936de01445403315e29178f257c05281936de01445403315e29178f257c0c45c52b5dd144540177e703e75f257c0c45c52b5dd144540177e703e75f257c05281936de0144540"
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
def SILL(s,seg,t,w,h0,n_uv=None,off=0.0): _panel(s,seg,t,w+0.3,h0-0.18,h0-0.05,"trim",0.2+off,n_uv)  # sandstone sill

def massing(s):
    s.walls(-9.6,9.6,-5.05,5.05,0,5.2)   # documented 63x33ft = 19.2x10.1m, entrance west
    s.roof_gable(-9.6,9.6,-5.05,5.05,5.2,9.8,axis="u",over=0.3)  # steep cross-gabled main roof
    s.walls(3.0,7.0,-6.1,6.1,0,4.8)      # transept extensions (organ N / sacristy S)
    s.roof_gable(3.0,7.0,-6.1,6.1,4.8,8.7,axis="v",over=0.3)
    s.walls(-9.6,-6.1,1.4,5.05,0,10.0)   # NW castellated bell tower, flat roof
    s.walls(9.6,11.2,-3.0,3.0,0,4.4)     # east apse
    s.roof_hip(9.6,11.2,-3.0,3.0,4.4,6.2,inset=1.2,over=0.25)
    s.walls(-11.2,-9.6,1.9,4.7,0,3.4,sides="NS")  # west portico cheeks
    s.roof_gable(-11.2,-9.6,1.9,4.7,3.4,4.5,axis="u",over=0.2)  # tin gabled porch roof

def openings(s):
    W=((-9.6,5.05),(-9.6,-5.05)); S=((-9.6,-5.05),(9.6,-5.05)); N=((9.6,5.05),(-9.6,5.05))
    G(s,W,0.62,1.9,1.4,4.9)   # large central front lancet, sandstone drip-mold tiers
    G(s,W,0.38,0.8,1.8,3.9); G(s,W,0.86,0.8,1.8,3.9)  # flanking singles
    DISC(s,W,0.62,0.85,6.9)   # trefoil/rose window in gable peak
    D(s,((-9.6,4.7),(-9.6,1.9)),0.5,1.5,0.75,3.0)  # west double door in tower
    s.steps(((-11.2,4.7),(-11.2,1.9)),0.5,w=2.2,top=0.75,n=5)  # five cut-stone steps
    for t in (0.3,0.52):
        G(s,S,t,1.5,1.5,4.5); G(s,N,t,1.5,1.5,4.5)  # medium side lancets between buttresses
    G(s,S,0.16,0.85,1.8,3.8); G(s,S,0.68,0.85,1.8,3.8); G(s,N,0.68,0.85,1.8,3.8)
    G(s,((3.0,-6.1),(7.0,-6.1)),0.5,1.1,1.7,4.0)  # sacristy south window
    G(s,((7.0,6.1),(3.0,6.1)),0.5,1.1,1.7,4.0)    # organ extension north window
    for t in (0.2,0.4,0.6,0.8): G(s,((11.2,-3.0),(11.2,3.0)),t,0.7,1.7,3.6)  # four apse windows
    for seg,nuv in [(((-9.6,5.05),(-6.1,5.05)),None),(((-9.6,5.05),(-9.6,1.4)),None),(((-6.1,1.4),(-6.1,5.05)),(1,0))]:
        G(s,seg,0.5,1.2,7.6,9.6,mat="roof",n_uv=nuv)  # dark pointed-arch bell openings, three sides
        BELL(s,seg,0.5,8.05,n_uv=nuv)  # bell visible in opening

def refinement(s):
    s.band(-9.6,9.6,-5.05,5.05,0,0.9,mat="trim",off=0.1)  # rusticated sandstone foundation
    s.band(-9.6,-6.1,1.4,5.05,9.85,10.15,mat="trim",off=0.12)
    for i in range(5):  # castellated battlements, tower top west+north
        s.box(-9.75,-9.45,1.55+i*0.72,1.95+i*0.72,10.15,10.6,"wall")
        s.box(-9.45+i*0.72,-9.05+i*0.72,4.9,5.2,10.15,10.6,"wall")
    for x in (-4.5,0.5,8.6):
        s.box(x-0.28,x+0.28,-5.45,-5.05,0,4.6,"wall"); s.box(x-0.28,x+0.28,5.05,5.45,0,4.6,"wall")  # buttress pilasters
    for cx,cy in [(-11.05,2.05),(-11.05,4.55)]: s.column(cx,cy,0.75,3.4,r=0.17,mat="trim")  # portico pillars
    s.box(-9.72,-9.48,-0.12,0.12,9.8,10.9,"trim"); s.box(-9.72,-9.48,-0.55,0.55,10.35,10.6,"trim")  # west cross finial
    s.box(9.48,9.72,-0.12,0.12,9.8,10.9,"trim"); s.box(9.48,9.72,-0.55,0.55,10.35,10.6,"trim")  # east cross finial
    for i in range(9):  # rusticated sandstone quoins, tower NW corner, alternating blocks
        hh=0.95+i*1.0; ext=0.34 if i%2 else 0.24
        s.box(-9.6-ext,-9.6+0.24,5.05-0.24,5.05+ext,hh,hh+0.82,"trim")
    s.box(-11.35,-11.05,1.75,4.85,3.28,3.52,"trim")  # portico entablature/dentil frieze band
    for x,sgn in [(-3.0,1),(1.5,1),(-4.5,-1),(-0.5,-1),(2.2,-1)]:  # triangular eyebrow dormers 2N/3S, roof mat
        y0,y1=(2.45,3.6) if sgn>0 else (-3.6,-2.45)
        s.box(x-0.68,x+0.68,y0,y1,6.42,6.78,"roof")  # low eyebrow body sunk in slope
        fy=3.6 if sgn>0 else -3.6
        s.B.g.triangle("roof",[s.T(x-0.68,fy)[0],6.42,-s.T(x-0.68,fy)[1]],[s.T(x+0.68,fy)[0],6.42,-s.T(x+0.68,fy)[1]],[s.T(x,fy)[0],7.28,-s.T(x,fy)[1]])
        seg=((x+0.68,fy),(x-0.68,fy)) if sgn>0 else ((x-0.68,fy),(x+0.68,fy))
        R(s,seg,0.5,0.52,6.48,6.82)  # small dormer light

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6); s.B.c=tuple(s.T(*(0, 0)))  # outward() reference = building centre, not footprint centroid (stage-5)
    massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Victorian Gothic/Romanesque church 33x63ft, reddish brick trimmed brown sandstone, rusticated stone foundation/entry/belfry quoins, pointed-arch stained glass with stone drip molds')
if __name__=="__main__":
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-independent-rejudge","footprintProblem":"too-small"})
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())  # stage-5 baseColorFactor: trim is fixed warm cream in writer
    for _m in _d["materials"]:
        if _m["name"] in {'trim': [0.63, 0.49, 0.37, 1]}: _m["pbrMetallicRoughness"]["baseColorFactor"]={'trim': [0.63, 0.49, 0.37, 1]}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":"))); print(res)
