#!/usr/bin/env python3
"""Saints Peter and Paul Roman Catholic Church (86002277), 30748-30832 242nd St., Harper.
Evidence: NPS nomination Text read + Photos viewed (cache-first iowa nps-cache; fetched paced sequential 2026-12-31, no 429; Hayesville photos in Text PDF, Photos PDF not digitized).
1898/99 brick Gothic church, main block 42x76 ft, tower on north facade forming front entry, south apse with two one-storey sacristies symmetrically at SE/SW corners each with bay window, polygonal apse between, common-bond orange brick with darker orange upper walls, pilasters, mock cornice with denticulation, diagonal brick buttresses at tower corners, rock-faced stone foundation, stone water table, 14 nave/sanctuary windows with brick Gothic arches/cast-stone sills/stained glass, segmental-arch sacristy windows, steeply pitched grey composition-shingle gabled roof polygonal at apse, hipped low sacristy roofs, brick chimney SW apse junction, cross-gabled tower with smaller diagonal cross-gable base for octagonal grey-slate spire, white ridge coping, decorative mid band, 5 ft spire cross. Photos confirm tall spire, lancets, sacristies.
Match/footprint: Footprint 14.2x18.2 m, area 132 m2 vs main block alone 12.8x23.2 m (~297 m2) plus tower/apse/sacristies: ML footprint truncated. Model built to nomination dimensions centred on anchor, extending beyond footprint N-S. footprintProblem: too-small.
Sculpt origin = footprint ring vertex-mean anchor (-92.00588061111111, 41.305412044444445). No arguments; writes candidate.gltf beside itself. No generator, no photo textures. HELD pending independent judge."""
FOOTPRINTS=[{"gersId": "3d61c47e-1c36-4b35-bfa2-f884cb8d42b2", "version": 4, "outline": [[-92.0059004, 41.3054347], [-92.0059011, 41.3054882], [-92.0059613, 41.3054877], [-92.0059591, 41.3053235], [-92.0058867, 41.305324], [-92.0058878, 41.3054046], [-92.0058463, 41.3054049], [-92.0057912, 41.3054053], [-92.0057916, 41.3054355], [-92.0059004, 41.3054347]]}]
REF="86002277"; NAME="Saints Peter and Paul Roman Catholic Church"; GERS="3d61c47e-1c36-4b35-bfa2-f884cb8d42b2"
EAVE=7.6; TOTAL=27.5
WALL=[0.62, 0.33, 0.2, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.3, 0.38, 0.46, 1]; TEXTURE="brick"
ANCHOR=(-92.00588061,41.30541204)

import math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
_kx=111320*math.cos(math.radians(ANCHOR[1]))
PTS=[[(lon-ANCHOR[0])*_kx,(lat-ANCHOR[1])*110540] for lon,lat in FOOTPRINTS[0]["outline"][:-1]]
T,_th=uv_transform(0)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06); _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11); _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.24,h0-0.04,h1+0.09,"trim",0.06); _strips(s,seg,t,w,h0,h1,"accent",0.085)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    _strips(s,seg,t,w*0.7,h1-0.75,h1-0.15,"trim",0.11)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.62
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.15)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045); _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.85
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def G(s,seg,t,w,h0,h1):  # tall Gothic lancet, pointed via stacked narrowing strips
    _strips(s,seg,t,w+0.24,h0-0.07,h1-0.5,"trim",0.06); _strips(s,seg,t,w,h0,h1-0.55,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i,ww in enumerate((w*0.82,w*0.55,w*0.26)):
        _strips(s,seg,t,ww,h1-0.55+i*0.18,h1-0.37+i*0.18,"accent",0.085,n=3)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1); _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def OCC(s,seg,t,w,h):
    _strips(s,seg,t,w+0.24,h-w/2-0.1,h+w/2+0.1,"trim",0.06,n=3); _strips(s,seg,t,w,h-w/2,h+w/2,"accent",0.09,n=3)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # stage 1: nomination-size massing centred on anchor: nave 12.8 wide x 23.2 long, north tower, south polygonal apse, sacristies
    s.walls(-6.4,6.4,-9.6,9.6,0,7.6)  # nave main block (tower/apse extend beyond)
    s.roof_gable(-6.4,6.4,-9.6,9.6,7.6,12.6,axis="v",over=0.35)  # steep grey gable, ridge N-S
    s.walls(-2.3,2.3,9.6,12.6,0,15.2)  # north tower / front entry
    s.prism([(-3.4,-9.6),(3.4,-9.6),(4.6,-11.2),(2.6,-13.0),(-2.6,-13.0),(-4.6,-11.2)],0,7.6,mat="wall",cap="roof")  # polygonal apse, south
    s.pyramid(0,-11.1,4.7,1.9,7.6,10.6)  # polygonal apse roof
    for u0,u1 in ((-6.4,-3.6),(3.6,6.4)):
        s.walls(u0,u1,-12.4,-9.6,0,4.3)  # one-storey sacristies SE/SW
        s.roof_hip(u0,u1,-12.4,-9.6,4.3,5.6,inset=1.25,over=0.28)  # low hipped sacristy roofs
    s.chimney(-4.9,-9.2,9.5,12.9,w=0.85)  # brick chimney SW apse junction
    # tower cross-gables + diagonal base + octagonal spire
    s.roof_gable(-2.55,2.55,9.35,12.85,15.2,17.6,axis="v",over=0.22)
    s.roof_gable(-2.55,2.55,9.35,12.85,15.2,17.6,axis="u",over=0.22)
    s.cyl(0,11.1,2.05,16.9,18.1,mat="wall",seg=8)  # diagonal cross-gable transition to spire
    s.cone(0,11.1,1.95,18.1,26.2,mat="roof",seg=8)  # octagonal grey-slate spire
    s.box(-0.09,0.09,11.01,11.19,26.2,27.5,"trim"); s.box(-0.42,0.42,11.03,11.17,26.95,27.12,"trim")  # 5 ft spire cross
    # === STAGE2 ===
    E=((6.4,-9.6),(6.4,9.6)); W=((-6.4,9.6),(-6.4,-9.6)); TN=((-2.3,12.6),(2.3,12.6))
    TE=((2.3,9.6),(2.3,12.6)); TW=((-2.3,12.6),(-2.3,9.6))
    for seg in (E,W):
        for t in (0.14,0.32,0.5,0.68,0.86): G(s,seg,t,1.15,2.1,6.35)  # tall Gothic nave lancets, stained glass
    A(s,TN,0.5,2.2,0.25,4.3); D(s,TN,0.5,1.45,0.25,3.4)  # stage5: stronger tower front entry
    s.roof_gable(-1.6,1.6,12.55,13.45,4.55,5.65,axis="v",over=0.12)  # entry gablet projecting north
    for u in (-1.35,1.35): s.column(u,13.25,0.25,4.55,r=0.16)
    s.steps(TN,0.5,w=3.0,top=0.25,n=2)
    for seg in (TN,TE,TW):
        G(s,seg,0.5,1.05,11.2,15.0)  # belfry lancets
        R(s,seg,0.5,0.62,6.4,9.6)  # tower slit windows
    R(s,TN,0.5,0.7,4.6,6.0)
    for seg,t in (((-4.6,-11.2),(-2.6,-13.0)),0.5),(((2.6,-13.0),(4.6,-11.2)),0.5),(((-2.6,-13.0),(2.6,-13.0)),0.5):
        G(s,seg,t,1.0,2.1,6.0)  # apse lancets
    for u0,u1 in ((-6.4,-3.6),(3.6,6.4)):
        seg=((u0,-12.4),(u1,-12.4)); R(s,seg,0.5,1.5,1.25,3.35)  # sacristy bay window, south
        seg2=((u1,-12.4),(u1,-9.6)) if u0>0 else ((u0,-9.6),(u0,-12.4)); R(s,seg2,0.5,0.95,1.35,3.25)  # segmental-arch sacristy window
    # === STAGE3 ===
    s.band(-6.4,6.4,-9.6,9.6,0,0.85,mat="trim",off=0.09)  # rock-faced stone foundation
    s.band(-6.4,6.4,-9.6,9.6,0.95,1.25,mat="trim",off=0.11)  # stone water table
    s.band(-6.4,6.4,-9.6,9.6,6.95,7.6,mat="wall",off=0.12)  # denticulated mock cornice / darker upper brick
    s.band(-2.3,2.3,9.6,12.6,10.55,10.85,mat="trim",off=0.10)
    s.band(-2.3,2.3,9.6,12.6,14.85,15.2,mat="trim",off=0.10)
    for seg in (E,W):
        a,b=seg
        for t in (0.05,0.23,0.41,0.59,0.77,0.95):  # brick pilasters between lancets
            u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t; s.box(u-0.2,u+0.2,v-0.2,v+0.2,0.85,6.95,"wall")
    # stage5: stepped diagonal buttresses at tower corners (tapered in 3 lifts, trim weatherings)
    for u in (-2.3,2.3):
        for v in (9.6,12.6):
            s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,2.6,"wall"); s.box(u-0.62,u+0.62,v-0.62,v+0.62,2.6,2.82,"trim")
            s.box(u-0.42,u+0.42,v-0.42,v+0.42,2.82,5.2,"wall"); s.box(u-0.48,u+0.48,v-0.48,v+0.48,5.2,5.4,"trim")
            s.box(u-0.3,u+0.3,v-0.3,v+0.3,5.4,7.6,"wall")
    # stage5: apse corner pilasters so polygonal plan reads; sacristy bays project
    for u,v in ((-3.4,-9.6),(3.4,-9.6),(4.6,-11.2),(2.6,-13.0),(-2.6,-13.0),(-4.6,-11.2)):
        s.box(u-0.24,u+0.24,v-0.24,v+0.24,0,7.6,"wall")
    for cu in (-5.0,5.0):
        s.walls(cu-1.1,cu+1.1,-12.9,-12.4,0.7,3.7); s.roof_hip(cu-1.1,cu+1.1,-12.9,-12.4,3.7,4.25,inset=0.7,over=0.14)
        R(s,((cu-1.1,-12.9),(cu+1.1,-12.9)),0.5,1.3,1.25,3.35)
    s.cyl(0,11.1,0.87,21.85,22.18,mat="trim",seg=8)  # stage5: flush spire band (cone r~0.80 here, was floating r1.55 ring)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6 m, total 27.5 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"stage-5 fix pending re-judge; footprint too-small, coordinator rematch","footprintProblem":"too-small"}))
