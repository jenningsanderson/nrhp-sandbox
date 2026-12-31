#!/usr/bin/env python3
"""Vienna Bakery (80000764), 415 S. Mill Ave., Tempe.
Evidence: Section 7: one-story brick commercial 26x70ft, faces west, 1928 Mission Revival stucco facade, 3 round arches (centre double door, flanking windows), tile cap, ceramic tile to sill. City of Tempe survey: extant, restored 1980. Photos viewed.
MATCH: score90 point-in Tempe Mission Palms 8138m2 merged hotel polygon - wrong as whole; merged-shrink documented 7.9x21.3m at NRHP point, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north (0deg). Individual sculpt, no generator; panelized flat
strip-panel openings on modelled walls only, dense regular rhythm incl.
secondary elevations, roofs cover every range, attached porches/dormers,
pale inset flat roofs behind parapets, accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="80000764"; NAME='Vienna Bakery'; GERS="8a45e318-0e01-45e1-b8ce-d89b7a60f7d1"
ANG=0; EAVE=4.6; TOTAL=5.4
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.62, 0.36, 0.26, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.93902720,33.42679439)
FOOTPRINTS=[{'gersId': '8a45e318-0e01-45e1-b8ce-d89b7a60f7d1', 'version': 2, 'outline': [[-111.9392646, 33.4269812], [-111.9392663, 33.4269604], [-111.9393055, 33.4269604], [-111.9393055, 33.4269263], [-111.9393464, 33.4269248], [-111.9393446, 33.4266206], [-111.9393695, 33.4266191], [-111.9393703, 33.4259684], [-111.9383194, 33.4259632], [-111.9383412, 33.4268454], [-111.9386055, 33.426848], [-111.9386055, 33.4269025], [-111.9389412, 33.4269025], [-111.9389801, 33.4269011], [-111.9389801, 33.4269293], [-111.9390174, 33.4269322], [-111.9390192, 33.4269634], [-111.9390637, 33.4269634], [-111.9390708, 33.4269812], [-111.9392646, 33.4269812]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("0103000000030000001400000098d244e91cfc5bc0e000e951a7b64040092f66f01cfc5bc0f2576da3a6b64040fddcd0941dfc5bc0f2576da3a6b64040fddcd0941dfc5bc0b1266085a5b6404062e75c401efc5bc0f9ecca78a5b64040262bd0381efc5bc06366fa809bb64040085740a11efc5bc0ab2c65749bb640405b559ba41efc5bc09290ed2186b64040f30cd06c0dfc5bc056a64ef685b64040529f3fc80dfc5bc059b9bcdea2b640402096cd1c12fc5bc0772e8cf4a2b640402096cd1c12fc5bc0520ababda4b640407db7d49c17fc5bc0520ababda4b640401146fd3f18fc5bc02f90fbb1a4b640401146fd3f18fc5bc0229a8a9ea5b64040ffd76fdc18fc5bc0ff4ddeb6a5b640403b94fce318fc5bc063cb97bca6b640401717a29e19fc5bc063cb97bca6b640403aa869bc19fc5bc0e000e951a7b6404098d244e91cfc5bc0e000e951a7b64040090000009f6a3ef81afc5bc0e9d2bf2495b640401294ec2216fc5bc04e0efa2d95b64040df7bc91011fc5bc0b449343795b640404bbcf20f11fc5bc073ea14f593b6404003df7e0a11fc5bc0bece97288cb640400140040b16fc5bc059935d1f8cb64040c3cdf3f11afc5bc0f45723168cb64040e02bbaf51afc5bc080b8ab5791b640409f6a3ef81afc5bc0e9d2bf2495b640400e000000453646a11bfc5bc0fac4f0c7a3b64040399cf9d51cfc5bc0accb84baa3b64040d377c8de1cfc5bc00481dfd0a5b6404039fbb9571cfc5bc016bebed6a5b64040f7393e5a1cfc5bc05d6a847ea6b6404058d581621afc5bc0109f2a95a6b6404064f668601afc5bc0875ffb13a6b64040a0cc9ab319fc5bc0c31b881ba6b6404005f1cbaa19fc5bc053245f09a4b6404087fa5dd81afc5bc0052bf3fba3b640408d2d5ff21afc5bc08951c6aea3b64040875682201bfc5bc0ac6f6072a3b640400430af6d1bfc5bc0b2a2618ca3b64040453646a11bfc5bc0fac4f0c7a3b64040",-111.93902720,33.42679439)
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
    # Stage 5: blank signage panel + awnings over the 3 facade arches,
    # stepped curvilinear Mission parapet, tile to sill, pale flat roof
    # (trim cover; terracotta only cap/awnings/sill), invented side
    # windows removed. Footprint/identity cap unfixable here.
    flat(3.8,25.1,-82.5,-74.6,4.6,0.55); slab(4.15,24.75,-82.15,-74.95,4.48,4.62,'trim')
    op('W',3.8,-78.55,1.9,0.2,3.8,'arch'); op('W',3.8,-81.2,1.8,0.7,3.8,'arch'); op('W',3.8,-75.9,1.8,0.7,3.8,'arch')
    for v in (-81.2,-78.55,-75.9): slab(2.85,3.85,v-1.25,v+1.25,3.9,4.08,'roof')
    slab(3.4,3.82,-81.6,-75.5,4.18,4.95,'trim')
    slab(3.35,3.42,-81.6,-75.5,4.9,5.0,'accent'); slab(3.35,3.42,-81.6,-75.5,4.13,4.23,'accent')
    slab(3.5,4.05,-82.8,-80.5,5.15,5.32,'wall'); slab(3.5,4.05,-80.5,-76.6,5.15,5.4,'wall'); slab(3.5,4.05,-76.6,-74.3,5.15,5.32,'wall')
    slab(3.45,3.85,-82.8,-74.3,5.02,5.18,'roof')
    op('E',25.1,-78.55,1.6,0.2,3.4); op('E',25.1,-80.8,1.3,1.4,3.4); op('E',25.1,-76.3,1.3,1.4,3.4)
    band(3.8,25.1,-82.5,-74.6,4.25,4.6,'trim'); slab(3.5,3.85,-82.5,-74.6,0,0.9,'roof')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination documented dimensions/storeys and photo proportion; chimney/feature tops checked <= total.",photo_credit="NRHP nomination Text/Photos PDF (cache-az8-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
