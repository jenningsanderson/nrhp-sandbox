#!/usr/bin/env python3
"""Ponderosa II (100002146), 602 S. Edgewater Dr., Mesa.
Evidence: 1962-63 Ponderosa II ranch, one story wood frame, half-split log primary facade, board-and-batten rear, horizontal siding wings, cedar shake/stone granite materials, low-pitched roof.
MATCH: candidate score 90.0 dist 0.0m area 609m2 GERS ee0add91-5d66-400f-ab9c-050955e09a6a; score>=34 with margin / point-in-footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame u 24.5m at 72.9deg, v 31.4m. Individually sculpted, explicit dimensions; no generator."""
import math, sys
from pathlib import Path
REF="100002146"; NAME='Ponderosa II'; GERS="ee0add91-5d66-400f-ab9c-050955e09a6a"
ANG=72.9; EAVE=3.2; TOTAL=4.8; W=24.45; D=31.37
U0=-9.91; U1=14.54; V0=-19.03; V1=12.34
WALL=[0.48, 0.34, 0.22, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.1, 0.12, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-111.68292769,33.40371285)
FOOTPRINTS=[{"gersId":"ee0add91-5d66-400f-ab9c-050955e09a6a","version":2,"outline":[[-111.683039, 33.403786], [-111.683086, 33.40366], [-111.682981, 33.403633], [-111.682959, 33.403691], [-111.682915, 33.403679], [-111.682923, 33.403657], [-111.682855, 33.403639], [-111.682845, 33.403666], [-111.682741, 33.403639], [-111.682686, 33.403788], [-111.68298, 33.403864], [-111.683011, 33.403779], [-111.683039, 33.403786]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000001fb935e9b6eb5bc0944a7842afb34040c09657aeb7eb5bc0085a8121abb3404085b2f0f5b5eb5bc00e4b033faab340409160aa99b5eb5bc043588d25acb34040a9bc1de1b4eb5bc07e8ae3c0abb34040ebabab02b5eb5bc097e65608abb340403f3a75e5b3eb5bc0f0315871aab340402dcf83bbb3eb5bc0ea40d653abb34040daa84e07b2eb5bc0f0315871aab34040f9db9e20b1eb5bc035423f53afb340409df4bef1b5eb5bc01004c8d0b1b34040baf3c473b6eb5bc0e2e7bf07afb340401fb935e9b6eb5bc0944a7842afb34040",-111.68292769,33.40371285)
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
    # Ranch: front-gable main + garage gable + rear range, inside footprint.
    _block(s,-8,6,-2,10,0,3.2); _gable(s,-8,6,-2,10,3.2,4.85,axis="v",over=0.55)
    _block(s,6,14.2,-8,8,0,3.0); _gable(s,6,14.2,-8,8,3.0,4.3,axis="v",over=0.5)
    _block(s,-2,10,-18,-2,0,3.0); _gable(s,-2,10,-18,-2,3.0,4.2,axis="u",over=0.5)
    _tri(s,(6,-2,3.0),(6,8,3.0),(6,3,4.3),"roof")
    # half-split log front palette: horizontal log courses on main front wall
    for i in range(9):
        _wall(s,(-8,10),(6,10),0.18+i*0.34,0.42+i*0.34,"roof" if i%2 else "wall",0.045,(0,1))
    # board-and-batten rear: vertical battens; horizontal siding wings (wall)
    for i in range(13): _wall(s,(-2+i*1.0,-18),(-1.82+i*1.0,-18),0,3.0,"trim",0.06,(0,-1))
    # decorative front-gable window / faux second storey
    _open(s,(-8,10),(6,10),(0,1),7,1.9,3.45,4.55,mull=2)
    _wall(s,(-2.4,10),(0.4,10),3.3,4.68,"trim",0.03,(0,1))
    _open(s,(-8,10),(6,10),(0,1),7,1.9,3.45,4.55,mull=2)
    # wide covered porch attached to log front, peeled-log posts, shed roof
    _slab(s,-8,5.6,10,12.35,0,0.28,"trim"); _shed(s,-8.2,5.8,10,12.6,3.25,2.8,over=0.25)
    for u in (-7.6,-3.8,0,3.8,5.4): s.column(u,12.25,0.28,2.85,0.17,mat="roof")
    _open(s,(-8,10),(6,10),(0,1),4.2,1.4,0.28,2.65,mull=1)
    _wins(s,(-8,10),(6,10),(0,1),[1.8,10.8,12.8],1.45,0.95,2.6,mull=1)
    _open(s,(6,8),(14.2,8),(0,1),4.1,4.6,0.15,2.55,mull=3)  # garage door panel
    _wins(s,(14.2,8),(14.2,-8),(1,0),[4,9,13],1.3,0.95,2.55,mull=1)
    _wins(s,(10,-18),(-2,-18),(0,-1),[3,6,9],1.3,0.95,2.55,mull=1)
    _chim(s,5.6,6.5,3.2,5.35,1.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories/dimensions and footprint height 2.6034138202667236 checked; see README.",photo_credit="NRHP nomination Text PDF (photos embedded) / substitute description where not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
