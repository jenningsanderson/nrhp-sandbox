#!/usr/bin/env python3
"""El Encanto Apartments (94001181), 2820 E. Sixth St., Tucson.
Evidence: NPS Text Section 7 + Photos viewed. 1940 El Encanto Apartments, Monterey Style one/two-story complex around three courts, painted brick walls, low-pitched gable cedar-shake roofs with exposed rafters, deep porches/balconies all units, metal casement windows with wood shutters, wood stairs to second-story porches; modelled largest south/central two-story block only.
MATCH: NRHP point bogus ~350m north; six polygon-overlap footprints in complex, chosen largest 543.3m2 bbox 33x28m south block; identity_held complex, other blocks/courts excluded.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front +v,
modelled 32x20m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="94001181"; NAME="El Encanto Apartments"; GERS="a09f8db7-371a-444f-818d-3642852fab78"
ANG=0; EAVE=6.3; TOTAL=8.0; W=32; D=20; CU=1.14; CV=0.18
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.45, 0.38, 0.3, 1]; ACCENT=[0.08, 0.12, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-110.92357459,32.22197261)
FOOTPRINTS=[{'gersId': 'a09f8db7-371a-444f-818d-3642852fab78', 'version': 3, 'outline': [[-110.9233895, 32.2218538], [-110.9233943, 32.2220994], [-110.9234839, 32.2220982], [-110.9234824, 32.2220159], [-110.9235603, 32.2220148], [-110.92356, 32.2219988], [-110.9235964, 32.2219992], [-110.9236069, 32.2219991], [-110.9236068, 32.2219852], [-110.9236042, 32.2219127], [-110.9236449, 32.2219121], [-110.9236455, 32.2219398], [-110.9237355, 32.2219386], [-110.9237337, 32.221849], [-110.9233895, 32.2218538]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000010000000f00000011fe45d018bb5bc025bf8fb4651c404005f467e418bb5bc009bbcdc06d1c40407b38375c1abb5bc00fc0bcb66d1c40409f9bec551abb5bc094d85a046b1c40409318a99c1bbb5bc02e9d20fb6a1c404033f9669b1bbb5bc029e0e8746a1c4040032d13341cbb5bc07cde43786a1c404009771d601cbb5bc0e71e6d776a1c40403f17b25f1cbb5bc01719d3026a1c4040b05cca541cbb5bc09588a6a2671c404080a77fff1cbb5bc0180b9e9d671c40403fe603021dbb5bc02457fb85681c4040dfa9807b1ebb5bc02a5cea7b681c4040a3edf3731ebb5bc03dd34b8c651c404011fe45d018bb5bc025bf8fb4651c4040",-110.92357459,32.22197261)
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
    pw(s,-W2,W2,-D2+2.6,D2-2.6,0,EAVE)  # stage-5: walls moved out, balconies 2.6m deep (were 4m, obscuring openings)
    gable(s,-W2,W2,-D2+2.6,D2-2.6,EAVE,TOTAL,axis='u')
    # Stage 2: openings/features
    for seg in (sg(-W2,D2-2.6,W2,D2-2.6),sg(W2,-D2+2.6,-W2,-D2+2.6)):
        wins(s,seg,[i/11+0.045 for i in range(11)],1.35,0.9,2.7)
        wins(s,seg,[i/11+0.045 for i in range(11)],1.35,3.9,5.7)
        wins(s,seg,[0.16,0.5,0.84],1.15,0.15,2.6,'door')
    for seg in (Lf,Rt): wins(s,seg,[0.35,0.65],1.3,1.0,2.7); wins(s,seg,[0.5],1.3,4.0,5.7)
    # Stage 3: materials/refinement
    for v0,v1,edge in ((D2-2.6,D2,'N'),(-D2,-D2+2.6,'S')):  # balconies both courts, shallower
        s.box(-W2,W2,v0,v1,3.05,3.28,mat='trim')
        flat(s,-W2+0.3,W2-0.3,v0,v1,6.2,mat='roof',inset=0.12)  # roof slab raised/inset clear of upper windows
        for i in range(7):  # columns between openings, not over them
            uu=-W2+W*(i+0.5)/7; vv=v1-0.3 if edge=='N' else v0+0.3
            s.column(uu,vv,0,6.2,0.13,mat='trim')
        seg=sg(-W2,v1-0.18,W2,v1-0.18) if edge=='N' else sg(-W2,v0+0.18,W2,v0+0.18)
        s.rail(seg,3.3,4.25,n=28)
    vigas(s,sg(-W2,D2-2.6,W2,D2-2.6),EAVE-0.15,22,mat='roof')  # stage-5: wood vigas on wall under eave, not floating on balcony edge
    for uu in (-W2+1.2,W2-1.2): s.steps(sg(uu-1,D2,uu+1,D2),0.5,w=1.8,top=3.05,n=8)  # court stairs to balcony
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.0m: two stories + low gable shake roof, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
