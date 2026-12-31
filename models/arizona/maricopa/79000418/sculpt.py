#!/usr/bin/env python3
"""Adams School (79000418), 800 W. Adams St, Phoenix.
Evidence: Section 7: 1911 two-story Neoclassical Revival main school (33,492sqft), Tucson buff pressed brick, portico 4 Tuscan columns up 8 steps, entablature with school name, denticulated cornice, tall rear chimney; complex has 2 further buildings not in matched footprint. Photos viewed.
MATCH: score90 point-in-footprint margin77.5; footprint 54x40m = main building, complex partial flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north (0deg). Individual sculpt, no generator; panelized flat
strip-panel openings on modelled walls only, dense regular rhythm incl.
secondary elevations, roofs cover every range, attached porches/dormers,
pale inset flat roofs behind parapets, accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="79000418"; NAME='Adams School'; GERS="d0e5b70a-823e-4dc9-9621-b10bac0dbba5"
ANG=0; EAVE=10; TOTAL=12
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.55, 0.5, 0.45, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.08368955,33.44962597)
FOOTPRINTS=[{'gersId': 'd0e5b70a-823e-4dc9-9621-b10bac0dbba5', 'version': 1, 'outline': [[-112.0834868, 33.449568], [-112.0833977, 33.4495685], [-112.0833992, 33.449775], [-112.083489, 33.4497746], [-112.0834895, 33.4498448], [-112.0838903, 33.4498428], [-112.0838898, 33.4497745], [-112.083982, 33.449774], [-112.0839805, 33.4495661], [-112.0838897, 33.4495666], [-112.0838892, 33.4494963], [-112.0837642, 33.4494969], [-112.0837641, 33.449485], [-112.0836172, 33.4494858], [-112.0836173, 33.449498], [-112.0834863, 33.4494987], [-112.0834868, 33.449568]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("0103000000010000001100000074e904d957055cc000aab8718bb94040f2834e6356055cc0e867ea758bb94040ce20996956055cc07ac7293a92b94040d9243fe257055cc026c9ce3692b94040cd0358e457055cc04923b08394b94040e7bc6b755e055cc0a82be97294b94040f3dd52735e055cc09109f83592b94040f9dc09f65f055cc0a94bc63192b940401c40bfef5f055cc0f471c8618bb94040297ee7725e055cc0dc2ffa658bb94040359fce705e055cc02516421889b94040d7e484645c055cc0a2934a1d89b940400c8519645c055cc0738577b988b9404085d8f4fb59055cc019822dc088b940404f3860fc59055cc007cf842689b94040800aecd657055cc0190c642c89b9404074e904d957055cc000aab8718bb94040",-112.08368955,33.44962597)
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
    # Stage 5: portico opened as a 4-column colonnade (solid block removed;
    # deck, steps, architrave, entablature with blank name panel, dentils).
    flat(-26,26,-8,20,10,0.55)
    slab(-25.65,25.65,-7.65,19.65,9.88,10.02,'trim')
    for u in range(-23,25,5):
     if abs(u)>10: op('S',-8,u,3.0,1.2,4.4); op('S',-8,u,3.0,5.6,9.2)
     op('N',20,u,3.0,1.2,4.4); op('N',20,u,3.0,5.6,9.2)
    for v in (-4,2,8,14,18): op('E',26,v,2.8,1.2,4.4); op('E',26,v,2.8,5.6,9.2); op('W',-26,v,2.8,1.2,4.4); op('W',-26,v,2.8,5.6,9.2)
    op('S',-8,0,2.4,0.3,4.4,'arch')
    for u in (-5,5): op('S',-8,u,2.2,1.2,4.4); op('S',-8,u,2.2,5.6,9.2)
    slab(-9,9,-15.8,-8,0,1.1,'trim')
    slab(-4,4,-16.2,-15.8,0,0.75,'trim'); slab(-4,4,-16.5,-16.2,0,0.4,'trim')
    for u in (-7.5,-2.5,2.5,7.5): s.column(u,-14.4,1.1,8.9,0.45)
    slab(-9,9,-15.2,-13.7,8.9,9.6,'trim'); slab(-9,-8.2,-15.2,-8,8.9,9.6,'trim'); slab(8.2,9,-15.2,-8,8.9,9.6,'trim')
    slab(-9.6,9.6,-15.6,-7.8,9.6,10.3,'trim')
    slab(-7,7,-15.85,-15.6,9.65,10.25,'wall')
    for u in range(-25,26,2):
     slab(u,u+0.5,-8.25,-8.0,9.15,9.5,'trim')
    band(-26,26,-8,20,9.55,10,'trim'); chim(14,17,9.7,12,1.0)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10m/total 12m from nomination documented dimensions/storeys and photo proportion; chimney/feature tops checked <= total.",photo_credit="NRHP nomination Text/Photos PDF (cache-az8-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
