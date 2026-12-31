#!/usr/bin/env python3
"""Wright, Harold Bell, Estate (85000081), 850 N. Barbara Worth, Tucson.
Evidence: NPS Text Section 7 + Photos viewed. 1922 Pueblo Revival estate: large one-story irregular U-shaped main house around central courtyard, rough stucco earthen brown, parapet roofs, south front with carport, west wing, arched patio gate wall, Spanish-tile lean-to porch, iron canales, battered fireplace chimney, timber west porch on log columns; guest house/garage separate, not modelled.
MATCH: REJECTED nearest 365m2 at 38.1m (guest/garage-scale); chosen 1398.3m2 bbox 36x43m at 39.6m by size/U-plan convergence for large main house; identity_held reassignment, score 0.4.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 180deg, front +v,
modelled 34x40m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="85000081"; NAME="Wright, Harold Bell, Estate"; GERS="e8455a98-0828-4c55-8598-0bc6b73cb7ce"
ANG=180; EAVE=4.3; TOTAL=5.2; W=34; D=40; CU=-5.07; CV=-3.66
WALL=[0.56, 0.39, 0.27, 1]; ROOF=[0.52, 0.27, 0.15, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-110.85427254,32.23507268)
FOOTPRINTS=[{'gersId': 'e8455a98-0828-4c55-8598-0bc6b73cb7ce', 'version': 1, 'outline': [[-110.8543786, 32.2352998], [-110.8543793, 32.2351934], [-110.8544085, 32.2351935], [-110.8544096, 32.2350166], [-110.8543786, 32.2350165], [-110.8543791, 32.2349427], [-110.8541668, 32.2349417], [-110.8541669, 32.2349125], [-110.8540302, 32.2349118], [-110.8540278, 32.2352983], [-110.8543786, 32.2352998]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000010000000b000000bf599423aeb65bc0afe0c84d1e1e404048f88326aeb65bc0169e3cd11a1e40402a3bfda0aeb65bc0ab5d13d21a1e4040dc589aa5aeb65bc031822106151e4040bf599423aeb65bc09cc24a05151e4040b338ad25aeb65bc08b77369a121e40400ed539abaab65bc0bbfbd291121e4040d834a5abaab65bc0f775e09c111e4040f7b2486ea8b65bc0e5380197111e4040fdb73764a8b65bc0f6a633411e1e4040bf599423aeb65bc0afe0c84d1e1e4040",-110.85427254,32.23507268)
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
    # Stage 1: footprint lock + massing (U around courtyard, south patio wall)
    pw(s,-W2,-W2+11,-D2,D2,0,EAVE)       # east wing
    pw(s,W2-11,W2,-D2,D2-6,0,EAVE)       # west wing
    pw(s,-W2+11,W2-11,-D2,-D2+11,0,EAVE) # north connector
    flat(s,-W2,-W2+11,-D2,D2,EAVE); flat(s,W2-11,W2,-D2,D2-6,EAVE); flat(s,-W2+11,W2-11,-D2,-D2+11,EAVE)
    # Stage 5 fix: carport is documented post-and-beam (open), not a solid mass
    flat(s,W2-11,W2,D2-6,D2,3.4,mat='roof',inset=0.1)
    for uu,vv in ((W2-10.4,D2-0.5),(W2-0.6,D2-0.5),(W2-10.4,D2-5.5),(W2-0.6,D2-5.5)):
        s.column(uu,vv,0,3.25,0.22,mat='wall')
    pw(s,-W2+11,W2-11,D2-1.2,D2,0,3.9,sides='NS')  # patio wall
    # Stage 2: openings/features
    wins(s,sg(-W2+11,D2,W2-11,D2),[0.5],2.6,0.1,3.4,'arch')  # arched gate
    wins(s,sg(-W2,D2,-W2+11,D2),[0.28,0.72],2.3,0.9,3.2)  # large front windows (documented)
    wins(s,Rt,[0.16,0.38,0.62,0.86],2.1,0.9,3.2); wins(s,Lf,[0.18,0.42,0.66,0.88],2.0,0.9,3.2)
    wins(s,Bk,[0.14,0.32,0.5,0.68,0.86],2.0,0.9,3.2)
    wins(s,sg(-W2+11,-D2+11,W2-11,-D2+11),[0.25,0.5,0.75],2.2,0.9,3.3)  # courtyard windows
    # Stage 3: materials/refinement
    porch(s,-2,5,D2,D2+2.2,0.25,3.1,edge='N',posts=3)  # tile lean-to by gate
    porch(s,W2,W2+2.6,-D2+4,D2-8,0.25,3.5,edge='E',posts=6)  # west timber porch
    s.box(-W2+3.5,-W2+5.3,-2,0.2,EAVE-0.6,TOTAL+0.7,mat='wall')  # battered chimney
    vigas(s,sg(-W2+1,D2,-W2+10,D2),EAVE-0.15,9,mat='roof')  # wood vigas, not accent-black
    s.band(-W2,-W2+11,-D2,D2,EAVE-0.35,EAVE,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 5.2m: one story parapet + battered chimney, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
