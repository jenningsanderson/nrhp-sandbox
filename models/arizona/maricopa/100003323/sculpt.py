#!/usr/bin/env python3
"""Celebrity Theatre (100003323), 440 N 32nd St., Phoenix.
Evidence: Celebrity Theatre icosagonal (20-sided) concrete building, inverted-cone roof of wedge double-tees on T columns, projecting pods between columns except four entrances, three levels.
MATCH: candidate score 115.0 dist 0.0m area 2840m2 GERS 0049132e-f67f-48a6-8384-f0365e866f11; score>=34 with margin / point-in-footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u 60.3m at 13.7deg, v 59.7m. Individually sculpted, explicit dimensions; no generator."""
import math, sys
from pathlib import Path
REF="100003323"; NAME='Celebrity Theatre'; GERS="0049132e-f67f-48a6-8384-f0365e866f11"
ANG=13.7; EAVE=10.5; TOTAL=12.3; W=60.34; D=59.73
U0=-31.41; U1=28.93; V0=-28.76; V1=30.97
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.66, 0.62, 0.56, 1]; ACCENT=[0.1, 0.12, 0.14, 1]; TEXTURE="ashlar"
ANCHOR=(-112.01473193,33.45442205)
FOOTPRINTS=[{"gersId":"0049132e-f67f-48a6-8384-f0365e866f11","version":1,"outline":[[-112.0144307, 33.4543595], [-112.0144202, 33.4544426], [-112.0144421, 33.4545281], [-112.0144951, 33.4546036], [-112.0145741, 33.4546611], [-112.0146708, 33.4546949], [-112.0147753, 33.4547015], [-112.014877, 33.4546802], [-112.0149654, 33.4546332], [-112.0150315, 33.4545653], [-112.0150685, 33.4544835], [-112.0150725, 33.4543961], [-112.0150453, 33.4543157], [-112.0149903, 33.4542459], [-112.0149126, 33.4541932], [-112.0148194, 33.4541626], [-112.0147195, 33.4541569], [-112.0146222, 33.4541767], [-112.0145366, 33.45422], [-112.0144707, 33.4542829], [-112.0144307, 33.4543595]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000015000000bd23be6eec005cc03f90bc7328ba4040b7d9b342ec005cc06174d42c2bba4040e0cb8e9eec005cc0774e0efa2dba4040f21cdb7ced005cc06a52657330ba404098b734c8ee005cc0b7a1bd5532ba4040328dcb5df0005cc03994467133ba404078921914f2005cc098f8a3a833ba40409b1da9bef3005cc0c291f6f532ba404094e46f31f5005cc082d6b26b31ba40403b3aae46f6005cc0beb21c322fba4040c9acdee1f6005cc02b89ec832cba40406aa4a5f2f6005cc00877c2a629ba404058dd8f80f6005cc099c7500427ba40407610e099f5005cc0c96bcaba24ba40401853fa53f4005cc06508b60023ba40402a9611cdf2005cc07d08050022ba404043c70e2af1005cc05a6034d021ba4040ebb2f391ef005cc0778d4c7622ba40401566eb2aee005cc0359886e123ba404004d08316ed005cc0e7502bf125ba4040bd23be6eec005cc03f90bc7328ba4040",-112.01473193,33.45442205)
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
    # 20-sided drum from footprint polygon; inverted cone seated on rim ring
    # (no floating disc/gap), pods aligned to facets, 4 entrances.
    a=math.radians(ANG); poly=[(x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a)) for x,y in PTS]
    cu=sum(p[0] for p in poly)/len(poly); cv=sum(p[1] for p in poly)/len(poly)
    for i in range(len(poly)):
        p,q=poly[i],poly[(i+1)%len(poly)]
        out=( (p[0]+q[0])/2-cu,(p[1]+q[1])/2-cv); L=math.hypot(*out); out=(out[0]/L,out[1]/L)
        _wall(s,p,q,0,10.8,"wall",0,out)
        _wall(s,p,q,10.5,12.05,"trim",0.32,out)  # tension/compression rim ring
        _wall(s,p,q,3.45,3.75,"trim",0.06,out); _wall(s,p,q,7.0,7.3,"trim",0.06,out)
        # inverted-cone wedge panelized, rim seated on ring, centre dip
        for k in range(10):  # radial wedge strips, rim -> centre dip
            f0,f1=k/10,(k+1)/10
            _q(s,[(p[0]+(cu-p[0])*f0+out[0]*0.32*(1-f0),p[1]+(cv-p[1])*f0+out[1]*0.32*(1-f0),12.05-1.4*f0),
                  (q[0]+(cu-q[0])*f0+out[0]*0.32*(1-f0),q[1]+(cv-q[1])*f0+out[1]*0.32*(1-f0),12.05-1.4*f0),
                  (q[0]+(cu-q[0])*f1+out[0]*0.32*(1-f1),q[1]+(cv-q[1])*f1+out[1]*0.32*(1-f1),12.05-1.4*f1),
                  (p[0]+(cu-p[0])*f1+out[0]*0.32*(1-f1),p[1]+(cv-p[1])*f1+out[1]*0.32*(1-f1),12.05-1.4*f1)],"roof")
        # T column at facet vertex
        s.column(p[0]+out[0]*0.55,p[1]+out[1]*0.55,0,12.05,0.24,mat="trim")
        mid=((p[0]+q[0])/2,(p[1]+q[1])/2); tan=(q[0]-p[0],q[1]-p[1]); tl=math.hypot(*tan); tan=(tan[0]/tl,tan[1]/tl)
        if i%5==0:  # entrance facet
            _open(s,p,q,out,tl/2,3.4,0.1,4.7,mull=2)
            f0=(mid[0]-tan[0]*2.4+out[0]*2.0,mid[1]-tan[1]*2.4+out[1]*2.0)
            f1=(mid[0]+tan[0]*2.4+out[0]*2.0,mid[1]+tan[1]*2.4+out[1]*2.0)
            _q(s,[(mid[0]-tan[0]*2.4,mid[1]-tan[1]*2.4,5.0),(mid[0]+tan[0]*2.4,mid[1]+tan[1]*2.4,5.0),(f1[0],f1[1],5.0),(f0[0],f0[1],5.0)],"trim")
        else:  # projecting pod aligned to facet
            hw=tl/2-0.85; dep=1.7
            c=[(mid[0]-tan[0]*hw,mid[1]-tan[1]*hw),(mid[0]+tan[0]*hw,mid[1]+tan[1]*hw),
               (mid[0]+tan[0]*hw+out[0]*dep,mid[1]+tan[1]*hw+out[1]*dep),
               (mid[0]-tan[0]*hw+out[0]*dep,mid[1]-tan[1]*hw+out[1]*dep)]
            _wall(s,c[3],c[2],0,10.35,"wall",0,out)
            _wall(s,c[0],c[3],0,10.35,"wall",0,(-tan[0],-tan[1]))
            _wall(s,c[2],c[1],0,10.35,"wall",0,(tan[0],tan[1]))
            _q(s,[(c[0][0],c[0][1],10.35),(c[1][0],c[1][1],10.35),(c[2][0],c[2][1],10.35),(c[3][0],c[3][1],10.35)],"roof")
            _open(s,c[3],c[2],out,hw,2*hw-0.7,1.15,4.3,mull=2)
            _open(s,c[3],c[2],out,hw,2*hw-0.7,5.9,9.3,mull=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and footprint height 12.3 checked; see README.",photo_credit="NRHP nomination Text PDF (photos embedded) / substitute description where not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
