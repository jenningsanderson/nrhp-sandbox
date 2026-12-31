#!/usr/bin/env python3
"""Greenway, John and Isabella, House (98000052), 1 Greenway House Dr., Ajo.
Evidence: NPS Text Section 7 + Photos viewed. 1924 Greenway House, Pueblo Revival stuccoed adobe one-story irregular horizontal massing stepped with hillside, flat roof behind parapet, tile-covered shed roofs over two front verandas on heavy timbers/log columns, 3/3 casement windows, multipane picture window master suite, elaborate bell-shaped chimney tops, attached guest quarters/garage 1925 with vigas/canales at lower level, copper-ore accent over portico.
MATCH: score 39.9 dist 0.1m area 634.0m2, margin 20.2; diagonal footprint on hill, modelled long veranda front SE.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 213deg, front +v,
modelled 40x18m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="98000052"; NAME="Greenway, John and Isabella, House"; GERS="d84ab629-bd98-40dd-bcf2-71c3243bad9f"
ANG=213; EAVE=4.4; TOTAL=5.6; W=40; D=18; CU=-5.19; CV=1.21
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.62, 0.3, 0.17, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-112.8699168,32.36654234)
FOOTPRINTS=[{'gersId': 'd84ab629-bd98-40dd-bcf2-71c3243bad9f', 'version': 3, 'outline': [[-112.869961, 32.3664203], [-112.8696722, 32.3665786], [-112.8697175, 32.3666376], [-112.8696249, 32.3666883], [-112.8696629, 32.3667377], [-112.870015, 32.3665448], [-112.8700236, 32.3665559], [-112.8700755, 32.3665275], [-112.8700571, 32.3665036], [-112.8701289, 32.3664643], [-112.8700787, 32.3663989], [-112.8699843, 32.3664506], [-112.869961, 32.3664203]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000010000000d000000e9f2e670ad375cc0968b42dce62e4040624f96b5a8375cc0ec342d0cec2e404091d09673a9375cc0f1bd1afbed2e4040635232efa7375cc0b52968a4ef2e4040d982948ea8375cc0eadacd42f12e4040e2016553ae375cc06a42a4f0ea2e4040e22f7777ae375cc0f353c14deb2e404041632651af375cc0d5ca845fea2e4040c489f903af375cc0e2ee0797e92e40407c332031b0375cc065d35b4de82e40408e5c925eaf375cc02b65be28e62e40402422a1d2ad375cc0bf4c6fdae72e4040e9f2e670ad375cc0968b42dce62e4040",-112.8699168,32.36654234)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def sg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    # panelized walls ~1.7m panels (painter-sort / bay rhythm)
    segs=[]
    if 'N' in sides: segs.append(((u0,v1),(u1,v1)))
    if 'S' in sides: segs.append(((u1,v0),(u0,v0)))
    if 'E' in sides: segs.append(((u1,v0),(u1,v1)))
    if 'W' in sides: segs.append(((u0,v1),(u0,v0)))
    for a,b in segs:
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/1.7)); m=max(1,math.ceil(abs(h1-h0)/1.8))
        for i in range(n):
            p=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n); q=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n)
            for j in range(m): s.seg(p,q,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
def flat(s,u0,u1,v0,v1,h,mat='trim',inset=0.35):
    u0+=inset;u1-=inset;v0+=inset;v1-=inset
    nu=max(1,math.ceil((u1-u0)/1.7)); nv=max(1,math.ceil((v1-v0)/1.7))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,h-0.22,h,mat=mat)
def parapet(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    pw(s,u0,u1,v0,v1,h0,h1,mat); flat(s,u0,u1,v0,v1,h0+0.05)
def _tri(s,a,b,c,mat):
    n=max(1,math.ceil(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/1.7))
    def mix(i,j):
        k=n-i-j; return P(T(*[ (a[q]*k+b[q]*i+c[q]*j)/n for q in (0,1)]),(a[2]*k+b[2]*i+c[2]*j)/n)
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
            if i+j<n-1: s.B.g.triangle(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
def _quad(s,pts,mat):
    nu=max(1,math.ceil(max(math.dist(pts[0],pts[1]),math.dist(pts[3],pts[2]))/1.7))
    nv=max(1,math.ceil(max(math.dist(pts[1],pts[2]),math.dist(pts[0],pts[3]))/1.7))
    def mix(i,j):
        a,b=i/nu,j/nv
        return (T(*[pts[0][q]*(1-a)*(1-b)+pts[1][q]*a*(1-b)+pts[2][q]*a*b+pts[3][q]*(1-a)*b for q in (0,1)]),
                pts[0][2]*(1-a)*(1-b)+pts[1][2]*a*(1-b)+pts[2][2]*a*b+pts[3][2]*(1-a)*b)
    for i in range(nu):
        for j in range(nv):
            p=[mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1)]
            s.B.roof_quad(mat,(p[0][0],p[0][1]),(p[1][0],p[1][1]),(p[2][0],p[2][1]),(p[3][0],p[3][1]))
def gable(s,u0,u1,v0,v1,eave,ridge,axis='u',mat='roof',gmat='wall',over=0.32):
    if axis=='u':
        vm=(v0+v1)/2
        _quad(s,[(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge)],mat)
        _quad(s,[(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge)],mat)
        _tri(s,(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge),gmat); _tri(s,(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge),gmat)
    else:
        um=(u0+u1)/2
        _quad(s,[(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge)],mat)
        _quad(s,[(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge)],mat)
        _tri(s,(u0,v0,eave),(u1,v0,eave),(um,v0,ridge),gmat); _tri(s,(u1,v1,eave),(u0,v1,eave),(um,v1,ridge),gmat)
def hip(s,u0,u1,v0,v1,eave,ridge,inset,mat='roof',over=0.32):
    u0-=over;u1+=over;v0-=over;v1+=over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset
        _quad(s,[(u0,v0,eave),(u1,v0,eave),(b,vm,ridge),(a,vm,ridge)],mat)
        _quad(s,[(u1,v1,eave),(u0,v1,eave),(a,vm,ridge),(b,vm,ridge)],mat)
        _tri(s,(u1,v0,eave),(u1,v1,eave),(b,vm,ridge),mat); _tri(s,(u0,v1,eave),(u0,v0,eave),(a,vm,ridge),mat)
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset
        _quad(s,[(u1,v0,eave),(u1,v1,eave),(um,b,ridge),(um,a,ridge)],mat)
        _quad(s,[(u0,v1,eave),(u0,v0,eave),(um,a,ridge),(um,b,ridge)],mat)
        _tri(s,(u0,v1,eave),(u1,v1,eave),(um,b,ridge),mat); _tri(s,(u1,v0,eave),(u0,v0,eave),(um,a,ridge),mat)
def shed(s,u0,u1,v0,v1,h0,h1,axis='v',mat='roof',over=0.28):
    if axis=='v': _quad(s,[(u0-over,v0-over,h0),(u1+over,v0-over,h0),(u1+over,v1+over,h1),(u0-over,v1+over,h1)],mat)
    else: _quad(s,[(u0-over,v1+over,h0),(u0-over,v0-over,h0),(u1+over,v0-over,h1),(u1+over,v1+over,h1)],mat)
def wins(s,seg,ts,w,h0,h1,kind='rect',mat='accent'):
    for t in ts: s.win(seg,t,w,h0,h1,kind,mat)
def porch(s,u0,u1,v0,v1,deck,roofh,edge='N',mat='roof',posts=5,rail=False):
    if deck>0.05: s.box(u0,u1,v0,v1,0,deck,mat='trim')
    flat(s,u0-0.25,u1+0.25,v0-0.25,v1+0.25,roofh+0.18,mat=mat,inset=0)
    for i in range(posts):
        t=i/(posts-1) if posts>1 else 0.5
        if edge=='N': uu,vv=u0+(u1-u0)*t,v1-0.28
        elif edge=='S': uu,vv=u0+(u1-u0)*t,v0+0.28
        elif edge=='E': uu,vv=u1-0.28,v0+(v1-v0)*t
        else: uu,vv=u0+0.28,v0+(v1-v0)*t
        s.column(uu,vv,deck,roofh,0.13,mat='trim')
    if rail:
        seg={'N':sg(u0,v1-0.15,u1,v1-0.15),'S':sg(u0,v0+0.15,u1,v0+0.15),
             'E':sg(u1-0.15,v0,u1-0.15,v1),'W':sg(u0+0.15,v0,u0+0.15,v1)}[edge]
        s.rail(seg,deck+0.05,deck+0.95,n=max(5,int(max(u1-u0,v1-v0)/0.9)))
def mission(s,uc,v,half,hbase,hpeak,mat='wall',thick=0.4):
    n=13
    for i in range(n):
        t=(i+0.5)/n; uu=uc-half+2*half*t; hh=hbase+(hpeak-hbase)*(1-(2*t-1)**2)**0.65
        s.box(uu-half/n,uu+half/n,v-thick/2,v+thick/2,hbase-1.2,hh,mat=mat)
def vigas(s,seg,h,n,mat='accent'):
    a,b=seg
    for i in range(n):
        t=(i+0.5)/n; uu=a[0]+(b[0]-a[0])*t; vv=a[1]+(b[1]-a[1])*t
        s.box(uu-0.11,uu+0.11,vv-0.11,vv+0.11,h-0.22,h,mat=mat)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (stepped horizontal masses)
    pw(s,-W2,-W2+14,-D2,D2-3.4,0,5.0)
    pw(s,-W2+14,W2-13,-D2,D2-3.4,0,EAVE)
    pw(s,W2-13,W2,-D2,D2-3.4,0,3.8)
    flat(s,-W2,-W2+14,-D2,D2-3.4,5.0); flat(s,-W2+14,W2-13,-D2,D2-3.4,EAVE); flat(s,W2-13,W2,-D2,D2-3.4,3.8)
    # Stage 2: openings/features
    wins(s,sg(-W2,D2-3.4,W2,D2-3.4),[0.08,0.20,0.34,0.48,0.62,0.76,0.90],1.45,1.15,3.15)
    wins(s,sg(-W2,D2-3.4,W2,D2-3.4),[0.27,0.55,0.83],1.25,0.2,2.85,'door')
    for seg in (Lf,Rt): wins(s,seg,[0.3,0.62],1.4,1.15,3.05)
    wins(s,Bk,[0.14,0.32,0.5,0.68,0.86],1.4,1.15,3.1)
    # Stage 3: materials/refinement
    porch(s,-W2+2,W2-2,D2-3.4,D2,0.3,3.55,edge='N',posts=11)  # tile veranda
    shed(s,-W2+1.7,W2-1.7,D2-3.7,D2+0.35,4.15,3.55,axis='v')
    for uu,hh in ((-W2+5,5.0),(0,EAVE),(W2-6,3.8)):  # bell-top chimneys
        s.chimney(uu,-2,hh-0.5,hh+1.25,0.95,mat='wall')
        s.cone(uu,-2,0.78,hh+1.25,hh+1.75,mat='trim',seg=4)
    vigas(s,sg(W2-13,D2-3.4,W2,D2-3.4),3.55,6)
    s.box(-0.55,0.55,D2-3.4,D2-3.12,3.25,3.95,mat='accent')  # copper-ore portico accent
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.6m: one story stepped masses + parapet/chimneys, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
