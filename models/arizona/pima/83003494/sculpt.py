#!/usr/bin/env python3
"""University Heights Elementary School (83003494), 1201 N. Park Ave., Tucson.
Evidence: NPS Text Section 7 + Photos viewed. Mission Revival stuccoed-brick school 1917/21/30, interior courtyard framed by arcades on three sides, east elevation ten-arch arcade with red clay tile shed roof, curvilinear parapets with star ventilators and five arched niches at open end bays, west five-bay facade with central portico and stepped parapet, classroom triple-sash window groups high on north/south, tall chimney north, hexagonal courtyard fountain.
MATCH: score 39.3 dist 0.7m area 1772.9m2; footprint is merged solid incl. courtyard, modelled as U around open court; identity_held merged footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v,
modelled 46x49m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="83003494"; NAME="University Heights Elementary School"; GERS="6dcab0eb-1a21-4264-b88b-bf455c5c232b"
ANG=-90; EAVE=5.4; TOTAL=6.8; W=46; D=49; CU=0.09; CV=11.89
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.6, 0.3, 0.18, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-110.95738406,32.23771981)
FOOTPRINTS=[{'gersId': '6dcab0eb-1a21-4264-b88b-bf455c5c232b', 'version': 3, 'outline': [[-110.9574962, 32.2375905], [-110.9575245, 32.2375879], [-110.957523, 32.237506], [-110.9569896, 32.2375073], [-110.956991, 32.237932], [-110.957526, 32.237927], [-110.9575245, 32.2378539], [-110.9574977, 32.2378539], [-110.9574962, 32.2375905]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("01030000000200000009000000d542249e47bd5bc08fab915d691e40409a27d71448bd5bc07136c247691e4040bd8a8c0e48bd5bc0494dbb98661e40402da74e513fbd5bc0d707a3a3661e40403fe42d573fbd5bc00056478e741e404076c4211b48bd5bc0eeea5564741e40409a27d71448bd5bc0efdc20ff711e4040b2df6ea447bd5bc0efdc20ff711e4040d542249e47bd5bc08fab915d691e404007000000dd0e684444bd5bc01aec3ce0701e4040f75f426040bd5bc055a8c9e7701e40404442a55b40bd5bc0d0ae8c576a1e40402b22799d43bd5bc0be71ad516a1e404060c20d9d43bd5bc0d6fb32bd691e40402af1ca3f44bd5bc0ac7c85bb691e4040dd0e684444bd5bc01aec3ce0701e4040",-110.95738406,32.23771981)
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
    n=37  # stage-5: fine panelized curve, not stepped panels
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
    # Stage 1: footprint lock + massing (U around courtyard, east arcade)
    pw(s,-W2,W2,-D2,-D2+14,0,EAVE)                      # west main block
    pw(s,-W2,-W2+13,-D2+14,D2-6,0,EAVE)                 # south wing
    pw(s,W2-13,W2,-D2+14,D2-6,0,EAVE)                   # north wing
    pw(s,-W2,-W2+13,D2-6,D2,0,EAVE); pw(s,W2-13,W2,D2-6,D2,0,EAVE)  # east end bays
    flat(s,-W2,W2,-D2,-D2+14,EAVE); flat(s,-W2,-W2+13,-D2+14,D2,EAVE); flat(s,W2-13,W2,-D2+14,D2,EAVE)
    shed(s,-W2+11,W2-11,D2-6.5,D2+0.4,EAVE+0.7,EAVE-0.2,axis='v')  # arcade tile shed
    # Stage 2: openings/features
    wins(s,sg(-W2+12,D2,W2-12,D2),[i/9 for i in range(10)],1.9,0.4,4.3,'arch')  # ten arcade arches
    for uc in (-W2+6.5,W2-6.5):
        wins(s,sg(uc-5,D2,uc+5,D2),[0.14,0.32,0.5,0.68,0.86],1.15,1.2,3.9,'arch')  # niches
    for seg in (Lf,Rt):  # north/south classroom window groups
        wins(s,seg,[0.16,0.30,0.44,0.58,0.72,0.86],2.6,2.6,4.9)
        wins(s,seg,[0.20,0.42,0.64,0.86],1.5,0.5,1.9)
    wins(s,Bk,[0.14,0.28,0.72,0.86],2.8,2.4,4.9); wins(s,Bk,[0.5],2.2,0.3,3.4,'door')
    wins(s,sg(-W2+13,-D2+14,W2-13,-D2+14),[0.5],2.4,0.4,4.0,'arch')  # courtyard portico
    # Stage 3: materials/refinement
    for uc in (-W2+6.5,W2-6.5):
        mission(s,uc,D2,6.2,EAVE,TOTAL)
        s.win(sg(uc-1,D2+0.25,uc+1,D2+0.25),0.5,0.9,EAVE+0.35,EAVE+1.15,'disc')  # star vent
    mission(s,0,-D2,7,EAVE,EAVE+1.0)
    for uu in (-W2+12.6,W2-12.6): s.column(uu,D2-0.3,0,EAVE-0.2,0.24,mat='trim')
    s.chimney(W2-3,-D2+7,EAVE,TOTAL+2.6,1.1,mat='wall')
    s.cyl(0,4,1.5,0,0.9,mat='trim',seg=6)  # hexagonal courtyard fountain
    s.band(-W2,W2,-D2,-D2+14,4.95,5.4,mat='trim',off=0.08)
    # Stage 5 fix (identity/footprint cap is merged courtyard, unfixable here): smoother
    # curvilinear parapets above + denser evidenced classroom openings on outer walls
    for seg in (Lf,Rt): wins(s,seg,[0.23,0.37,0.51,0.65,0.79],1.6,2.6,4.9)
    wins(s,Bk,[0.21,0.79],1.8,0.5,1.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 6.8m: one story over basement north + parapets, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
