#!/usr/bin/env python3
"""Fremont County Courthouse, Clay St. Sidney (81000238).
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch). 1889 brick courthouse, Clay St. between Illinois and Indiana, courthouse square; rather plain for period, chief features entrance porch with round arches on squat medieval-looking granite columns and brick wall dormers with triangular pediments and oculus windows; numerals 1889 over arch above main entry, cement steps between short granite columns; stucco once covered (alteration note), rear entrance widened, aluminum windows/doors later. Photo: two stories on raised basement, squat central entrance tower west of centre with hipped cap and shed dormers, hipped main roof, stone bands.
Match/footprint: Matched GERS score 38.2 dist 1.8 m, 328.4 m2 L-outline (19.9x18.4 m, NE notch) height 4.18 m in Overture (too low for 2-storey+tower); outline treated as clipped/merged plan, tower modelled within south front. footprintProblem wrong-shape: L notch and straightened walls contradict rectangular courthouse+tower massing in photo; anchor unverified.
u/v local metres (ANG=0); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b4a7e972-4965-47fc-bd56-2bd0fcd99d3d', 'version': 4, 'outline': [[-95.643655, 40.745893], [-95.643848, 40.745893], [-95.643848, 40.745727], [-95.643612, 40.745727], [-95.643612, 40.745796], [-95.643655, 40.745796], [-95.643655, 40.745893]]},
]
import math, sys
from pathlib import Path
REF="81000238"; NAME="Fremont County Courthouse"; GERS="b4a7e972-4965-47fc-bd56-2bd0fcd99d3d"
ANG=0; EAVE=8.4; TOTAL=18.2  # stage-5 tall entrance tower
WALL=[0.46, 0.31, 0.25, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.2, 0.26, 0.34, 1]; TEXTURE="brick"  # stage-5 brick desaturated
ANCHOR=(-95.64370500,40.74580533)
WKB="010300000001000000070000000ababda431e957c05da8fc6b795f444015e63dce34e957c05da8fc6b795f444015e63dce34e957c0425f7afb735f44400bd462f030e957c0425f7afb735f44400bd462f030e957c06abe4a3e765f44400ababda431e957c06abe4a3e765f44400ababda431e957c05da8fc6b795f4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06); _strips(s,seg,t,w,h0,h1,mat,0.085,n=1)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11); _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1,transom=True):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06); _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    if transom: R(s,seg,t,w,h1+0.14,h1+0.58)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.55
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,"accent",0.085,n=1)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1); _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)
def G(s,seg,t,w,h0,h1):
    # pointed lancet: trim surround, strip glass tapering to point, centre mullion
    a,b=s.T(*seg[0]),s.T(*seg[1]); spring=h1-w*0.75
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring),(0,h1+0.12),(-.5,spring)]
    s.B.poly(a,b,t,w+0.32,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,"accent",0.085,n=1)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+(h1-spring)*(1-abs(x)/(w/2))
        _strips(s,seg,t+x/L,w/5,spring,max(spring+0.05,top),"accent",0.085,n=1)
    _strips(s,seg,t,0.08,h0,h1-0.25,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.14,h0-0.02,"trim",0.11)

def massing(s):
    s.walls(-12.06,7.84,-8.66,1.5,0,EAVE); s.roof_hip(-12.06,7.84,-8.66,1.5,EAVE,11.2,5.5,over=0.35)
    s.walls(-12.06,4.22,1.5,9.69,0,EAVE); s.roof_hip(-12.06,4.22,1.5,9.69,EAVE,11.0,4.5,over=0.35)
    s.walls(-5.7,-1.9,-10.0,-6.7,0,15.6)                    # tall narrow entrance tower, south front (stage-5)
    s.pyramid(-3.8,-8.35,2.15,1.85,15.6,TOTAL)
    s.box(-6.6,-1.0,-11.6,-10.0,0,0.9,"trim")               # entrance steps platform
    for u in (-6.25,-4.95,-3.65,-2.35,-1.35): s.column(u,-10.95,0.9,3.55,r=0.3,mat="trim")  # squat granite columns
    s.box(-6.6,-1.0,-11.35,-9.9,3.55,4.35,"wall")           # porch arch band block
    s.box(-6.75,-0.85,-11.5,-9.85,4.35,4.6,"trim")          # porch cornice

def openings(s):
    S=((-12.06,-8.66),(7.84,-8.66)); N=((4.22,9.69),(-12.06,9.69)); W=((-12.06,9.69),(-12.06,-8.66)); E=((7.84,-8.66),(7.84,1.5))
    for seg,ts in [(S,[0.08,0.18,0.72,0.84,0.95]),(N,[0.15,0.35,0.55,0.75,0.92]),(W,[0.2,0.45,0.7,0.9]),(E,[0.3,0.7])]:
        for t in ts: R(s,seg,t,1.15,1.5,4.1); R(s,seg,t,1.15,5.2,7.9)
    TF=((-6.6,-11.35),(-1.0,-11.35))  # arches on porch face
    for t in (0.22,0.5,0.78): A(s,TF,t,1.05,0.9,3.35)       # round-arch porch openings
    for t in (0.32,0.68): R(s,((-5.7,-10.0),(-1.9,-10.0)),t,0.95,5.4,8.0); R(s,((-5.7,-10.0),(-1.9,-10.0)),t,0.85,9.8,12.6); R(s,((-5.7,-10.0),(-1.9,-10.0)),t,0.8,13.4,15.0)
    for seg in (((-1.9,-10.0),(-1.9,-6.7)),((-5.7,-6.7),(-5.7,-10.0))):
        R(s,seg,0.5,0.9,5.4,8.0); R(s,seg,0.5,0.8,9.8,12.6); R(s,seg,0.5,0.75,13.4,15.0)
    for u in (-9.5,1.5,5.5): s.dormer(u,-7.9,"S",8.0,w=2.0,h=2.1,depth=1.7)  # pedimented wall dormers enlarged
    for u in (-9.5,-4.0,1.0): s.dormer(u,8.9,"N",8.0,w=2.0,h=2.1,depth=1.7)
    s.steps(((-6.6,-11.3),(-1.0,-11.3)),0.5,w=3.4,top=0.9,n=4)

def refine(s):
    for h0,h1,mat in [(0,1.1,"trim"),(4.55,4.85,"trim"),(8.05,8.4,"trim")]:  # L-plan bands, no floating notch strips
        for a,b in [((-12.06,-8.66),(7.84,-8.66)),((7.84,-8.66),(7.84,1.5)),((7.84,1.5),(4.22,1.5)),((4.22,1.5),(4.22,9.69)),((4.22,9.69),(-12.06,9.69)),((-12.06,9.69),(-12.06,-8.66))]:
            s.seg(a,b,h0,h1,mat,0.07)
    s.band(-5.7,-1.9,-10.0,-6.7,8.7,9.05,off=0.1); s.band(-5.7,-1.9,-10.0,-6.7,13.0,13.35,off=0.1); s.band(-5.7,-1.9,-10.0,-6.7,15.05,15.6,off=0.14)
    for u in (-9.5,1.5,5.5): s.win(((-12.06,-8.66),(7.84,-8.66)),(u+12.06)/19.9,0.9,8.7,9.6,kind="disc")  # oculi enlarged  # dormer oculi
    s.box(-4.55,-3.05,-10.18,-10.0,4.25,4.85,"trim")        # 1889 date panel over arch

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4 m, total 18.2 m from nomination/photo proportion; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix per JUDGE.md HELD pending independent re-judge; footprint/anchor caveats unchanged (see README)"}))
