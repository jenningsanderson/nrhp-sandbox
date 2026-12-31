#!/usr/bin/env python3
"""Arizona Inn (88000240), 2200 E. Elm St., Tucson.
Evidence: NPS Text Section 7 + Photos viewed. Arizona Inn 1930-31 Spanish Colonial Revival complex, 20 contributing buildings; modelled Main Building (H): rectangular, narrow north face on E Elm, six shuttered windows, large formal recessed entrance, projecting lounge bay, irregular parapet roofline, second story set back over entrance, tile shed/gable roofs to east garden, bright pink stucco with bright blue shutters/trim throughout complex.
MATCH: score 35.8 dist 4.2m but area 4305.8m2 is merged whole complex (144x91m); Main Building modelled at documented north/Elm position shrunk within merged footprint; identity_held merged complex, other 19 buildings excluded.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front +v,
modelled 16x34m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="88000240"; NAME="Arizona Inn"; GERS="ede3345a-c48c-488b-9d0a-1813f56ae834"
ANG=0; EAVE=7.0; TOTAL=8.8; W=16; D=34; CU=-19.67; CV=31.83
WALL=[0.85, 0.55, 0.52, 1]; ROOF=[0.56, 0.3, 0.18, 1]; ACCENT=[0.07, 0.16, 0.36, 1]; TEXTURE="stucco"
ANCHOR=(-110.9391797,32.24213884)
FOOTPRINTS=[{'gersId': 'ede3345a-c48c-488b-9d0a-1813f56ae834', 'version': 3, 'outline': [[-110.9383448, 32.242147], [-110.938414, 32.2421467], [-110.9384141, 32.2421503], [-110.9384572, 32.2421501], [-110.9384573, 32.2421667], [-110.9386138, 32.242166], [-110.9386133, 32.2420892], [-110.9384499, 32.24209], [-110.9384498, 32.2420811], [-110.9384141, 32.2420812], [-110.9383957, 32.2420632], [-110.9383956, 32.2420412], [-110.9383737, 32.2420413], [-110.9383731, 32.2419175], [-110.9387219, 32.2419163], [-110.938722, 32.2419466], [-110.9389402, 32.2419458], [-110.9389399, 32.2418898], [-110.9389803, 32.2418896], [-110.9391307, 32.2418891], [-110.9391441, 32.241889], [-110.9391442, 32.2419133], [-110.9392467, 32.2419129], [-110.9392468, 32.2419187], [-110.9392684, 32.2419186], [-110.9393764, 32.2419181], [-110.9393768, 32.2419819], [-110.9393772, 32.2420396], [-110.9393289, 32.2420398], [-110.9392997, 32.24204], [-110.9392997, 32.2420371], [-110.9392716, 32.2420372], [-110.9392602, 32.2420481], [-110.9392468, 32.2420608], [-110.9392465, 32.2420817], [-110.9392141, 32.2420814], [-110.9392135, 32.2421297], [-110.9391972, 32.2421296], [-110.9391966, 32.2421776], [-110.9392019, 32.2421776], [-110.9392014, 32.2422153], [-110.9392219, 32.2422335], [-110.9392573, 32.2422332], [-110.9392585, 32.2423468], [-110.9392586, 32.2423846], [-110.9392586, 32.2424679], [-110.9392585, 32.2424781], [-110.9392781, 32.2424983], [-110.9393371, 32.2424978], [-110.9393373, 32.2425107], [-110.9393374, 32.2425211], [-110.9392509, 32.2425219], [-110.9392515, 32.242567], [-110.9392791, 32.2425667], [-110.9392798, 32.242619], [-110.9394998, 32.242617], [-110.9394994, 32.2425923], [-110.9395243, 32.2425921], [-110.9397637, 32.2425899], [-110.9397632, 32.2425521], [-110.9397873, 32.2425519], [-110.9397869, 32.242525], [-110.9398355, 32.2425245], [-110.9398352, 32.2425025], [-110.9398347, 32.2424669], [-110.9398416, 32.2424669], [-110.9398401, 32.2423467], [-110.9398329, 32.2423468], [-110.9398322, 32.2422962], [-110.9398264, 32.2422962], [-110.9398262, 32.242283], [-110.9397995, 32.2422619], [-110.9397399, 32.242262], [-110.93974, 32.2422967], [-110.939681, 32.2422968], [-110.939681, 32.2422875], [-110.9396966, 32.2422875], [-110.9396964, 32.242217], [-110.9396905, 32.242217], [-110.9396902, 32.2421451], [-110.939578, 32.2421454], [-110.9395781, 32.2421591], [-110.9395351, 32.2421592], [-110.9395341, 32.2418873], [-110.9394682, 32.2418875], [-110.9394681, 32.2418645], [-110.93936, 32.2418648], [-110.93936, 32.2418469], [-110.9392411, 32.2418473], [-110.9392409, 32.2418126], [-110.9391296, 32.2418129], [-110.9391107, 32.241813], [-110.9391107, 32.2418262], [-110.9389637, 32.2418267], [-110.9389397, 32.2418268], [-110.9389397, 32.24183], [-110.9388565, 32.2418303], [-110.9388564, 32.2418083], [-110.9387339, 32.2418088], [-110.9387341, 32.2418527], [-110.9385936, 32.2418533], [-110.9385936, 32.24185], [-110.9384903, 32.2418505], [-110.93849, 32.2417998], [-110.9383033, 32.2418007], [-110.9383052, 32.2420833], [-110.9383444, 32.2420831], [-110.9383448, 32.242147]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000030000006c000000c91759d70dbc5bc08ae942acfe1e4040f20698f90ebc5bc0cbaabea9fe1e4040bd6603fa0ebc5bc0b99bf1c7fe1e404087acc9ae0fbc5bc0901c44c6fe1e4040510c35af0fbc5bc012578451ff1e4040c1a49d3f12bc5bc0001aa54bff1e4040cdc5843d12bc5bc07f5b66c7fc1e4040ce5b2b900fbc5bc025581ccefc1e404004fcbf8f0fbc5bc067bd7383fc1e4040bd6603fa0ebc5bc0fc7c4a84fc1e4040408dd6ac0ebc5bc055c84bedfb1e4040762d6bac0ebc5bc06e24bf34fb1e40404c3b90500ebc5bc002e49535fb1e40408efc0b4e0ebc5bc0406a1327f71e40407f22050514bc5bc0466f021df71e40404982700514bc5bc06f302f1bf81e404095f9a29817bc5bc0c9337914f81e404035da609717bc5bc0351eb63ef61e4040a605d44018bc5bc00b9f083df61e4040dbcaa6b71abc5bc023e1d638f61e4040ceeedaef1abc5bc08e210038f61e4040994e46f01abc5bc0d5fbd703f71e40400fd8309e1cbc5bc082fd7c00f71e4040da379c9e1cbc5bc03a652431f71e4040a40a35f91cbc5bc0a5a54d30f71e4040972831be1ebc5bc0bde71b2cf71e4040c1a7debf1ebc5bc0aa5c4d43f91e4040ea268cc11ebc5bc0202b5327fb1e4040036cf6f61dbc5bc04aaa0029fb1e404021297d7c1dbc5bc07429ae2afb1e404021297d7c1dbc5bc097755a12fb1e4040f103a1061dbc5bc02c353113fb1e4040ce5bd0d61cbc5bc08bc7a06efb1e4040da379c9e1cbc5bc061d229d9fb1e40407a185a9d1cbc5bc0e43a7c88fc1e40404bdc74151cbc5bc025fcf785fc1e40408c9df0121cbc5bc0f571231bfe1e4040aa9f92ce1bbc5bc060b24c1afe1e4040ec600ecc1bbc5bc071e9f3acff1e4040d43549e21bbc5bc071e9f3acff1e4040e05630e01bbc5bc0a00b34e9001f4040f80b2c361cbc5bc0703fe081011f4040df81a6ca1cbc5bc0b2005c7f011f40405cffaecf1cbc5bc027254e38051f4040275f1ad01cbc5bc0eb066575061f4040275f1ad01cbc5bc0376a2a30091f40405cffaecf1cbc5bc084bfba85091f40405656e4211dbc5bc0f5ea2d2f0a1f4040d91a5b191ebc5bc00d2dfc2a0a1f40406eda311a1ebc5bc00cb732970a1f4040383a9d1a1ebc5bc0838b70ee0a1f4040458fceaf1cbc5bc02a8826f50a1f404003ce52b21cbc5bc05f0b7a6f0c1f40403e1416261dbc5bc0a0ccf56c0c1f4040c7b205291dbc5bc0b131af230e1f40404ee6c4c320bc5bc0113ae8120e1f4040256717c220bc5bc07661b5430d1f40400793872a21bc5bc04de207420d1f4040f35da51625bc5bc0826b932f0d1f4040ff7e8c1425bc5bc0be897cf20b1f40408eaca17925bc5bc0950acff00b1f4040642df47725bc5bc030bb270f0b1f4040ab07cc4326bc5bc048fdf50a0b1f40404ce8894226bc5bc0605969520a1f40405809714026bc5bc066eec627091f4040e6da615d26bc5bc066eec627091f40400a3e175726bc5bc092657737051f40401c4de43826bc5bc027254e38051f404093aef43526bc5bc0f878d78f031f4040b7faa01d26bc5bc0f878d78f031f4040223bca1c26bc5bc03ab01c21031f40400553cdac25bc5bc08ec81c70021f4040c44fd2b224bc5bc02288f370021f40408eaf3db324bc5bc0e0360994031f40400bebc6bb23bc5bc075f6df94031f40400bebc6bb23bc5bc0645ddc46031f4040654a35fd23bc5bc0645ddc46031f4040d08a5efc23bc5bc082c476f7001f404029779fe323bc5bc082c476f7001f4040ca575de223bc5bc07eb1529cfe1e4040a182c30b22bc5bc03cf0d69efe1e40406ce22e0c22bc5bc0e376c311ff1e40406cfcd35721bc5bc078369a12ff1e4040843ea25321bc5bc0ac68bd29f61e404072a83a3f20bc5bc0d5e76a2bf61e4040a848cf3e20bc5bc01dc87a6af51e4040eaca67791ebc5bc0dc06ff6cf51e4040eaca67791ebc5bc0ca11d7d6f41e4040c8e3b3861cbc5bc01e1032daf41e40403324dd851cbc5bc060611cb7f31e404028ad09b31abc5bc01ea0a0b9f31e4040b7f4c3631abc5bc0b35f77baf31e4040b7f4c3631abc5bc071283229f41e404065e833fb17bc5bc059e6632df41e4040a11a8a9617bc5bc0eea53a2ef41e4040a11a8a9617bc5bc089981249f41e4040c5c8923916bc5bc047d7964bf41e4040fb68273916bc5bc060330a93f31e404061095a3714bc5bc048f13b97f31e4040f6c8303814bc5bc083797e07f51e4040090fe4ea11bc5bc000f7860cf51e4040090fe4ea11bc5bc0d044d8f0f41e40403f879e3910bc5bc0b8020af5f41e4040e0675c3810bc5bc0f596bc4bf31e4040a6ce48290dbc5bc030534953f31e4040acea40310dbc5bc03134e895fc1e4040a098abd50dbc5bc008b53a94fc1e4040c91759d70dbc5bc08ae942acfe1e404009000000d39fa28f1ebc5bc0eff66a91fe1e4040a831c62c20bc5bc09cf80f8efe1e40403df19c2d20bc5bc065b1039dff1e404043c879ff1fbc5bc065b1039dff1e40400d28e5ff1fbc5bc0acb9ed8c001f40400e7338a91ebc5bc000b84890001f404079b361a81ebc5bc0067bb889ff1e40409dff0d901ebc5bc0067bb889ff1e4040d39fa28f1ebc5bc0eff66a91fe1e404007000000f5c8d57e21bc5bc0f7fcd588051f4040e84592c522bc5bc0f7fcd588051f40401ee626c522bc5bc061bbc50d091f404019a2540c21bc5bc0ccfbee0c091f4040e301c00c21bc5bc02de285be051f4040f5c8d57e21bc5bc0c2a15cbf051f4040f5c8d57e21bc5bc0f7fcd588051f4040",-110.9391797,32.24213884)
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
    # Stage 1: footprint lock + massing (Main Building, narrow north front)
    pw(s,-W2,W2,-D2,D2,0,4.2)
    pw(s,-W2,W2,D2-15,D2,4.2,EAVE)          # two-story north portion
    pw(s,-5,5,D2-9,D2-2,EAVE,EAVE+1.6)      # setback story over entrance
    flat(s,-W2,W2,-D2,D2-15,4.2); flat(s,-W2,W2,D2-15,D2,EAVE); flat(s,-5,5,D2-9,D2-2,EAVE+1.6)
    pw(s,W2,W2+3.2,-4,8,0,4.6)              # projecting lounge bay east
    shed(s,W2-0.2,W2+3.6,-4.4,8.4,5.3,4.6,axis='u')
    # Stage 2: openings/features
    wins(s,F,[0.14,0.30,0.70,0.86],1.15,1.3,3.1); wins(s,F,[0.42,0.58],1.15,1.3,3.1)
    wins(s,F,[0.5],2.0,0.2,3.5,'door')
    wins(s,sg(-W2,D2,W2,D2),[0.22,0.78],1.2,5.0,6.6)
    wins(s,Rt,[0.16,0.30,0.44,0.72,0.86],1.25,1.2,3.2); wins(s,Lf,[0.2,0.4,0.6,0.82],1.2,1.2,3.1)
    wins(s,Bk,[0.25,0.5,0.75],1.4,1.1,3.2)
    # Stage 3: materials/refinement
    for uu in (-5.8,-3.2,3.2,5.8):  # blue shutters
        s.box(uu-0.85,uu-0.55,D2,D2+0.14,1.25,3.15,mat='accent'); s.box(uu+0.55,uu+0.85,D2,D2+0.14,1.25,3.15,mat='accent')
    gable(s,-W2,W2,-D2,-D2+13,4.2,6.0,axis='v')  # dining tile gable to garden
    # Stage 5 fix: formal RECESSED entrance with projecting moulding frame (Section 7),
    # not an applied porch; undocumented blue sign band removed (blue = shutters/awnings only)
    for uu in (-1.7,1.7): s.box(uu-0.32,uu+0.32,D2,D2+0.55,0.4,4.3,mat='trim')
    s.box(-2.05,2.05,D2,D2+0.55,3.95,4.35,mat='trim')  # entrance lintel/moulding
    s.box(-3.2,3.2,D2,D2+1.1,0,0.4,mat='trim')  # entrance landing
    for uu in (-5.8,-3.2,3.2,5.8): shed(s,uu-0.85,uu+0.85,D2,D2+0.85,3.35,3.12,axis='v',mat='accent')  # documented blue awnings
    wins(s,sg(-5,D2-2,5,D2-2),[0.28,0.5,0.72],1.15,7.35,8.35)  # setback story windows
    wins(s,sg(W2+3.2,-4,W2+3.2,8),[0.3,0.55,0.8],1.6,1.2,3.4)  # lounge bay windows
    s.chimney(-W2+1.6,D2-12,EAVE,TOTAL+0.6,0.95,mat='wall')
    s.steps(F,0.5,w=4.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 8.8m: two-story main block + setback upper story, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
