#!/usr/bin/env python3
"""Gilbert Elementary School (80000762), Elliot and Gilbert Rds., Gilbert.
Evidence: Section 7: Mission Revival school, central block 121x61ft stuccoed ceramic block, wings via covered arcades (north 83x36ft, south 121x61ft), buttressed portico 5 arches + curvilinear parapet pierced by 3 arched openings with bell, sandy beige stucco, grouped windows with tile hoods, flat roof, viga ends at parapet. Photos viewed.
MATCH: score90 point-in name Gilbert Historical Society Museum; MultiPolygon main ring used for anchor/outline, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north (0deg). Individual sculpt, no generator; panelized flat
strip-panel openings on modelled walls only, dense regular rhythm incl.
secondary elevations, roofs cover every range, attached porches/dormers,
pale inset flat roofs behind parapets, accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="80000762"; NAME='Gilbert Elementary School'; GERS="2739186a-dde2-4568-9561-69b29c02c0e5"
ANG=0; EAVE=5.5; TOTAL=7.2
WALL=[0.85, 0.76, 0.6, 1]; ROOF=[0.62, 0.42, 0.3, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.79021096,33.34939670)
FOOTPRINTS=[{'gersId': '2739186a-dde2-4568-9561-69b29c02c0e5', 'version': 2, 'outline': [[-111.7900688, 33.3495607], [-111.7901518, 33.3495624], [-111.7901508, 33.3495966], [-111.7901944, 33.3495975], [-111.7901923, 33.3496647], [-111.7905158, 33.3496715], [-111.7905192, 33.3495607], [-111.7902718, 33.3495555], [-111.7902816, 33.3492312], [-111.7904552, 33.3492348], [-111.7904578, 33.3491494], [-111.7902054, 33.3491441], [-111.7902039, 33.3491921], [-111.7901456, 33.3491909], [-111.7901447, 33.3492222], [-111.7900735, 33.3492207], [-111.7900702, 33.3493274], [-111.7900244, 33.3493265], [-111.7900203, 33.349462], [-111.7900717, 33.3494631], [-111.7900688, 33.3495607]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("010600000002000000010300000001000000050000000ff2d5e99bf25bc0e04be141b3ac4040f8af07ee9bf25bc04074f7efb0ac4040d01154e897f25bc04c7ed5dbb0ac4040e85322e497f25bc05796e82cb3ac40400ff2d5e99bf25bc0e04be141b3ac404001030000000100000015000000c265ba7c90f25bc0c23baf67beac404009f8dad891f25bc0a5f4f175beac4040213aa9d491f25bc07ae5d594bfac4040df5e888b92f25bc0b6a1629cbfac40404483b98292f25bc0678819d0c1ac404029fe94cf97f25bc0f06b2409c2ac40400cb7d7dd97f25bc0c23baf67beac4040defc2bd093f25bc08751103cbeac40405ba846f993f25bc0155fa39bb3ac4040003d68d196f25bc00350d6b9b3ac40408ff74fdc96f25bc0823573edb0ac4040d987abb992f25bc0b18bfdc0b0ac4040fcea60b392f25bc0c3c2a453b2ac404003c5d9be91f25bc0c9c79349b2ac4040e56613bb91f25bc0c2042450b3ac4040ecfb709090f25bc009cb8e43b3ac4040d4a2998290f25bc0614c9fc2b6ac4040b04280c28ff25bc0259012bbb6ac404045eb4db18ff25bc0ee98ba2bbbac4040b03fe48890f25bc053d4f434bbac4040c265ba7c90f25bc0c23baf67beac4040",-111.79021096,33.34939670)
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
    # Stage 5: wings enlarged toward documented size within the footprint
    # (north 83x36ft, south larger; length capped by footprint), open
    # covered arcades, open buttressed 5-arch portico (3 front + 1 each
    # end), pierced curvilinear parapet with bell, pale flat roofs (trim
    # covers over terracotta inset; tile only as window hoods), invented
    # chimneys removed.
    flat(-6,12,-18,18,5.5,0.5); slab(-5.65,11.65,-17.65,17.65,5.38,5.52,'trim')
    flat(-28.5,-10,14,25,5,0.45); slab(-28.15,-10.35,14.35,24.65,4.88,5.02,'trim')
    flat(-28.5,-10,-27,-9,5,0.45); slab(-28.15,-10.35,-26.65,-9.35,4.88,5.02,'trim')
    for v0,v1 in ((16,23),(-23,-12)):
     slab(-10,-6,v0,v1,4.3,4.55,'trim')
     for u in (-9.5,-8,-6.5):
      s.column(u,v0+0.3,0,4.3,0.18); s.column(u,v1-0.3,0,4.3,0.18)
     slab(-10,-6,v0,v0+0.35,3.9,4.3,'wall'); slab(-10,-6,v1-0.35,v1,3.9,4.3,'wall')
    for v in (-15,-11,11,15):
     op('E',12,v,2.6,1.6,4.6); slab(12,12.55,v-1.5,v+1.5,4.65,4.85,'roof')
    for v in (-14,-7,7,14): op('W',-6,v,2.4,1.6,4.6)
    for u in (-25,-20,-15):
     op('N',25,u,2.4,1.6,4.4); op('S',14,u,2.4,1.6,4.4); op('S',-27,u,2.4,1.6,4.4); op('N',-9,u,2.4,1.6,4.4)
    for v in (17,22): op('W',-28.5,v,2.2,1.6,4.4)
    for v in (-23,-18,-13): op('W',-28.5,v,2.2,1.6,4.4)
    for v in range(-16,18,4):
     if abs(v)>8: slab(11.8,12.7,v-0.18,v+0.18,4.95,5.3,'trim')
    # open portico
    slab(12,17.6,-7.6,7.6,0,0.5,'trim')
    for v in (-4.5,0,4.5): op('E',12,v,2.0,0.5,4.2,'arch')
    for v0,v1 in ((-7,-5.7),(-3.3,-1.2),(1.2,3.3),(5.7,7)): slab(16.6,17.1,v0,v1,0.5,4.6,'wall')
    for v in (-4.5,0,4.5):
     slab(16.6,17.1,v-1.2,v+1.2,4.35,4.65,'wall'); slab(16.6,17.1,v-0.8,v+0.8,4.65,4.95,'wall')
    for sgn in (-1,1):
     vv0,vv1=(6.8,7.1) if sgn>0 else (-7.1,-6.8)
     slab(12,13.2,vv0,vv1,0.5,4.6,'wall'); slab(15.6,17.1,vv0,vv1,0.5,4.6,'wall')
     slab(13.2,15.6,vv0,vv1,4.35,4.95,'wall')
    slab(12,17.1,-7,7,4.95,5.25,'trim')
    for v in (-6.6,6.6):
     slab(17.1,17.65,v-0.45,v+0.45,0.5,2.6,'wall'); slab(17.1,17.4,v-0.4,v+0.4,2.6,4.6,'wall')
    # pierced curvilinear parapet + bell
    for v0,v1 in ((-7,-4.9),(-3.5,-0.9),(0.9,3.5),(4.9,7)): slab(16.6,17.1,v0,v1,5.25,6.5,'wall')
    slab(16.6,17.1,-4.9,-3.5,6.1,6.6,'wall'); slab(16.6,17.1,3.5,4.9,6.1,6.6,'wall')
    slab(16.6,17.1,-0.9,0.9,6.3,6.95,'wall'); slab(16.6,17.1,-7,-4.9,6.5,6.75,'wall'); slab(16.6,17.1,4.9,7,6.5,6.75,'wall')
    s.cyl(16.85,0,0.3,5.6,6.1,mat='trim',seg=10); s.cone(16.85,0,0.45,5.3,5.65,mat='trim',seg=10)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 7.2m from nomination documented dimensions/storeys and photo proportion; chimney/feature tops checked <= total.",photo_credit="NRHP nomination Text/Photos PDF (cache-az8-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
