#!/usr/bin/env python3
"""USDA Tucson Plant Materials Center (97000592), 3241 N. Romero Rd., Tucson.
Evidence: NPS Text Section 7 + Photos viewed. USDA Tucson Plant Materials Center Administration Building 1935, Pueblo Revival stuccoed adobe, U plan 70x75ft ells 20ft wide around rear courtyard, flat roof low parapet false vigas 3ft o.c., east front symmetrical three bays central stepped parapet, entrance courtyard low wall, steel casement windows 3x5ft pairs, central door with arbor; General Utility Building SW excluded.
MATCH: REJECTED point-in 252.9m2 (12.6x21m = General Utility dims SW); chosen east candidate area 306.6m2 bbox 22.8x20.8m = documented 70x75ft Administration Building NE of utility; identity_held reassignment by size/position, score 24.3 dist 15.7m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v,
modelled 21.3x22.8m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="97000592"; NAME="USDA Tucson Plant Materials Center"; GERS="d8f277d0-4996-495b-8a55-4f54a5d261dc"
ANG=-90; EAVE=4.1; TOTAL=4.9; W=21.3; D=22.8; CU=-0.51; CV=1.48
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.74, 0.7, 0.62, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-111.00399433,32.26630311)
FOOTPRINTS=[{'gersId': 'd8f277d0-4996-495b-8a55-4f54a5d261dc', 'version': 2, 'outline': [[-111.0038576, 32.2664018], [-111.0041, 32.2664014], [-111.0040999, 32.266344], [-111.0039268, 32.2663442], [-111.0039267, 32.266253], [-111.0040932, 32.2662528], [-111.0040931, 32.2662137], [-111.0038573, 32.266214], [-111.0038576, 32.2664018]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("01030000000100000009000000d475f2333fc05bc03a4c457419224040787aa52c43c05bc0e74dea7019224040ae1a3a2c43c05bc02fbe688f17224040fd64315640c05bc0593d1691172240403205c65540c05bc01fbb0b9414224040b408201043c05bc0f53b5e9214224040eaa8b40f43c05bc0a39f5f4a132240407556b0323fc05bc061dee34c13224040d475f2333fc05bc03a4c457419224040",-111.00399433,32.26630311)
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
    # Stage 1: footprint lock + massing (U, courtyard west)
    pw(s,-W2,W2,D2-6.1,D2,0,EAVE)                 # east main block
    pw(s,-W2,-W2+6.1,-D2,D2-6.1,0,EAVE)          # south wing
    pw(s,W2-6.1,W2,-D2,D2-6.1,0,EAVE)            # north wing
    flat(s,-W2,W2,D2-6.1,D2,EAVE); flat(s,-W2,-W2+6.1,-D2,D2-6.1,EAVE); flat(s,W2-6.1,W2,-D2,D2-6.1,EAVE)
    pw(s,-W2+6.1,W2-6.1,-D2,-D2+0.7,0,1.5,sides='NS')  # courtyard west wall
    # Stage 2: openings/features
    wins(s,F,[0.14,0.30,0.70,0.86],0.95,1.15,2.95); wins(s,F,[0.42,0.58],0.95,1.15,2.95)
    wins(s,F,[0.5],1.25,0.15,2.75,'door')
    for seg in (Lf,Rt): wins(s,seg,[0.22,0.44,0.66,0.88],0.95,1.15,2.95)
    wins(s,sg(-W2+6.1,D2-6.1,W2-6.1,D2-6.1),[0.5],1.2,0.15,2.7,'door')
    wins(s,Bk,[0.16,0.84],1.1,0.15,2.6,'door')
    # Stage 3: materials/refinement
    for i,hh in enumerate((EAVE,EAVE+0.45,EAVE+0.8)):  # stepped central parapet
        ww=7.5-i*2.2; s.box(-ww/2,ww/2,D2-0.35,D2+0.05,hh,hh+0.42,mat='wall')
    vigas(s,F,EAVE-0.28,15,mat='roof'); vigas(s,Lf,EAVE-0.28,15,mat='roof'); vigas(s,Rt,EAVE-0.28,15,mat='roof')  # stage-5: wood-tone false vigas, not accent-black
    porch(s,-2.2,2.2,D2,D2+2.0,0.15,3.15,edge='N',mat='roof',posts=3)  # entrance arbor, wood tone
    for uu in (-0.95,0.95): s.box(uu-0.18,uu+0.18,D2,D2+0.28,0.1,3.0,mat='trim')  # symmetrical entrance surround
    s.box(-1.15,1.15,D2,D2+0.28,2.85,3.08,mat='trim')
    wins(s,Bk,[0.38,0.62],1.1,1.15,2.95)  # rear wing windows between doors
    pw(s,-3.7,3.7,D2+1.8,D2+2.3,0,1.05,sides='NS')  # entrance courtyard wall
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 4.9m: one story 10ft ceilings + parapet.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
