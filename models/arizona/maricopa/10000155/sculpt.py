#!/usr/bin/env python3
"""Olney, George A/Everett E. Ellinwood House (10000155), 6810 N. Central Ave, Phoenix.
Evidence: Two-story 1935 Mission Revival, irregular plan, low cross-hipped roof wide eaves, stucco-covered brick, rounded glazed ceramic tile roof, 4,800 sq ft main house.
MATCH: candidate score 21.4 dist 18.6m area 468m2 GERS 7dcdf904-e29c-4b42-90a6-797887e53f64; identity_held assumptive nearest <=25m matching Central Ave; guesthouse/garage contributors not modelled. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u 27.6m at 89.8deg, v 22.3m. Individually sculpted, explicit dimensions; no generator."""
import math, sys
from pathlib import Path
REF="10000155"; NAME='Olney, George A/Everett E. Ellinwood House'; GERS="7dcdf904-e29c-4b42-90a6-797887e53f64"
ANG=89.8; EAVE=6.0; TOTAL=8.0; W=27.56; D=22.33
U0=-14.98; U1=12.58; V0=-9.02; V1=13.31
WALL=[0.9, 0.83, 0.7, 1]; ROOF=[0.58, 0.28, 0.19, 1]; ACCENT=[0.1, 0.12, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-112.07440097,33.53708328)
FOOTPRINTS=[{"gersId":"7dcdf904-e29c-4b42-90a6-797887e53f64","version":2,"outline":[[-112.0743189, 33.5370454], [-112.074304, 33.5370454], [-112.0743034, 33.5371642], [-112.0743181, 33.5371642], [-112.0743179, 33.5371968], [-112.0743772, 33.537197], [-112.0743774, 33.5371623], [-112.0744658, 33.5371626], [-112.0744658, 33.5371799], [-112.074544, 33.5371802], [-112.0745444, 33.5370796], [-112.0745191, 33.5370795], [-112.0745197, 33.5369481], [-112.0744525, 33.5369479], [-112.0744524, 33.5369723], [-112.0743501, 33.5369719], [-112.0743499, 33.5370199], [-112.074319, 33.5370198], [-112.0743189, 33.5370454]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000613e0fa4c1045cc0cebb56e7bdc44040917d9065c1045cc0cebb56e7bdc44040d33e0c63c1045cc07fcae7cbc1c440400e40b4a0c1045cc07fcae7cbc1c440407980dd9fc1045cc007c25fddc2c440405b649698c2045cc031410ddfc2c44040f0236d99c2045cc07392f7bbc1c44040e9ea330cc4045cc032d17bbec1c44040e9ea330cc4045cc0c6489b4fc2c440403c873254c5045cc085871f52c2c440406506e055c5045cc0a4ac3a06bfc440405a5bc2ebc4045cc00fed6305bfc44040189a46eec4045cc01d9320b7bac44040c0266bd4c3045cc0f41373b5bac44040f5c6ffd3c3045cc0d0ad2182bbc4404014fdeb26c2045cc07cafc67ebbc440407f3d1526c2045cc08de66d11bdc440402c9e7aa4c1045cc0f9269710bdc44040613e0fa4c1045cc0cebb56e7bdc44040",-112.07440097,33.53708328)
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
    # Cross-hipped Mission Revival: main hip + lower east wing hip abutting,
    # panelized planes meet in valleys; guesthouse contributor not in footprint.
    _block(s,-12,7,-1,10,0,6.0); _hip(s,-12,7,-1,10,6.0,7.9,inset=5.2,over=0.55)
    _block(s,7,12.4,-8,5,0,5.2); _hip(s,7,12.4,-8,5,5.2,6.7,inset=2.4,over=0.5)
    _block(s,-0.5,10.6,10,13.2,0,4.4); _hip(s,-0.5,10.6,10,13.2,4.4,5.7,inset=2.6,over=0.45)
    _tri(s,(7,-1,5.2),(7,5,5.2),(7,2,6.7),"roof")
    # east entry porch attached to main east wall: thick columns, arch spandrel, tile shed
    _slab(s,-3.2,3.2,-2.7,-1,0,0.3,"trim"); _shed(s,-3.4,3.4,-2.9,-1,2.85,3.45,over=0.3)
    for u in (-3.0,0,3.0): _slab(s,u-0.24,u+0.24,-2.85,-2.4,0.3,2.9,"wall")
    _arcade(s,(-3.0,-2.62),(3.0,-2.62),(0,-1),0.3,2.9,n=2)
    _open(s,(3.2,-1),(-3.2,-1),(0,-1),3.2,1.6,0.3,2.75,arch=True,mull=1)
    _wins(s,(7,-1),(-12,-1),(0,-1),[3.5,7,12,16],1.35,1.0,2.7,mull=2)
    _wins(s,(7,-1),(-12,-1),(0,-1),[3.5,7,12,16],1.35,3.9,5.5,mull=2,arch=True)
    _wins(s,(-12,10),(7,10),(0,1),[4,9,14],1.3,1.0,2.7,mull=2)
    _wins(s,(-12,10),(7,10),(0,1),[4,9,14],1.3,3.9,5.5,mull=2)
    _wins(s,(12.4,5),(12.4,-8),(1,0),[3.5,7,10.5],1.25,1.0,2.6,mull=2)
    _wins(s,(-0.5,13.2),(10.6,13.2),(0,1),[2.8,5.6,8.4],1.25,1.0,2.7,mull=2,arch=True)
    _band(s,-12,7,-1,10,5.72,6.0,"roof",0.1)  # tile coping/eave band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and footprint height 5.238986968994141 checked; see README.",photo_credit="NRHP nomination Text PDF (photos embedded) / substitute description where not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
