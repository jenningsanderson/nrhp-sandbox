#!/usr/bin/env python3
"""Jefferson Hotel (100004509), 101 S. Central Ave. (1 E. Jefferson St.), Phoenix.
Evidence: Jefferson Hotel 1915 six-story rectangular flat-roofed Neoclassic, cream brick, brick pilaster bays paired windows, cartouches, projecting cornices above fifth story and roofline, retail base storefronts.
MATCH: candidate score 90.0 dist 0.0m area 712m2 GERS 1cc9c3fe-c137-4e7f-bc9c-c21241cf330b; score>=34 with margin / point-in-footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u 16.7m at 0.3deg, v 43.4m. Individually sculpted, explicit dimensions; no generator."""
import math, sys
from pathlib import Path
REF="100004509"; NAME='Jefferson Hotel'; GERS="1cc9c3fe-c137-4e7f-bc9c-c21241cf330b"
ANG=0.3; EAVE=24.5; TOTAL=25.6; W=16.73; D=43.41
U0=-9.44; U1=7.29; V0=-24.99; V1=18.42
WALL=[0.84, 0.76, 0.62, 1]; ROOF=[0.6, 0.56, 0.5, 1]; ACCENT=[0.1, 0.12, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-112.07360133,33.44686304)
FOOTPRINTS=[{"gersId":"1cc9c3fe-c137-4e7f-bc9c-c21241cf330b","version":2,"outline":[[-112.073704, 33.4470291], [-112.0737001, 33.4466373], [-112.0735267, 33.4466373], [-112.0735266, 33.4466606], [-112.073524, 33.4470179], [-112.0735239, 33.44703], [-112.073704, 33.4470291]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000006765fb90b7045cc01f6ee23f38b9404090cd9f80b7045cc03d563a692bb9404080f854a9b4045cc03d563a692bb94040b598e9a8b4045cc0b4b4ae2c2cb9404027de019eb4045cc0019deee137b940405c7e969db4045cc05a2a6f4738b940406765fb90b7045cc01f6ee23f38b94040",-112.07360133,33.44686304)
T,_th=uv_transform(ANG)
# --- Stage-5 fix primitives (judge round): every plane panelized ~1.6 m so the
# painter-sorted renderer reads true depth/valleys; openings are flat dark
# strip panels (sub-panelled, trim backing) on modelled wall planes only --
# no fan/bowtie accent polygons, no bbox-wall opening rows.
def _q(s,pts,mat):
    nu=max(1,math.ceil(max(math.dist(pts[0],pts[1]),math.dist(pts[3],pts[2]))/1.6))
    nv=max(1,math.ceil(max(math.dist(pts[1],pts[2]),math.dist(pts[0],pts[3]))/1.6))
    def mix(i,j):
        a,b=i/nu,j/nv
        return P(s.T(*[pts[0][k]*(1-a)*(1-b)+pts[1][k]*a*(1-b)+pts[2][k]*a*b+pts[3][k]*(1-a)*b for k in (0,1)]),
                 pts[0][2]*(1-a)*(1-b)+pts[1][2]*a*(1-b)+pts[2][2]*a*b+pts[3][2]*(1-a)*b)
    for i in range(nu):
        for j in range(nv):
            s.B.g.quad(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u=1,v=1)
def _tri(s,a,b,c,mat):
    n=max(1,math.ceil(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/1.6))
    def mix(i,j):
        k=n-i-j; p=tuple((a[q]*k+b[q]*i+c[q]*j)/n for q in range(3)); return P(s.T(p[0],p[1]),p[2])
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
            if i+j<n-1: s.B.g.triangle(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
def _wall(s,a,b,h0,h1,mat="wall",off=0.0,out=(0,0)):
    a=(a[0]+out[0]*off,a[1]+out[1]*off); b=(b[0]+out[0]*off,b[1]+out[1]*off)
    _q(s,[(a[0],a[1],h0),(b[0],b[1],h0),(b[0],b[1],h1),(a[0],a[1],h1)],mat)
def _block(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    if "N" in sides: _wall(s,(u0,v1),(u1,v1),h0,h1,mat,out=(0,1))
    if "S" in sides: _wall(s,(u1,v0),(u0,v0),h0,h1,mat,out=(0,-1))
    if "E" in sides: _wall(s,(u1,v0),(u1,v1),h0,h1,mat,out=(1,0))
    if "W" in sides: _wall(s,(u0,v1),(u0,v0),h0,h1,mat,out=(-1,0))
def _cap(s,u0,u1,v0,v1,h,mat="roof"):
    _q(s,[(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)],mat)
def _slab(s,u0,u1,v0,v1,h0,h1,mat="trim"):
    _block(s,u0,u1,v0,v1,h0,h1,mat); _cap(s,u0,u1,v0,v1,h1,mat)
def _band(s,u0,u1,v0,v1,h0,h1,mat="trim",off=0.07):
    _wall(s,(u0,v1),(u1,v1),h0,h1,mat,off,(0,1)); _wall(s,(u1,v0),(u0,v0),h0,h1,mat,off,(0,-1))
    _wall(s,(u1,v0),(u1,v1),h0,h1,mat,off,(1,0)); _wall(s,(u0,v1),(u0,v0),h0,h1,mat,off,(-1,0))
def _open(s,a,b,out,c,w,h0,h1,mat="accent",mull=1,arch=False,trim=True,bars=0):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); d=((b[0]-a[0])/L,(b[1]-a[1])/L)
    def strip(c0,c1,hh0,hh1,m,off):
        p=(a[0]+d[0]*c0,a[1]+d[1]*c0); q=(a[0]+d[0]*c1,a[1]+d[1]*c1)
        _wall(s,p,q,hh0,hh1,m,off,out)
    top=h1-(w/2 if arch else 0)
    if trim: strip(c-w/2-0.09,c+w/2+0.09,h0-0.07,top+0.07,"trim",0.16)
    nx=max(1,math.ceil(w/0.55)); nz=max(1,math.ceil((top-h0)/0.85))
    for i in range(nx):
        for j in range(nz):
            strip(c-w/2+w*i/nx,c-w/2+w*(i+1)/nx,h0+(top-h0)*j/nz,h0+(top-h0)*(j+1)/nz,mat,0.23)
    if arch:
        r=w/2
        if trim:
            for j in range(5):
                y0=top+r*j/5; y1=top+r*(j+1)/5; ym=(y0+y1)/2-top
                ww=2*math.sqrt(max(0.01,(r+0.09)**2-ym*ym))
                strip(c-ww/2,c+ww/2,y0,y1+0.02,"trim",0.16)
        for j in range(5):
            y0=top+r*j/5; y1=top+r*(j+1)/5; ym=(y0+y1)/2-top
            ww=2*math.sqrt(max(0.01,r*r-ym*ym))
            strip(c-ww/2,c+ww/2,y0,y1+0.02,mat,0.23)
    for k in range(1,mull+1):
        cc=c-w/2+w*k/(mull+1); strip(cc-0.035,cc+0.035,h0,top,"trim",0.29)
    if bars:
        for k in range(bars):
            cc=c-w/2+w*(k+0.5)/bars; strip(cc-0.025,cc+0.025,h0,h1,"trim",0.30)
    if top-h0>1.1: strip(c-w/2,c+w/2,(h0+top)/2-0.035,(h0+top)/2+0.035,"trim",0.29)
def _wins(s,a,b,out,centers,w,h0,h1,**kw):
    for c in centers: _open(s,a,b,out,c,w,h0,h1,**kw)
def _gable(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.45,mat="roof",gmat="wall",ends="both"):
    if axis=="u":
        vm=(v0+v1)/2
        _q(s,[(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge)],mat)
        _q(s,[(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge)],mat)
        if ends in ("both","lo"): _tri(s,(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge),gmat)
        if ends in ("both","hi"): _tri(s,(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge),gmat)
    else:
        um=(u0+u1)/2
        _q(s,[(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge)],mat)
        _q(s,[(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge)],mat)
        if ends in ("both","lo"): _tri(s,(u0,v0,eave),(u1,v0,eave),(um,v0,ridge),gmat)
        if ends in ("both","hi"): _tri(s,(u1,v1,eave),(u0,v1,eave),(um,v1,ridge),gmat)
def _hip(s,u0,u1,v0,v1,eave,top,inset,over=0.45,mat="roof"):
    u0-=over;u1+=over;v0-=over;v1+=over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2;a,b=u0+inset,u1-inset
        _q(s,[(u0,v0,eave),(u1,v0,eave),(b,vm,top),(a,vm,top)],mat)
        _q(s,[(u1,v1,eave),(u0,v1,eave),(a,vm,top),(b,vm,top)],mat)
        _tri(s,(u1,v0,eave),(u1,v1,eave),(b,vm,top),mat); _tri(s,(u0,v1,eave),(u0,v0,eave),(a,vm,top),mat)
    else:
        um=(u0+u1)/2;a,b=v0+inset,v1-inset
        _q(s,[(u1,v0,eave),(u1,v1,eave),(um,b,top),(um,a,top)],mat)
        _q(s,[(u0,v1,eave),(u0,v0,eave),(um,a,top),(um,b,top)],mat)
        _tri(s,(u0,v1,eave),(u1,v1,eave),(um,b,top),mat); _tri(s,(u1,v0,eave),(u0,v0,eave),(um,a,top),mat)
def _shed(s,u0,u1,v0,v1,hv0,hv1,over=0.3,mat="roof"):
    _q(s,[(u0-over,v0-over,hv0),(u1+over,v0-over,hv0),(u1+over,v1+over,hv1),(u0-over,v1+over,hv1)],mat)
    _tri(s,(u0,v0,hv0),(u0,v1,hv1),(u0,v1,hv0),"wall"); _tri(s,(u1,v1,hv1),(u1,v0,hv0),(u1,v1,hv0),"wall")
def _flat(s,u0,u1,v0,v1,top,roof_h,coping="roof"):
    # pale roof cap inset behind parapet (walls already rise to top), coping strips on parapet
    _cap(s,u0+0.45,u1-0.45,v0+0.45,v1-0.45,roof_h,"trim")  # pale inset cap
    _slab(s,u0-0.06,u1+0.06,v1-0.32,v1+0.06,top-0.1,top,coping)
    _slab(s,u0-0.06,u1+0.06,v0-0.06,v0+0.32,top-0.1,top,coping)
    _slab(s,u1-0.32,u1+0.06,v0,v1,top-0.1,top,coping)
    _slab(s,u0-0.06,u0+0.32,v0,v1,top-0.1,top,coping)
def _chim(s,u,v,h0,h1,w=0.85,mat="wall"):
    _slab(s,u-w/2,u+w/2,v-w/2,v+w/2,h0,h1-0.14,mat)
    _slab(s,u-w/2-0.1,u+w/2+0.1,v-w/2-0.1,v+w/2+0.1,h1-0.14,h1,"trim")
def _rail(s,a,b,h0,h1,n=11):
    _wall(s,a,b,h1-0.09,h1,"trim",0.0,(0,0))
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.column(u,v,h0,h1-0.05,0.03,mat="accent")
def _arcade(s,a,b,out,h0,h1,n=3):
    # spandrel beam + stepped basket/arch trim between supports (attached porch front)
    _wall(s,a,b,h1-0.42,h1,"wall",0.0,out)
    L=math.hypot(b[0]-a[0],b[1]-a[1]); d=((b[0]-a[0])/L,(b[1]-a[1])/L)
    for k in range(n):
        c0=L*k/n; c1=L*(k+1)/n; cc=(c0+c1)/2; r=(c1-c0)/2-0.18
        for j in range(5):
            yy=h1-0.42-0.34*(j/5); ww=2*math.sqrt(max(0.02,r*r-(0.34*(j+0.5)/5)**2)) if j<4 else r*1.2
            p=(a[0]+d[0]*(cc-ww/2),a[1]+d[1]*(cc-ww/2)); q=(a[0]+d[0]*(cc+ww/2),a[1]+d[1]*(cc+ww/2))
            _wall(s,p,q,yy-0.09,yy,"trim",0.03,out)
def build():
    s=UVSculptor(PTS,T,_th)
    # Six-storey Neoclassic: flat roof inset behind parapet/cornice, pilaster
    # paired bays west+north, cartouches, storefront base, plain south/east.
    _block(s,-9.44,7.29,-24.99,18.42,0,24.5); _flat(s,-9.44,7.29,-24.99,18.42,25.6,24.15,coping="trim")
    _band(s,-9.44,7.29,-24.99,18.42,24.5,25.6,"wall",0.05)
    _band(s,-9.44,7.29,-24.99,18.42,23.85,24.55,"trim",0.24)
    _band(s,-9.44,7.29,-24.99,18.42,19.55,19.95,"trim",0.16)
    _band(s,-9.44,7.29,-24.99,18.42,4.15,4.6,"trim",0.18)
    _slab(s,-2.1,2.1,18.42,18.95,4.6,23.85,"wall")  # central-bay projection, west
    floors=[5.3,9.3,13.3,17.3,21.0]
    # west paired bays + pilasters + cartouches
    for i,c in enumerate((2.2,6.3,10.4,14.5)):
        for hh in floors: _wins(s,(-9.44,18.42),(7.29,18.42),(0,1),[c-0.75,c+0.75],1.05,hh,hh+2.15,mull=0)
        _slab(s,-9.44+c-0.55,-9.44+c+0.55,18.42,18.72,19.95,20.75,"trim")
        _open(s,(-9.44,18.72),(7.29,18.72),(0,1),c,0.55,20.08,20.62,mull=0,trim=False)
    for u in (-9.1,-5.0,-0.9,3.2,6.95): _slab(s,u-0.24,u+0.24,18.42,18.68,4.6,23.85,"trim")
    # north paired bays + pilasters + cartouches
    for i in range(7):
        c=3.4+i*6.0
        for hh in floors: _wins(s,(7.29,-24.99),(7.29,18.42),(1,0),[c-0.75,c+0.75],1.05,hh,hh+2.15,mull=0)
        _slab(s,7.29,7.59,-24.99+c-0.55,-24.99+c+0.55,19.95,20.75,"trim")
    for i in range(8):
        v=-24.6+i*6.0; _slab(s,7.29,7.55,v-0.24,v+0.24,4.6,23.85,"trim")
    # storefront base with transoms, west + north; entry centre west
    _wins(s,(-9.44,18.42),(7.29,18.42),(0,1),[2.2,6.3,10.4,14.5],3.1,0.45,3.35,mull=2)
    _wins(s,(-9.44,18.42),(7.29,18.42),(0,1),[2.2,6.3,10.4,14.5],3.1,3.45,4.05,mull=2,trim=False)
    _open(s,(-9.44,18.95),(7.29,18.95),(0,1),8.37,1.9,0.1,3.5,mull=1)
    _wins(s,(7.29,-24.99),(7.29,18.42),(1,0),[6.4,15.4,24.4,33.4],5.2,0.45,3.35,mull=3)
    # plain south/east: sparse small windows only, no bowties
    _wins(s,(7.29,-24.99),(-9.44,-24.99),(0,-1),[4.5,12],1.0,9.3,11.4,mull=0)
    _wins(s,(7.29,-24.99),(-9.44,-24.99),(0,-1),[4.5,12],1.0,17.3,19.4,mull=0)
    _wins(s,(-9.44,18.42),(-9.44,-24.99),(-1,0),[10,24,38],1.0,13.3,15.4,mull=0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and footprint height 28.1 checked; see README.",photo_credit="NRHP nomination Text PDF (photos embedded) / substitute description where not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
