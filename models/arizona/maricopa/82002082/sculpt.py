#!/usr/bin/env python3
"""Hotel Westward Ho (82002082), 618 N. Central Ave., Phoenix.
Evidence: Section 7: 16-story Spanish Colonial Revival reinforced concrete, base 183x139ft 2 stories, cruciform 50ft bays to 10th floor, centre 5 more + mechanical, truncated red-tile hip, 217ft original height, recessed Churrigueresque entries, tile parapet caps, band courses 10/14/15. 1949 transmission tower shown as slender mast only (full 460ft not modelled, flagged). Photos viewed.
MATCH: score109.6 point-in name Westward Ho; footprint 5516m2 merged annex vs documented base 2320m2 - merged-shrink documented base/tower, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north (0deg). Individual sculpt, no generator; panelized flat
strip-panel openings on modelled walls only, dense regular rhythm incl.
secondary elevations, roofs cover every range, attached porches/dormers,
pale inset flat roofs behind parapets, accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="82002082"; NAME='Hotel Westward Ho'; GERS="5b4d9509-2957-428a-b177-b55e6d6a2acb"
ANG=0; EAVE=8; TOTAL=78
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.07452383,33.45529043)
FOOTPRINTS=[{'gersId': '5b4d9509-2957-428a-b177-b55e6d6a2acb', 'version': 3, 'outline': [[-112.0745351, 33.4556286], [-112.0745346, 33.4557119], [-112.0749872, 33.4557106], [-112.0749926, 33.4554772], [-112.0749926, 33.4550617], [-112.0749945, 33.4548077], [-112.074472, 33.454807], [-112.074472, 33.4548336], [-112.0743282, 33.4548334], [-112.0741584, 33.4548321], [-112.0740108, 33.4548323], [-112.0740094, 33.4553389], [-112.0740253, 33.4553389], [-112.0741127, 33.4553385], [-112.0741129, 33.4553644], [-112.0741259, 33.4553641], [-112.074126, 33.4553787], [-112.0741482, 33.4553784], [-112.0741483, 33.4553861], [-112.0741707, 33.4553858], [-112.0741708, 33.4553924], [-112.0742044, 33.4553915], [-112.0742038, 33.4553858], [-112.074288, 33.4553853], [-112.0743803, 33.4553848], [-112.0743806, 33.4554059], [-112.0744429, 33.455406], [-112.0744429, 33.4553845], [-112.0744887, 33.4553842], [-112.0744892, 33.4553481], [-112.0745086, 33.4553476], [-112.0745246, 33.4553189], [-112.074533, 33.455292], [-112.0745384, 33.4552674], [-112.07454, 33.4552427], [-112.0745364, 33.455207], [-112.0745271, 33.4551746], [-112.0745079, 33.4551442], [-112.0744757, 33.4551438], [-112.0744756, 33.4551078], [-112.0744982, 33.4551075], [-112.0745202, 33.4550759], [-112.0745461, 33.4550759], [-112.0745763, 33.4550758], [-112.0748491, 33.4550755], [-112.0748487, 33.4551267], [-112.0748569, 33.4551414], [-112.0748567, 33.4551931], [-112.0748565, 33.4552523], [-112.0748696, 33.4552526], [-112.0748693, 33.4552829], [-112.0748587, 33.4552831], [-112.0748581, 33.4553154], [-112.0748575, 33.4553491], [-112.0748759, 33.4553492], [-112.0748764, 33.455612], [-112.0746874, 33.4556109], [-112.0746876, 33.4555847], [-112.0746552, 33.4555847], [-112.0746549, 33.4555239], [-112.0746546, 33.455456], [-112.0745361, 33.4554553], [-112.0745353, 33.4555889], [-112.0745351, 33.4556286]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("01030000000100000040000000dd39de2ec5045cc0a60fb80952ba4040e95ac52cc5045cc0f2727dc454ba404097e71c97cc045cc064b895b954ba40404a1cc3adcc045cc06d09af134dba40404a1cc3adcc045cc0c29437763fba40405038bbb5cc045cc008bc822337ba4040ef1d3526c4045cc0f67ea31d37ba4040ef1d3526c4045cc09c8fc6fc37ba4040ea0a11cbc1045cc0721019fb37ba404051aedf02bf045cc0e35531f037ba40404063cb97bc045cc00dd5def137ba40402e26ec91bc045cc05e0c8a8b48ba4040e7a49cd4bc045cc05e0c8a8b48ba4040f8ad3143be045cc00b0e2f8848ba40408d6d0844be045cc09fe1726149ba404057128f7abe045cc0e0a2ee5e49ba40402272fa7abe045cc0c2e567d949ba4040aa8317d8be045cc004a7e3d649ba404075e382d8be045cc0c8467b174aba404092b47636bf045cc00a08f7144aba40405d14e236bf045cc0696c544c4aba404009cecfc3bf045cc02db0c7444aba40404b8f4bc1bf045cc00a08f7144aba40400e9f7422c1045cc0224ac5104aba4040defd96a5c2045cc0398c930c4aba40403d1dd9a6c2045cc0e67393bd4aba4040d73a27acc3045cc07b336abe4aba4040d73a27acc3045cc07b4d0f0a4aba4040fb9a406cc4045cc0bc0e8b074aba4040ef79596ec4045cc0dbe5b6d848ba40405411b8bfc4045cc0f32785d448ba4040d7efd302c5045cc01760c4e347ba4040425e0f26c5045cc0b2101d0247ba4040f492b53cc5045cc0acf7c03346ba40409b8f6b43c5045cc0121f8e6445ba404024175234c5045cc084f4143944ba40409b4a500dc5045cc0257c4a2943ba4040cb72c8bcc4045cc067fb462a42ba404030f6b935c4045cc014fdeb2642ba404066964e35c4045cc0c793eef840ba404018271994c4045cc008556af640ba40400c795ff0c4045cc050d955ed3fba4040d762015dc5045cc050d955ed3fba4040a163acdbc5045cc0bc197fec3fba4040a428e153ca045cc0fddafae93fba40407ba93352ca045cc0a9047a9741ba404051589874ca045cc02007ca1242ba4040bc98c173ca045cc0b4ee7ac443ba404027d9ea72ca045cc0e2f615b545ba4040bcdddca9ca045cc0a1359ab745ba40405dbe9aa8ca045cc0caf6c6b546ba40408c14257cca045cc0f47574b746ba4040ced5a079ca045cc0be2e68c647ba40400f971c77ca045cc0ab611ae148ba40408c7049c4ca045cc04021f1e148ba4040804f62c6ca045cc024d5777e51ba4040171ba9adc7045cc0bf993d7551ba4040acda7faec7045cc06c87759950ba40407c9e9a26c7045cc06c87759950ba40401d7f5825c7045cc0f0856e9b4eba4040be5f1624c7045cc02c62d8614cba4040c5f70f33c5045cc01a25f95b4cba404071f9b42fc5045cc0d7f5b0bc50ba4040dd39de2ec5045cc0a60fb80952ba4040",-112.07452383,33.45529043)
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
    # Stage 5: cruciform tower plan articulated (NS+EW arms, windows on
    # every arm face), recessed entries with blank sign panel, lattice
    # transmission mast, pale setback roofs (trim covers; terracotta only
    # hip + parapet caps).
    flat(-21,21,-52,4,8,0.5); slab(-20.65,20.65,-51.65,3.65,7.88,8.02,'trim')
    rect(-7.5,7.5,-40,-8,8,38); rect(-15,15,-31.5,-16.5,8,38)
    slab(-7.15,7.15,-39.65,-8.35,37.85,38.02,'trim'); slab(-14.65,14.65,-31.15,-16.85,37.85,38.02,'trim')
    band(-7.5,7.5,-40,-8,37.35,37.85,'roof'); band(-15,15,-31.5,-16.5,37.35,37.85,'roof')
    rect(-6,6,-32,-16,38,58); rect(-12,12,-28,-20,38,58)
    band(-6,6,-32,-16,57.4,57.9,'roof'); band(-12,12,-28,-20,57.4,57.9,'roof')
    rect(-8,8,-32,-16,58,63); hip(-8,8,-32,-16,63,66.1,6)
    for u in range(-18,20,6): op('S',-52,u,2.6,0.4,6.8,'arch'); op('N',4,u,2.6,0.4,6.8,'arch')
    for v in range(-46,2,8): op('E',21,v,2.6,0.4,6.8,'arch'); op('W',-21,v,2.6,0.4,6.8,'arch')
    slab(-6,6,-52.55,-52.05,6.9,7.85,'trim'); slab(-6,6,-52.62,-52.55,7.8,7.9,'accent')
    for u in (-3.2,3.2): slab(u-0.5,u+0.5,-52.35,-52,0,6.9,'trim')
    for f in range(8):
     h=10.5+f*3.4
     for u in (-5,0,5): op('S',-40,u,1.7,h,h+2.1); op('N',-8,u,1.7,h,h+2.1)
     for u in (-11.5,11.5): op('S',-31.5,u,1.7,h,h+2.1); op('N',-16.5,u,1.7,h,h+2.1)
     for v in (-28,-24,-20): op('E',15,v,1.7,h,h+2.1); op('W',-15,v,1.7,h,h+2.1)
     for v in (-36.5,-11.5): op('E',7.5,v,1.7,h,h+2.1); op('W',-7.5,v,1.7,h,h+2.1)
    for f in range(6):
     h=40+f*3.4
     for u in (-3.5,0,3.5): op('S',-32,u,1.6,h,h+2); op('N',-16,u,1.6,h,h+2)
     for u in (-9.5,9.5): op('S',-28,u,1.6,h,h+2); op('N',-20,u,1.6,h,h+2)
     for v in (-26,-24,-22): op('E',12,v,1.6,h,h+2); op('W',-12,v,1.6,h,h+2)
     for v in (-30,-18): op('E',6,v,1.6,h,h+2); op('W',-6,v,1.6,h,h+2)
    band(-21,21,-52,4,7.4,8,'trim')
    for du in (-0.8,0.8):
     for dv in (-0.8,0.8): s.column(du,-24+dv,66.0,78,0.09)
    for h in range(67,79,3):
     slab(-0.9,0.9,-24.9,-24.72,h,h+0.14,'trim'); slab(-0.9,0.9,-23.28,-23.1,h,h+0.14,'trim')
     slab(-0.9,-0.72,-24.9,-23.1,h,h+0.14,'trim'); slab(0.72,0.9,-24.9,-23.1,h,h+0.14,'trim')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8m/total 78m from nomination documented dimensions/storeys and photo proportion; chimney/feature tops checked <= total.",photo_credit="NRHP nomination Text/Photos PDF (cache-az8-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
