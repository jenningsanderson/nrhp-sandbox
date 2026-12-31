#!/usr/bin/env python3
"""Copper Bell Bed and Breakfast (92000254), 25 N. Westmoreland Ave., Tucson.
Evidence: NPS Text Section 7 + Photos viewed. Copper Bell/Las Piedras: two-story vesicular basalt house, original one-story purplish stone with massive arched front porch wrapping to south porte-cochere, 1927 second story of lighter smaller stone projecting over porch, mosaic stone band at old parapet, low hipped Spanish-tile roof, wood double-hung windows, five radiating entry steps, annex/residence north excluded.
MATCH: score 38.7 dist 1.3m area 343.8m2 east stone house; duplicate claim by Boudreaux resolved to west footprint (see 92000253); modelled main house south portion, annex north excluded, identity_held complex.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v,
modelled 26x15.5m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="92000254"; NAME="Copper Bell Bed and Breakfast"; GERS="ce4e66e1-f482-44a6-9702-e852447cd04a"
ANG=-90; EAVE=6.9; TOTAL=9.2; W=22; D=13.5; CU=5.0; CV=1.07  # stage-5: modelled bbox 22x14.1 incl porch = 310m2, within 343.8m2 footprint area
WALL=[0.42, 0.36, 0.34, 1]; ROOF=[0.6, 0.3, 0.17, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-110.99319915,32.22110375)
FOOTPRINTS=[{'gersId': 'ce4e66e1-f482-44a6-9702-e852447cd04a', 'version': 2, 'outline': [[-110.9932436, 32.2212274], [-110.9932755, 32.2212245], [-110.993255, 32.2210592], [-110.9932257, 32.2210618], [-110.993208, 32.2209191], [-110.9930917, 32.2209294], [-110.9931128, 32.2210998], [-110.9931617, 32.2210954], [-110.9931763, 32.2212133], [-110.9932412, 32.2212076], [-110.9932436, 32.2212274]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000010000000b00000086bd9a4d91bf5bc053fdef2d511c4040c11a67d391bf5bc077499c15511c4040aa656b7d91bf5bc06e3df9aa4b1c4040fdc2860291bf5bc08cb2c8c04b1c4040098849b890bf5bc0e8c7ba13471c4040755b7dd08ebf5bc0cadc216a471c40404c4ffd288fbf5bc079138dff4c1c4040f24817f68fbf5bc0e525a4da4c1c404063ea533390bf5bc05a78a8b7501c40408cc2894391bf5bc036d0d787501c404086bd9a4d91bf5bc053fdef2d511c4040",-110.99319915,32.22110375)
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
    pw(s,-W2,W2,-D2,D2-3.0,0,EAVE)
    hip(s,-W2,W2,-D2,D2-3.0,EAVE,TOTAL,4.6)
    # Stage 5 fix: porte-cochere OPEN on stone piers, not a solid terrace mass
    flat(s,-W2,-W2+8,D2-3.0,D2,3.4,mat='roof',inset=0.08)
    for uu in (-W2+0.55,-W2+4,-W2+7.45): s.box(uu-0.45,uu+0.45,D2-0.75,D2-0.15,0,3.4,mat='wall')
    wins(s,sg(-W2,D2,W2,D2),[0.18],3.2,0.4,3.1,'arch')  # porte-cochere arch opening
    # Stage 2: openings/features
    wins(s,sg(-W2,D2-3.0,W2,D2-3.0),[0.16,0.36,0.64,0.84],1.3,0.9,2.9,'arch')
    wins(s,sg(-W2,D2-3.0,W2,D2-3.0),[0.5],1.4,0.15,3.1,'door')
    wins(s,sg(-W2,D2-3.0,W2,D2-3.0),[0.14,0.30,0.46,0.62,0.78,0.92],1.25,4.1,6.2)
    for seg in (Lf,Rt):
        wins(s,seg,[0.3,0.62],1.25,0.9,2.9); wins(s,seg,[0.3,0.62],1.25,4.1,6.2)
    wins(s,Bk,[0.2,0.42,0.64,0.86],1.25,4.1,6.2); wins(s,Bk,[0.3,0.7],1.25,0.9,2.9)
    # Stage 3: materials/refinement
    porch(s,-W2+8,W2,D2-3.0,D2+0.6,0.35,3.55,edge='N',mat='roof',posts=6)  # arched front porch
    for uu in (-W2+9.5,-1,4.5,W2-1.5): s.box(uu-0.45,uu+0.45,D2-0.15,D2+0.45,0.35,3.55,mat='wall')
    for t in (0.22,0.5,0.78): wins(s,sg(-W2+8,D2+0.6,W2,D2+0.6),[t],2.6,0.55,3.35,'arch')
    s.band(-W2,W2,-D2,D2-3.0,3.42,3.78,mat='trim',off=0.10)  # mosaic stone band
    s.band(-W2,W2,-D2,D2-3.0,6.5,6.9,mat='trim',off=0.08)  # lighter second-story stone read at eave
    s.steps(sg(-W2+8,D2+0.6,W2,D2+0.6),0.5,w=3.4,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.2m: two stories + low hip tile roof, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
