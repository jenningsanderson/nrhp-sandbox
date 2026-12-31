#!/usr/bin/env python3
"""Boudreaux--Robison House (92000253), 101 N. Bella Vista Dr., Tucson.
Evidence: NPS Text Section 7 + Photos viewed. c.1908 two-level vesicular basalt (malapai) house, uncoursed rubble stone walls 18in, flat composition roof, main entrance east up stone stairs to 12x15ft covered porch on massive stone columns with arched openings, stone arches over entry/windows, lower level partly subterranean, 1929 additions doubling top floor to about 2000sqft, wood double-hung windows.
MATCH: DUPLICATE GERS resolved: top candidate ce4e66e1 shared with Copper Bell; Boudreaux reassigned to west footprint 049e050e area 294.0m2 dist 15.1m (west of Copper Bell, Bella Vista side, top-floor size convergence); identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v,
modelled 24x14m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="92000253"; NAME="Boudreaux--Robison House"; GERS="049e050e-cee8-4110-950b-51f32dc85952"
ANG=-90; EAVE=6.6; TOTAL=7.4; W=24; D=14; CU=0.87; CV=1.9
WALL=[0.36, 0.33, 0.3, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-110.99336146,32.2210602)
FOOTPRINTS=[{'gersId': '049e050e-cee8-4110-950b-51f32dc85952', 'version': 2, 'outline': [[-110.9933407, 32.2211647], [-110.9934289, 32.2211581], [-110.9934229, 32.2211011], [-110.9934063, 32.2211023], [-110.9934036, 32.221077], [-110.9933616, 32.2210802], [-110.9933532, 32.2210007], [-110.9933811, 32.2209986], [-110.9933784, 32.2209732], [-110.9933568, 32.2209749], [-110.9933513, 32.2209232], [-110.9932536, 32.2209307], [-110.9932801, 32.2211814], [-110.993342, 32.2211767], [-110.9933407, 32.2211647]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000010000000f0000004a12dfe492bf5bc0ccc3f81f4f1c4040ae19cf5694bf5bc06c5f9be84e1c40403da6a43d94bf5bc008ce740a4d1c4040fc8804f893bf5bc002c985144d1c4040a26eb1ec93bf5bc0eb724a404c1c40408b46883c93bf5bc08665225b4c1c404020d84c1993bf5bc051723dc0491c4040ba3d528e93bf5bc01cbb9fae491c40406123ff8293bf5bc070a58dd9481c40409750662893bf5bc0525ed0e7481c40401abc541193bf5bc0be761f36471c404098288c7791bf5bc058970975471c40402151b2e691bf5bc0e3bd0fac4f1c404091ef52ea92bf5bc09091a2844f1c40404a12dfe492bf5bc0ccc3f81f4f1c4040",-110.99336146,32.2210602)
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
    # Stage 1: footprint lock + massing
    pw(s,-W2,W2,-D2,D2-3.2,0,EAVE)
    flat(s,-W2,W2,-D2,D2-3.2,EAVE)
    pw(s,-W2+3,W2-3,D2-3.2,D2,0,3.1)  # lower level east terrace mass
    flat(s,-W2+3,W2-3,D2-3.2,D2,3.1)
    # Stage 2: openings/features
    wins(s,sg(-W2,D2-3.2,W2,D2-3.2),[0.18,0.38,0.66,0.86],1.25,3.9,5.9,'arch')
    wins(s,sg(-W2,D2-3.2,W2,D2-3.2),[0.52],1.3,3.25,5.9,'door')
    wins(s,sg(-W2+3,D2,W2-3,D2),[0.25,0.5,0.75],1.15,0.8,2.6)
    for seg in (Lf,Rt): wins(s,seg,[0.3,0.62],1.2,3.9,5.8); wins(s,seg,[0.45],1.1,1.0,2.6)
    wins(s,Bk,[0.25,0.5,0.75],1.2,3.9,5.8)
    # Stage 3: materials/refinement
    porch(s,-2.3,2.3,D2-3.2,D2+1.3,3.1,6.15,edge='N',mat='trim',posts=3)  # stage-5: pale stone porch cap, not dark slab
    for uu in (-2.1,0,2.1): s.box(uu-0.42,uu+0.42,D2+0.55,D2+1.15,3.1,6.15,mat='wall')
    for t in (0.25,0.75): wins(s,sg(-2.3,D2+1.3,2.3,D2+1.3),[t],1.7,3.35,5.95,'arch')
    s.steps(sg(-2.3,D2+1.3,2.3,D2+1.3),0.5,w=2.2,top=3.1,n=8)
    s.band(-W2,W2,-D2,D2-3.2,EAVE-0.35,EAVE,mat='trim',off=0.07)
    # Stage 5 fix: legible two-level division -- stone band at terrace level + lower windows
    s.band(-W2,W2,-D2,D2-3.2,2.95,3.3,mat='trim',off=0.09)
    wins(s,sg(-W2+3,D2,W2-3,D2),[0.12,0.88],1.15,0.8,2.6)
    wins(s,Bk,[0.25,0.5,0.75],1.15,0.9,2.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 7.4m: two levels on slope + flat parapet, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
