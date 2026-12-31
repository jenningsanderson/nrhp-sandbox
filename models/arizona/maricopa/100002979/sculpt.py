#!/usr/bin/env python3
"""Our Lady of Perpetual Help Mission Church (100002979), 3817 N Brown Ave., Scottsdale.
Evidence: 1933 OLPH Mission Church, single-story rectangular, Mission Revival curvilinear parapet west facade, three-story bell tower NW corner dome+cross, four-bay north arcade, lath/stucco, stained glass.
MATCH: candidate score 104.2 dist 0.0m area 462m2 GERS f58a7d56-7490-4601-bdfc-40bc330699e4; score>=34 with margin / point-in-footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u 15.9m at 89.6deg, v 30.3m. Individually sculpted, explicit dimensions; no generator."""
import math, sys
from pathlib import Path
REF="100002979"; NAME='Our Lady of Perpetual Help Mission Church'; GERS="f58a7d56-7490-4601-bdfc-40bc330699e4"
ANG=89.6; EAVE=5.2; TOTAL=6.4; W=15.86; D=30.32
U0=-9.93; U1=5.93; V0=-21.65; V1=8.66
WALL=[0.9, 0.82, 0.68, 1]; ROOF=[0.45, 0.36, 0.3, 1]; ACCENT=[0.20, 0.26, 0.48, 1]; TEXTURE="stucco"
ANCHOR=(-111.92428120,33.49200874)
FOOTPRINTS=[{"gersId":"f58a7d56-7490-4601-bdfc-40bc330699e4","version":3,"outline":[[-111.9241649, 33.4920616], [-111.9243332, 33.4920625], [-111.9243333, 33.4920444], [-111.9243742, 33.4920447], [-111.9243744, 33.492007], [-111.9243626, 33.4920069], [-111.9243627, 33.4919972], [-111.9243628, 33.4919765], [-111.924363, 33.4919531], [-111.9243633, 33.4919194], [-111.9240487, 33.4919177], [-111.9240476, 33.492061], [-111.9241649, 33.4920616]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000001c67898425fb5bc008cfdfdffbbe4040da26704628fb5bc0448b6ce7fbbe4040a486db4628fb5bc00817974ffbbe4040099167f228fb5bc0c7551b52fbbe40409e503ef328fb5bc09833db15fabe40405029c0c128fb5bc003740415fabe40401b892bc228fb5bc09edca5c3f9be4040e5e896c228fb5bc045f30016f9be40407aa86dc328fb5bc03ad5b551f8be4040d9c7afc428fb5bc04ca20337f7be4040539a289d23fb5bc06ae9c028f7be4040a07c8b9823fb5bc08b51d7dafbbe40401c67898425fb5bc008cfdfdffbbe4040",-111.92428120,33.49200874)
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
    # Mission church: white nave, curvilinear west parapet in front of low
    # shingle roof, NW bell tower/dome, four-bay north arcade.
    _block(s,-9,5,-20,5,0,5.2)
    _gable(s,-9,5,-20.2,4.6,5.0,6.15,axis="v",over=0.25,ends="lo")
    for i in range(20):  # curvilinear parapet, stepped arc, visible above roof
        u0=-9+14*i/20; u1=-9+14*(i+1)/20; h=5.25+1.85*math.sin(math.pi*(i+0.5)/20)**1.3
        _wall(s,(u0,5),(u1,5),4.6,h,"wall",0.05,(0,1)); _slab(s,u0,u1,4.78,5.28,h,h+0.15,"trim")
    # NW bell tower (u high, v high corner), dome seated on cap, cross
    _block(s,0.2,4.4,4.6,8.9,0,10.2); _band(s,0.2,4.4,4.6,8.9,9.85,10.25,"trim",0.30)
    _open(s,(0.2,8.9),(4.4,8.9),(0,1),2.1,1.5,7.6,9.7,arch=True,mull=1)
    _open(s,(4.4,4.6),(4.4,8.9),(1,0),2.15,1.5,7.6,9.7,arch=True,mull=1)
    _open(s,(0.2,8.9),(4.4,8.9),(0,1),2.1,1.1,4.2,6.2,arch=True,mull=0)
    _slab(s,-0.05,4.65,4.35,9.15,10.2,10.55,"trim")
    s.cone(2.3,6.75,2.55,10.55,12.65,mat="roof",seg=16)
    _slab(s,2.16,2.44,6.61,6.89,12.6,13.75,"trim"); _slab(s,1.85,2.75,6.63,6.87,13.15,13.4,"trim")
    # west entry + stained-glass arch above, under parapet
    _open(s,(-9,5),(5,5),(0,1),5.2,2.2,0.1,3.4,arch=True,mull=1)
    _open(s,(-9,5),(5,5),(0,1),5.2,1.4,3.9,5.6,arch=True,mull=1)
    _wins(s,(-9,5),(5,5),(0,1),[1.8,11.2],1.15,1.6,4.2,arch=True,mull=0)
    _slab(s,-5.2,-2.4,5,6.3,0,0.32,"trim")
    # four-bay north arcade attached to north (u=5) wall
    _q(s,[(5,-15,3.9),(7.3,-15,3.4),(7.3,2.5,3.4),(5,2.5,3.9)],"roof")
    for i in range(5): s.column(7.05,-14.5+i*4.1,0,3.4,0.17,mat="wall")
    _arcade(s,(7.05,-14.5),(7.05,1.9),(1,0),0,3.42,n=4)
    _wins(s,(5,2.5),(5,-20),(1,0),[4.5,9,13.5,18],1.35,1.7,4.5,arch=True,mull=1)
    _wins(s,(-9,-20),(-9,5),(-1,0),[5,11,17,22],1.35,1.7,4.5,arch=True,mull=1)
    _open(s,(5,-20),(-9,-20),(0,-1),7,1.4,0.1,2.8,arch=True,mull=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and footprint height 6.261362075805664 checked; see README.",photo_credit="NRHP nomination Text PDF (photos embedded) / substitute description where not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
