#!/usr/bin/env python3
"""Dodson--Esquivel House (92000252), 1004 W. Alameda St., Tucson.
Evidence: NPS Text Section 7 + Photos viewed. c.1921 Spanish Colonial Revival stuccoed brick house, parapet walls capped with red pressed-metal tile-like material, asymmetrical facade, U plan about rear patio, bedroom wing projecting south with partial hip pressed-metal roof, Moorish cast-concrete surround on Grande Ave living-room window on spiral columns, pent roof over Alameda front door, ornamental urns on parapets, pine casement windows.
MATCH: nearest 13.4m area 125.6m2 NW of point = NW corner Grande/Alameda as documented; score 26.6, assumptive nearest <=25m, identity_held. South neighbour rejected: wrong side of Alameda.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v,
modelled 13x11m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="92000252"; NAME="Dodson--Esquivel House"; GERS="2859e2d8-2170-4257-a895-2f266736a650"
ANG=-90; EAVE=4.3; TOTAL=5.4; W=13; D=11; CU=1.31; CV=-0.62
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.58, 0.28, 0.18, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-110.9890607,32.23159923)
FOOTPRINTS=[{'gersId': '2859e2d8-2170-4257-a895-2f266736a650', 'version': 2, 'outline': [[-110.9890495, 32.2316475], [-110.9891271, 32.2316435], [-110.9891185, 32.2315273], [-110.9890075, 32.2315331], [-110.9890141, 32.2316229], [-110.9890475, 32.2316211], [-110.9890495, 32.2316475]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("01030000000100000007000000022846964cbf5bc09f5912a0a61d40409785c0db4dbf5bc05d6a847ea61d40409757aeb74dbf5bc0cbd0c2afa21d4040ebff1ce64bbf5bc083386ae0a21d40401bb2cb014cbf5bc09940b6d1a51d404032ace28d4cbf5bc022c89cc2a51d4040022846964cbf5bc09f5912a0a61d4040",-110.9890607,32.23159923)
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
    # Stage 1: footprint lock + massing (U to rear patio west)
    pw(s,-W2,W2,-D2+3.4,D2,0,EAVE)
    pw(s,-W2,-W2+4.2,-D2,-D2+3.4,0,EAVE); pw(s,W2-4.2,W2,-D2,-D2+3.4,0,EAVE)
    flat(s,-W2,W2,-D2+3.4,D2,EAVE); flat(s,-W2,-W2+4.2,-D2,-D2+3.4,EAVE); flat(s,W2-4.2,W2,-D2,-D2+3.4,EAVE)
    pw(s,-W2,-W2+4.2,D2-4.6,D2,0,3.9)  # stage-5: south bedroom hip wing INSIDE footprint bbox
    hip(s,-W2,-W2+4.2,D2-4.6,D2,3.9,5.0,1.6)
    # Stage 2: openings/features
    wins(s,F,[0.52],2.3,1.1,3.5)  # Moorish-surround living window
    wins(s,F,[0.18,0.84],1.2,1.2,3.1)
    wins(s,Rt,[0.35,0.7],1.2,1.2,3.1)
    wins(s,sg(-W2,-D2+3.4,-W2,D2),[0.5],1.15,0.12,2.7,'door')  # Alameda door, south wall
    wins(s,Bk,[0.25,0.75],1.15,1.2,3.0)
    # Stage 3: materials/refinement
    # Stage 5 fix: Moorish surround as an open FRAME (pilasters+lintel+sill), window
    # legible in front plane, spiral columns flanking -- no solid box over the opening
    for uu in (-1.35,1.87): s.box(uu-0.28,uu+0.28,D2,D2+0.30,0.85,3.85,mat='trim')
    s.box(-1.63,2.15,D2,D2+0.30,3.55,3.9,mat='trim'); s.box(-1.63,2.15,D2,D2+0.30,0.8,1.05,mat='trim')
    wins(s,sg(-W2,D2+0.12,W2,D2+0.12),[0.52],2.3,1.1,3.5)
    for uu in (-1.35,1.87): s.column(uu,D2+0.48,0.4,3.7,0.14,mat='trim')
    mission(s,0.26,D2,1.9,EAVE,EAVE+0.95,thick=0.45)  # ornate central parapet crest (photo)
    pw(s,-2.3,2.3,-D2,-D2+0.35,0,1.1,sides='NS')  # rear patio wall closing the U
    wins(s,sg(-2.3,-D2,2.3,-D2),[0.5],1.1,0.1,1.05,'arch')  # patio gate
    shed(s,-W2-0.25,-W2+0.25,-1.4,1.4,3.25,3.0,axis='u')  # pent roof over door
    for uu,vv in ((-W2+0.4,D2-0.4),(W2-0.4,D2-0.4),(W2-0.4,-D2+0.4)):
        s.cyl(uu,vv,0.34,EAVE,EAVE+0.62,mat='trim',seg=8)  # parapet urns
    s.band(-W2,W2,-D2+3.4,D2,EAVE-0.32,EAVE,mat='roof',off=0.09)  # red metal parapet cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 5.4m: one tall story + parapet/hip wing, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
