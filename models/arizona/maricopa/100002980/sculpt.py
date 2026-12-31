#!/usr/bin/env python3
"""Stout's Hotel (100002980), 133 E Pima St., Gila Bend.
Evidence: Stout's Hotel two-story flat-roofed stucco/adobe, 74x77 ft body, one-story open concrete porch/veranda street sides, second-floor balcony porch, French doors to balcony, mission tile parapet top, dark golden buff walls.
MATCH: candidate score 36.5 dist 3.5m area 1425m2 GERS d5b5b7c9-8977-4408-9486-124b90a4b8a5; identity_held merged half-block footprint 1425m2; block shrunk to documented 74x77ft hotel body offset within footprint, ruin/mercantile site not modelled. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u 22.6m at 11.4deg, v 23.5m. Individually sculpted, explicit dimensions; no generator."""
import math, sys
from pathlib import Path
REF="100002980"; NAME="Stout's Hotel"; GERS="d5b5b7c9-8977-4408-9486-124b90a4b8a5"
ANG=11.4; EAVE=7.0; TOTAL=7.6; W=22.60; D=23.50
U0=-6.21; U1=16.39; V0=-16.86; V1=6.64
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.1, 0.12, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-112.71606717,32.94722530)
FOOTPRINTS=[{"gersId":"d5b5b7c9-8977-4408-9486-124b90a4b8a5","version":4,"outline":[[-112.7162924, 32.9473371], [-112.7161899, 32.9469091], [-112.7160013, 32.9469409], [-112.7160438, 32.9471181], [-112.7158961, 32.9471429], [-112.7158801, 32.9471817], [-112.7158222, 32.9471916], [-112.7158731, 32.9474027], [-112.7161201, 32.9473607], [-112.7161128, 32.9473302], [-112.7161702, 32.9473205], [-112.7161788, 32.9473563], [-112.7162924, 32.9473371]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000e51714bcd72d5cc0cc649357427940406f8e290ed62d5cc074644051347940402fd91df7d22d5cc0565f025c357940403ae05fa9d32d5cc08e79782a3b7940405f35e03dd12d5cc0be1182fa3b794040dd56c4fad02d5cc0526ffc3f3d7940400db0ea07d02d5cc0e08508933d794040832568ddd02d5cc03052de7d44794040876066e9d42d5cc001028c1d43794040cf0fc8cad42d5cc0afc1b11d42794040aad788bbd52d5cc0492a53cc41794040aa059bdfd52d5cc06d14a3f842794040e51714bcd72d5cc0cc64935742794040",-112.71606717,32.94722530)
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
    # Documented 74x77 ft hotel body; flat roof inset behind mission-tile parapet.
    _block(s,-6.21,16.39,-16.86,6.64,0,7.0); _flat(s,-6.21,16.39,-16.86,6.64,7.5,6.72,coping="roof")
    _band(s,-6.21,16.39,-16.86,6.64,7.0,7.5,"wall",0.04)
    _band(s,-6.21,16.39,-16.86,6.64,3.28,3.5,"trim",0.08)
    # veranda + balcony attached on two street faces (v=6.64 and u=16.39)
    _slab(s,-6.21,16.39,6.64,9.25,0,0.32,"trim"); _slab(s,-6.21,18.95,6.64,9.25,3.32,3.58,"trim")
    _slab(s,16.39,18.95,-16.86,6.64,0,0.32,"trim"); _slab(s,16.39,18.95,-16.86,6.64,3.32,3.58,"trim")
    for i in range(8): s.column(-5.2+i*3.0,8.95,0.32,3.32,0.17,mat="wall")
    for i in range(8): s.column(18.65,-15.8+i*3.1,0.32,3.32,0.17,mat="wall")
    _rail(s,(-6.1,9.15),(18.85,9.15),3.58,4.5,31); _rail(s,(18.85,9.15),(18.85,-16.7),3.58,4.5,31)
    # paired French doors to balcony + ground doors/windows behind veranda
    _wins(s,(-6.21,6.64),(16.39,6.64),(0,1),[3.2,7.2,11.3,15.3,19.3],1.55,3.68,6.35,mull=1)
    _wins(s,(16.39,6.64),(16.39,-16.86),(1,0),[3.4,7.8,12.2,16.6,21.0],1.55,3.68,6.35,mull=1)
    _wins(s,(-6.21,6.64),(16.39,6.64),(0,1),[3.2,11.3,19.3],1.5,0.4,2.9,mull=1)
    _open(s,(-6.21,6.64),(16.39,6.64),(0,1),11.3,1.8,0.32,3.0,mull=1)
    _wins(s,(16.39,6.64),(16.39,-16.86),(1,0),[7.8,16.6],1.5,0.4,2.9,mull=1)
    # small bathroom windows on plain faces; light-court parapet inset on roof
    _wins(s,(16.39,-16.86),(-6.21,-16.86),(0,-1),[5,11,17],0.75,4.6,5.7,mull=0)
    _wins(s,(-6.21,-16.86),(-6.21,6.64),(-1,0),[6,12,18],0.75,4.6,5.7,mull=0)
    _block(s,1.5,8.5,-9,-2.5,6.72,7.35,sides="NESW"); _cap(s,1.9,8.1,-8.6,-2.9,6.45,"accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and footprint height 4.985935688018799 checked; see README.",photo_credit="NRHP nomination Text PDF (photos embedded) / substitute description where not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
