#!/usr/bin/env python3
"""Farmer-Goodwin House (72000197), 820 Farmer Ave., Tempe.
Evidence: Two-story unfired adobe lime plaster, simulated plaster quoins, low hipped corrugated-iron roof, low gable dormers 3 front/back 2 sides, blue eave/window/door trim, front/rear porches missing (Section 7). Front east to Farmer Ave inferred.
MATCH: score35.5 dist4.5 margin6.8 over neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at 0deg from east. Individual sculpt, no generator; panelized flat
strip-panel openings on modelled walls only, true intersecting roofs, attached
porches/dormers, flat roofs pale inset behind parapets, accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="72000197"; NAME='Farmer-Goodwin House'; GERS="68917eef-defa-4328-aa08-e03156eb2c70"
ANG=0; EAVE=6.4; TOTAL=8.6
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.58, 0.6, 0.62, 1]; ACCENT=[0.16, 0.20, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-111.95289950,33.42132650)
FOOTPRINTS=[{'gersId': '68917eef-defa-4328-aa08-e03156eb2c70', 'version': 1, 'outline': [[-111.952988, 33.42139], [-111.952988, 33.421263], [-111.952811, 33.421263], [-111.952811, 33.42139], [-111.952988, 33.42139]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("01030000000100000005000000c05e61c1fdfc5bc0446e861bf0b54040c05e61c1fdfc5bc0e7012cf2ebb540403811fddafafc5bc0e7012cf2ebb540403811fddafafc5bc0446e861bf0b54040c05e61c1fdfc5bc0446e861bf0b54040",-111.95289950,33.42132650)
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
    # Stage-5 fix: dormers 3 front (E) + 3 back (W) + 2 per side (S/N), all
    # seated breaking the eave; blue trim carried by trim material recoloured
    # blue in main() (accent is dark glass only, was blue glass panels).
    rect(-8.0,8.0,-6.8,6.8,0,6.4)
    hip(-8.0,8.0,-6.8,6.8,6.4,8.6,4.6)
    op('E',8.0,0,1.4,0.2,2.9)
    ops('E',8.0,[-4.2,4.2],1.2,1.1,3.0)
    ops('E',8.0,[-4.2,0,4.2],1.2,4.0,5.9)
    ops('W',-8.0,[-4.2,0,4.2],1.2,1.1,3.0)
    ops('W',-8.0,[-4.2,0,4.2],1.2,4.0,5.9)
    ops('S',-6.8,[-5,0,5],1.2,1.1,3.0)
    ops('S',-6.8,[-5,0,5],1.2,4.0,5.9)
    ops('N',6.8,[-5,0,5],1.2,1.1,3.0)
    ops('N',6.8,[-5,0,5],1.2,4.0,5.9)
    for c in (-4.2,0,4.2):
        dormer('E',8.0,c,6.5,1.1,1.3,1.7)
        dormer('W',-8.0,c,6.5,1.1,1.3,1.7)
    for c in (-4,4):
        dormer('S',-6.8,c,6.5,1.1,1.3,1.7)
        dormer('N',6.8,c,6.5,1.1,1.3,1.7)
    for (uu,vv) in ((-8,-6.8),(8,-6.8),(-8,6.8),(8,6.8)):  # simulated quoins
        for k in range(8):
            w=0.55 if k%2 else 0.4
            slab(uu-w/2,uu+w/2,vv-w/2,vv+w/2,k*0.8,k*0.8+0.72,'wall')
    band(-8.0,8.0,-6.8,6.8,6.1,6.4)  # blue eave trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination form, documented dimensions and photo proportion; chimney/feature tops checked <= total.",photo_credit="NRHP nomination Text/Photos PDF (cache-az8-4)")
def main():
    r=write_model(SPEC,build().B.g,HERE,"candidate")
    # trim material carries the documented colour below (writer fixes trim pale)
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=[0.20,0.32,0.55,1]
    p.write_text(json.dumps(d,separators=(",",":"))); print(REF,r)
if __name__=="__main__":
    main()
