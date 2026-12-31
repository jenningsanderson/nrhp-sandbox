#!/usr/bin/env python3
"""Arizona State Capitol Building (74000455), 1700 W. Washington St., Phoenix.
Evidence: Arizona State Capitol Ionic/Federal Greek classicism, malapai rock, iron/tin cornice-roof, dome topped 16ft winged-victory statue facing front, H-plan wings (Section 7 + Photos). East block modelled as rotunda front, west wing + link within H footprint.
MATCH: score58.2 dist2.4 name Arizona State Capitol margin37. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg from east. Individual sculpt, no generator; panelized flat
strip-panel openings on modelled walls only, true intersecting roofs, attached
porches/dormers, flat roofs pale inset behind parapets, accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="74000455"; NAME='Arizona State Capitol Building'; GERS="d586ff6c-157d-4b14-af1f-7c55452390b5"
ANG=0; EAVE=14.5; TOTAL=26.0
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.52, 0.55, 0.55, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-112.09713911,33.44812338)
FOOTPRINTS=[{'gersId': 'd586ff6c-157d-4b14-af1f-7c55452390b5', 'version': 1, 'outline': [[-112.0969107, 33.4483823], [-112.0971284, 33.4483812], [-112.0971263, 33.4482205], [-112.0971509, 33.4482126], [-112.0973316, 33.4482117], [-112.0973327, 33.4483525], [-112.0975636, 33.4483513], [-112.0975621, 33.4481935], [-112.0975605, 33.448048], [-112.0975603, 33.4478873], [-112.0973316, 33.4478885], [-112.0973327, 33.4480363], [-112.0971549, 33.4480361], [-112.0971242, 33.44802], [-112.0971243, 33.4478716], [-112.0969065, 33.4478727], [-112.0969076, 33.4480217], [-112.0968969, 33.4480218], [-112.0968971, 33.4480503], [-112.0968609, 33.4480505], [-112.096862, 33.4482015], [-112.0969016, 33.4482013], [-112.0969017, 33.4482239], [-112.0969095, 33.4482239], [-112.0969107, 33.4483823]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("010300000001000000190000007ac8efc833065cc0794d599764b94040d260095a37065cc014121f8e64b9404037853a5137065cc0c972124a5fb94040ba9168b837065cc0db53cd075fb9404083b751ae3a065cc0a09740005fb9404035d5eeb23a065cc0384a5e9d63b94040ecd1657b3e065cc03e4f4d9363b9404010351b753e065cc0d06394675eb940406938656e3e065cc0e48409a359b94040d4788e6d3e065cc099e5fc5e54b9404083b751ae3a065cc093e00d6954b9404035d5eeb23a065cc0def5e34059b940405b892fc937065cc0b576363f59b940409ca96b4837065cc01afa27b858b940406709d74837065cc0526749db53b94040451152b733065cc0b7a283e453b94040f72eefbb33065cc0fcb26ac658b940405d250e8f33065cc0917241c758b94040f2e4e48f33065cc043bb54b659b94040b6700ff832065cc06d3a02b859b94040698eacfc32065cc05342b0aa5eb9404086bbc4a233065cc029c302a95eb94040511b30a333065cc08ee497665fb94040fd4ae7c333065cc08ee497665fb940407ac8efc833065cc0794d599764b94040",-112.09713911,33.44812338)
T,_th=uv_transform(ANG)
s=None

def _seg(p,q,h0,h1,mat="wall"):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(1,math.ceil(L/1.6)); m=max(1,math.ceil((h1-h0)/1.6))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
def rect(u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    if "N" in sides:_seg((u0,v1),(u1,v1),h0,h1,mat)
    if "S" in sides:_seg((u1,v0),(u0,v0),h0,h1,mat)
    if "E" in sides:_seg((u1,v0),(u1,v1),h0,h1,mat)
    if "W" in sides:_seg((u0,v1),(u0,v0),h0,h1,mat)
def slab(u0,u1,v0,v1,h0,h1,mat="trim"):
    n=max(1,math.ceil(max(u1-u0,v1-v0)/1.6))
    for i in range(n):
        if (u1-u0)>=(v1-v0): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h0,h1,mat=mat)
        else: s.box(u0,u1,v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n,h0,h1,mat=mat)
def flat(u0,u1,v0,v1,h,par=0.45,mat="wall"):
    rect(u0,u1,v0,v1,0,h,mat)
    slab(u0,u1,v1-0.28,v1,h,h+par,mat); slab(u0,u1,v0,v0+0.28,h,h+par,mat)
    slab(u0,u0+0.28,v0,v1,h,h+par,mat); slab(u1-0.28,u1,v0,v1,h,h+par,mat)
    slab(u0+0.35,u1-0.35,v0+0.35,v1-0.35,h-0.28,h-0.12,"roof")
def _rq(a,b,c,d,mat="roof"): s.B.roof_quad(mat,(s.T(*a[:2]),a[2]),(s.T(*b[:2]),b[2]),(s.T(*c[:2]),c[2]),(s.T(*d[:2]),d[2]))
def gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.28,mat="roof",gmat="wall"):
    if axis=="u":
        vm=(v0+v1)/2; n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            _rq((a-over if i==0 else a,v0-over,eave),(b+over if i==n-1 else b,v0-over,eave),(b+over if i==n-1 else b,vm,ridge),(a-over if i==0 else a,vm,ridge),mat)
            _rq((b+over if i==n-1 else b,v1+over,eave),(a-over if i==0 else a,v1+over,eave),(a-over if i==0 else a,vm,ridge),(b+over if i==n-1 else b,vm,ridge),mat)
        for u in (u0,u1): s.B.g.triangle(gmat,P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
    else:
        um=(u0+u1)/2; n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            _rq((u1+over,a-over if i==0 else a,eave),(u1+over,b+over if i==n-1 else b,eave),(um,b+over if i==n-1 else b,ridge),(um,a-over if i==0 else a,ridge),mat)
            _rq((u0-over,b+over if i==n-1 else b,eave),(u0-over,a-over if i==0 else a,eave),(um,a-over if i==0 else a,ridge),(um,b+over if i==n-1 else b,ridge),mat)
        for v in (v0,v1): s.B.g.triangle(gmat,P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
def hip(u0,u1,v0,v1,eave,ridge,inset,over=0.28,mat="roof"):
    u0-=over;u1+=over;v0-=over;v1+=over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n
            def rx(x): return a+(b-a)*(x-u0)/(u1-u0)
            _rq((x0,v0,eave),(x1,v0,eave),(rx(x1),vm,ridge),(rx(x0),vm,ridge),mat)
            _rq((x1,v1,eave),(x0,v1,eave),(rx(x0),vm,ridge),(rx(x1),vm,ridge),mat)
        s.B.g.triangle(mat,P(s.T(u1,v0),eave),P(s.T(u1,v1),eave),P(s.T(b,vm),ridge))
        s.B.g.triangle(mat,P(s.T(u0,v1),eave),P(s.T(u0,v0),eave),P(s.T(a,vm),ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset; n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            y0=v0+(v1-v0)*i/n; y1=v0+(v1-v0)*(i+1)/n
            def ry(y): return a+(b-a)*(y-v0)/(v1-v0)
            _rq((u1,y0,eave),(u1,y1,eave),(um,ry(y1),ridge),(um,ry(y0),ridge),mat)
            _rq((u0,y1,eave),(u0,y0,eave),(um,ry(y0),ridge),(um,ry(y1),ridge),mat)
        s.B.g.triangle(mat,P(s.T(u0,v1),eave),P(s.T(u1,v1),eave),P(s.T(um,b),ridge))
        s.B.g.triangle(mat,P(s.T(u1,v0),eave),P(s.T(u0,v0),eave),P(s.T(um,a),ridge))
def shed(u0,u1,v0,v1,h0,h1,axis="v",over=0.22,mat="roof"):
    # axis v: height h0 at v0 -> h1 at v1 ; axis u: h0 at u0 -> h1 at u1
    if axis=="v":
        n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            _rq((a,v0-over,h0),(b,v0-over,h0),(b,v1+over,h1),(a,v1+over,h1),mat)
        for u in (u0,u1): s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1),h0))
    else:
        n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            _rq((u0-over,b,h0),(u0-over,a,h0),(u1+over,a,h1),(u1+over,b,h1),mat)
        for v in (v0,v1): s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1,v),h0))
def barrel(u0,u1,v0,v1,eave,top,mat="roof"):
    vm=(v0+v1)/2; n=max(1,math.ceil((u1-u0)/2.2)); seg=10
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        for k in range(seg):
            t0=k/seg; t1=(k+1)/seg
            vv0=v0+(v1-v0)*t0; vv1=v0+(v1-v0)*t1
            hh0=eave+(top-eave)*math.sin(math.pi*t0)**0.8; hh1=eave+(top-eave)*math.sin(math.pi*t1)**0.8
            _rq((a,vv0,hh0),(b,vv0,hh0),(b,vv1,hh1),(a,vv1,hh1),mat)
    for u in (u0,u1):
        for k in range(seg):
            t0=k/seg; t1=(k+1)/seg
            s.B.g.triangle("wall",P(s.T(u,vm),eave),P(s.T(u,v0+(v1-v0)*t0),eave+(top-eave)*math.sin(math.pi*t0)**0.8),P(s.T(u,v0+(v1-v0)*t1),eave+(top-eave)*math.sin(math.pi*t1)**0.8))
def op(side,fixed,c,w,h0,h1,kind="rect"):
    # flat strip-panel opening on a modelled wall plane; trim backing, accent sub-panels <=1.1m
    def bx(a0,a1,hh0,hh1,mat,dep0,dep1):
        if side=="S": slab(a0,a1,fixed-dep1,fixed-dep0,hh0,hh1,mat)
        elif side=="N": slab(a0,a1,fixed+dep0,fixed+dep1,hh0,hh1,mat)
        elif side=="W": slab(fixed-dep1,fixed-dep0,a0,a1,hh0,hh1,mat)
        else: slab(fixed+dep0,fixed+dep1,a0,a1,hh0,hh1,mat)
    bx(c-w/2-0.09,c+w/2+0.09,h0-0.07,h1+0.07,"trim",0.01,0.06)
    n=max(1,math.ceil(w/1.1))
    for i in range(n):
        a0=c-w/2+w*i/n+0.03; a1=c-w/2+w*(i+1)/n-0.03
        bx(a0,a1,h0,h1,"accent",0.06,0.11)
    if h1-h0>1.2: bx(c-w/2,c+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11,0.14)
    if kind in ("arch","gothic"):
        steps=3 if kind=="arch" else 2
        for i in range(steps):
            ww=w*(1-(i+1)/(steps+1)); hh=h1+(0.16 if kind=="arch" else 0.3)*(i+1)
            bx(c-ww/2-0.07,c+ww/2+0.07,hh-0.18,hh,"trim",0.01,0.06)
            bx(c-ww/2,c+ww/2,hh-0.16,hh-0.02,"accent",0.06,0.11)
    if kind=="disc":
        bx(c-w/2,c+w/2,h0,h1,"trim",0.11,0.13)
def ops(side,fixed,centers,w,h0,h1,kind="rect"):
    for c in centers: op(side,fixed,c,w,h0,h1,kind)
def band(u0,u1,v0,v1,h0,h1,mat="trim"):
    slab(u0-0.07,u1+0.07,v1-0.02,v1+0.07,h0,h1,mat); slab(u0-0.07,u1+0.07,v0-0.07,v0+0.02,h0,h1,mat)
    slab(u0-0.07,u0+0.02,v0,v1,h0,h1,mat); slab(u1-0.02,u1+0.07,v0,v1,h0,h1,mat)
def porch(u0,u1,v0,v1,deck,roofh,edge="S",cols=4,roof="shed",rail=True):
    slab(u0,u1,v0,v1,0,deck,"trim")
    if edge in "SN":
        vv=v0+0.25 if edge=="S" else v1-0.25
        for i in range(cols): s.column(u0+0.35+(u1-u0-0.7)*(i/(cols-1) if cols>1 else 0.5),vv,deck,roofh,0.13)
        if roof=="shed": shed(u0,u1,v0,v1,roofh-0.35 if edge=="S" else roofh,roofh if edge=="S" else roofh-0.35,"v",0.15)
        else: hip(u0,u1,v0,v1,roofh,roofh+0.8,min(u1-u0,v1-v0)/2,0.15)
        if rail: slab(u0+0.2,u1-0.2,vv-0.05,vv+0.05,deck+0.75,deck+0.85,"trim")
    else:
        uu=u0+0.25 if edge=="W" else u1-0.25
        for i in range(cols): s.column(uu,v0+0.35+(v1-v0-0.7)*(i/(cols-1) if cols>1 else 0.5),deck,roofh,0.13)
        if roof=="shed": shed(u0,u1,v0,v1,roofh-0.35 if edge=="W" else roofh,roofh if edge=="W" else roofh-0.35,"u",0.15)
        else: hip(u0,u1,v0,v1,roofh,roofh+0.8,min(u1-u0,v1-v0)/2,0.15)
        if rail: slab(uu-0.05,uu+0.05,v0+0.2,v1-0.2,deck+0.75,deck+0.85,"trim")
def chim(u,v,h0,h1,w=0.7): s.chimney(u,v,h0,h1,w,mat="wall")
def dormer(side,fixed,c,base,w=1.1,h=1.4,depth=1.2):
    if side=="S":
        rect(c-w/2,c+w/2,fixed,fixed+depth,base,base+h,sides="EWS"); gable(c-w/2,c+w/2,fixed,fixed+depth,base+h,base+h+0.55,"v",0.1); op("S",fixed,c,w*0.62,base+0.25,base+h-0.15)
    elif side=="N":
        rect(c-w/2,c+w/2,fixed-depth,fixed,base,base+h,sides="EWN"); gable(c-w/2,c+w/2,fixed-depth,fixed,base+h,base+h+0.55,"v",0.1); op("N",fixed,c,w*0.62,base+0.25,base+h-0.15)
    elif side=="W":
        rect(fixed,fixed+depth,c-w/2,c+w/2,base,base+h,sides="NSW"); gable(fixed,fixed+depth,c-w/2,c+w/2,base+h,base+h+0.55,"u",0.1); op("W",fixed,c,w*0.62,base+0.25,base+h-0.15)
    else:
        rect(fixed-depth,fixed,c-w/2,c+w/2,base,base+h,sides="NSE"); gable(fixed-depth,fixed,c-w/2,c+w/2,base+h,base+h+0.55,"u",0.1); op("E",fixed,c,w*0.62,base+0.25,base+h-0.15)


def build():
    global s
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: shallow saucer dome (stepped rings, was grey cone) topped
    # by a winged-victory figure (dress/torso/head/arms/torch/wreath/spread
    # wings, was slab cross; not a spire), east portico with pediment (was hip).
    rect(1.6,21.4,-27.6,28.4,0,14.5)
    hip(1.6,21.4,-27.6,28.4,14.5,17.5,7.0)
    rect(-39.2,-18.2,-25.8,25.0,0,12.5)
    hip(-39.2,-18.2,-25.8,25.0,12.5,15.2,7.0)
    rect(-18.2,1.6,-9.4,9.6,0,13.5)
    hip(-18.2,1.6,-9.4,9.6,13.5,16.2,6.0)
    s.cyl(11.5,0,6.2,14.5,17.8,mat='wall',seg=24)       # drum
    s.cyl(11.5,0,6.45,17.35,17.8,mat='trim',seg=24)  # drum cornice ring
    for (r,h0,h1) in ((6.6,17.8,18.3),(6.4,18.3,18.95),(5.85,18.95,19.65),
                      (4.95,19.65,20.3),(3.85,20.3,20.9),(2.55,20.9,21.4),(1.45,21.4,21.8)):
        s.cyl(11.5,0,r,h0,h1,mat='roof',seg=24)          # saucer dome profile
    s.cyl(11.5,0,0.9,21.8,22.55,mat='wall',seg=16)      # lantern
    s.cyl(11.5,0,1.12,22.55,22.85,mat='roof',seg=16)
    slab(11.05,11.95,-0.45,0.45,22.85,23.05,'trim')     # figure pedestal
    s.cone(11.5,0,0.58,23.05,24.25,mat='trim',seg=12)   # flowing dress
    slab(11.3,11.7,-0.24,0.24,24.25,25.02,'trim')       # torso
    s.cyl(11.5,0,0.23,25.02,25.48,mat='trim',seg=10)    # head
    slab(11.62,12.38,-0.09,0.09,24.78,24.94,'trim')     # right arm, torch
    s.cone(12.48,0,0.17,24.9,25.38,mat='trim',seg=8)
    slab(10.82,11.38,-0.09,0.09,24.62,24.78,'trim')     # left arm, wreath
    slab(10.66,10.8,-0.3,0.3,24.28,24.42,'trim'); slab(10.66,10.8,-0.3,0.3,24.72,24.86,'trim')
    slab(10.66,10.8,-0.3,-0.16,24.42,24.72,'trim'); slab(10.66,10.8,0.16,0.3,24.42,24.72,'trim')
    for s2 in (-1,1):  # spread wings swept up/out behind the figure
        s.B.g.triangle('trim',P(s.T(11.32,s2*0.18),25.0),P(s.T(10.95,s2*2.25),26.0),P(s.T(11.28,s2*0.4),23.95))
        s.B.g.triangle('trim',P(s.T(11.3,s2*0.3),24.55),P(s.T(11.05,s2*1.7),25.35),P(s.T(11.28,s2*0.45),23.9))
    ops('E',21.4,[-22,-16,-10,10,16,22],1.6,2.0,5.2,'arch')
    ops('E',21.4,[-22,-16,-10,-4,4,10,16,22],1.5,7.2,11.8)
    op('E',21.4,0,2.6,0.2,5.4,'arch')
    ops('S',-27.6,[5,11,17],1.5,2.0,5.2,'arch'); ops('S',-27.6,[5,11,17],1.5,7.2,11.8)
    ops('N',28.4,[5,11,17],1.5,2.0,5.2,'arch'); ops('N',28.4,[5,11,17],1.5,7.2,11.8)
    ops('W',-39.2,[-18,-9,0,9,18],1.5,2.0,5.0,'arch'); ops('W',-39.2,[-18,-9,0,9,18],1.5,6.5,10.8)
    ops('S',-25.8,[-34,-28.7,-23.4],1.5,6.5,10.8); ops('N',25.0,[-34,-28.7,-23.4],1.5,6.5,10.8)
    ops('S',-9.4,[-14,-8.3,-2.6],1.4,6.5,10.8); ops('N',9.6,[-14,-8.3,-2.6],1.4,6.5,10.8)
    band(1.6,21.4,-27.6,28.4,13.6,14.5)
    band(-39.2,-18.2,-25.8,25.0,11.7,12.5)
    slab(21.4,25.75,-5.4,5.4,0,0.6,'trim')              # portico deck/steps
    for vc in (-4.2,-1.4,1.4,4.2):                      # Ionic columns + capitals
        s.column(24.6,vc,0.6,6.6,0.3,'trim')
        slab(24.2,25.0,vc-0.42,vc+0.42,6.6,6.88,'trim')
        slab(24.2,25.0,vc-0.42,vc+0.42,0.6,0.9,'trim')
    slab(21.4,25.2,-5.1,5.1,6.88,7.38,'trim')           # entablature
    _rq((25.2,-5.1,7.38),(21.4,-5.1,7.38),(21.4,0,9.05),(25.2,0,9.05),'roof')
    _rq((21.4,5.1,7.38),(25.2,5.1,7.38),(25.2,0,9.05),(21.4,0,9.05),'roof')
    s.B.g.triangle('wall',P(s.T(25.18,-5.1),7.38),P(s.T(25.18,5.1),7.38),P(s.T(25.18,0),9.05))
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.5m/total 26.0m from nomination form, documented dimensions and photo proportion; chimney/feature tops checked <= total.",photo_credit="NRHP nomination Text/Photos PDF (cache-az8-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
