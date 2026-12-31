#!/usr/bin/env python3
"""U.S. Post Office and Courthouse (83002995), 55 E. Broadway, Tucson.
Evidence: NPS Text Section 7 + Photos viewed. 1930 four-story brick Neoclassical U.S. Post Office/Courthouse, 141x115ft, flat roof with sloping mission-tile hip edge, south front with central glazed terra-cotta bay: six engaged columns in two stacked tiers, entries at either end of central bay, brick end bays with terra-cotta quoins, granite base, terra-cotta entablature, plain sides/rear.
MATCH: score 90.0 point-in-footprint, area 1597.7m2, named James A Walsh US Courthouse; margin over 27.8m neighbour; documented 43x35m fits footprint bbox.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front +v,
modelled 43x35m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="83002995"; NAME="U.S. Post Office and Courthouse"; GERS="66fc174a-63d9-475e-8512-7f6e72447b3b"
ANG=180; EAVE=14.5; TOTAL=16.0; W=43; D=35; CU=0.31; CV=-2.19
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.55, 0.28, 0.16, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-110.97010466,32.22134512)
FOOTPRINTS=[{'gersId': '66fc174a-63d9-475e-8512-7f6e72447b3b', 'version': 2, 'outline': [[-110.9699026, 32.2215499], [-110.9703642, 32.2215045], [-110.9703559, 32.2214491], [-110.9703162, 32.2211847], [-110.9703154, 32.2211793], [-110.9700835, 32.2212027], [-110.9698516, 32.2212261], [-110.9698562, 32.2212593], [-110.9698963, 32.2215505], [-110.9699026, 32.2215499]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000010000000a0000008bd35ae212be5bc04e7743bf5b1c4040640d72721abe5bc05bb56b425a1c4040c3fea14f1abe5bc0441db171581c4040db711ea919be5bc01370bec74f1c40408873c3a519be5bc0ae06729a4f1c4040e9b81ad915be5bc0b924bd5e501c40404afe710c12be5bc0c5420823511c4040a934bd1f12be5bc0cab78839521c4040bb40eec712be5bc0cbf44bc45b1c40408bd35ae212be5bc04e7743bf5b1c4040",-110.97010466,32.22134512)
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
    pw(s,-W2,W2,-D2,D2,0,EAVE)
    hip(s,-W2,W2,-D2,D2,EAVE,TOTAL,11)
    flat(s,-W2+9,W2-9,-D2+9,D2-9,TOTAL-0.05,inset=0)
    # Stage 2: openings/features
    # Stage 5 fix: glazed central bay (dark glass field), NOT a blank terra-cotta slab;
    # two tiers of six engaged terra-cotta columns in front, windows between them legible
    s.box(-12,12,D2-0.02,D2+0.18,0.9,14.0,mat='accent')  # glazed bay field
    for uu in (-12,12): s.box(uu-0.45,uu+0.45,D2-0.02,D2+0.42,0,EAVE,mat='trim')  # bay piers
    for h0,h1 in ((0,0.9),(7.0,7.6),(13.95,14.5)): s.box(-12,12,D2+0.18,D2+0.42,h0,h1,mat='trim')  # spandrels
    for uu in (-10,-6,-2,2,6,10):
        s.box(uu-0.45,uu+0.45,D2+0.18,D2+0.58,0.9,7.0,mat='trim')
        s.box(uu-0.45,uu+0.45,D2+0.18,D2+0.58,7.6,13.95,mat='trim')
    CB=sg(-W2,D2+0.20,W2,D2+0.20)  # window plane on glazed bay, behind columns
    for t in (0.30,0.40,0.50,0.60,0.70):
        wins(s,CB,[t],2.4,1.6,4.4); wins(s,CB,[t],2.4,5.2,7.0); wins(s,CB,[t],2.4,8.4,11.2); wins(s,CB,[t],2.4,11.8,13.8)
    for t in (0.10,0.90):
        wins(s,F,[t],1.6,1.4,4.2); wins(s,F,[t],1.6,5.0,7.6); wins(s,F,[t],1.6,8.6,11.2); wins(s,F,[t],1.6,12.0,13.9)
    wins(s,F,[0.205,0.795],1.9,0.15,3.6,'door')
    for seg in (Lf,Rt):
        for t in (0.14,0.30,0.46,0.62,0.78,0.92):
            for h0,h1 in ((1.5,4.2),(5.1,7.6),(8.7,11.2),(12.1,13.9)): wins(s,seg,[t],1.5,h0,h1)
    for t in (0.12,0.28,0.44,0.60,0.76,0.90):
        for h0,h1 in ((1.5,4.2),(5.1,7.6),(8.7,11.2)): wins(s,Bk,[t],1.5,h0,h1)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,0.9,mat='trim',off=0.10)
    s.band(-W2,W2,-D2,D2,7.05,7.55,mat='trim',off=0.12)
    s.band(-W2,W2,-D2,D2,13.95,14.5,mat='trim',off=0.14)
    for uu in (-W2+0.5,W2-0.5): s.box(uu-0.5,uu+0.5,D2-0.05,D2+0.3,0,EAVE,mat='trim')
    s.box(-7,7,D2+0.30,D2+0.46,7.12,7.5,mat='trim')  # blank title frieze between column tiers, lettering not modelled
    s.steps(F,0.205,w=3.0,top=0.5,n=3); s.steps(F,0.795,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.5m/total 16.0m: four stories + tile hip edge, photo proportion; Overture height 15.2m consistent.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
