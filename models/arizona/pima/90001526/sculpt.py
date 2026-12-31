#!/usr/bin/env python3
"""Men's Gymnasium, University of Arizona (90001526), E. Fourth St., University of Arizona campus, Tucson.
Evidence: NPS Text Section 7 + Photos viewed. 1926 Bear Down Gymnasium, two-story red brick Classical Revival, 120x232ft (front 143ft), segmental arched/vaulted roof behind curved north/south parapets, shoulder stair masses, 7ft concrete podium, 17ft-wide recessed entrance arch rising 24ft with cast-concrete surround and wide steps, grouped multi-pane steel windows in two tiers, corbeled entablature with diamond metopes, GYMNASIUM panel in parapet curve (blank panel modelled).
MATCH: score 90.0 point-in-footprint area 2590.5m2 named Bear Down Gymnasium; bbox 44x68m matches documented front/depth.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front +v,
modelled 43.6x67m. No procedural generator; explicit dimensions/features from evidence."""
import math, sys
from pathlib import Path
REF="90001526"; NAME="Men's Gymnasium, University of Arizona"; GERS="151c3951-4619-4672-a879-b17aa13c588a"
ANG=0; EAVE=11.0; TOTAL=14.6; W=43.6; D=67; CU=-0.1; CV=-0.62
WALL=[0.55, 0.27, 0.2, 1]; ROOF=[0.42, 0.42, 0.4, 1]; ACCENT=[0.08, 0.11, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-110.95010422,32.23115113)
FOOTPRINTS=[{'gersId': '151c3951-4619-4672-a879-b17aa13c588a', 'version': 4, 'outline': [[-110.9502999, 32.2314506], [-110.9503405, 32.2314504], [-110.9503401, 32.2313811], [-110.9502994, 32.2313812], [-110.9502996, 32.2311713], [-110.9502996, 32.231143], [-110.9502992, 32.2311151], [-110.9502965, 32.2309118], [-110.9502964, 32.2309036], [-110.9503239, 32.2309035], [-110.9503339, 32.2309035], [-110.9503335, 32.2308385], [-110.950296, 32.2308387], [-110.9501848, 32.2308392], [-110.9499069, 32.2308405], [-110.9498703, 32.2308406], [-110.9498707, 32.2309048], [-110.9499073, 32.2309047], [-110.9499076, 32.2309549], [-110.9499078, 32.2309797], [-110.9499081, 32.2310271], [-110.9499103, 32.2313825], [-110.9498701, 32.2313827], [-110.9498703, 32.2314038], [-110.9498704, 32.231422], [-110.9498706, 32.2314526], [-110.9499108, 32.2314524], [-110.950048, 32.2314516], [-110.950107, 32.2314513], [-110.9501472, 32.2314512], [-110.9502999, 32.2314506]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P, Builder as _Builder
_orig_poly=_Builder.poly
def _boosted_poly(self,a,b,t,width,outline,mat,off=0.07):
    return _orig_poly(self,a,b,t,width,outline,mat,off*2.4+0.05)  # painter-sort: openings clear of wall panels
_Builder.poly=_boosted_poly
PTS=footprint_from_wkb("0103000000010000001f00000018f9abb6d1bc5bc0ded15a2ca01d40401de4f560d2bc5bc0b452ad2aa01d4040f464485fd2bc5bc0cdb458e59d1d4040241a93b4d1bc5bc062742fe69d1d4040b8d969b5d1bc5bc00ca36a05971d4040b8d969b5d1bc5bc084d90418961d40408f5abcb3d1bc5bc04e0efa2d951d4040354069a8d1bc5bc058a192848e1d40406be0fda7d1bc5bc0ab43c93f8e1d4040dcc6551bd2bc5bc01684f23e8e1d4040ee314745d2bc5bc01684f23e8e1d4040c4b29943d2bc5bc02f14b01d8c1d4040416150a6d1bc5bc059935d1f8c1d4040014ae8d3cfbc5bc041518f238c1d4040aa6f4f46cbbc5bc0d00b772e8c1d4040457cccaccabc5bc065cb4d2f8c1d40406ffb79aecabc5bc0a53eda498e1d4040d4eefc47cbbc5bc0117f03498e1d4040330e3f49cbbc5bc0ec2c1fee8f1d4040c8cd154acbbc5bc01bc528be901d404027ed574bcbbc5bc0af7ec74b921d40408c289254cbbc5bc0f12e17f19d1d4040b0bcf5abcabc5bc01aaec4f29d1d4040457cccaccabc5bc0c795c4a39e1d40400fdc37adcabc5bc097c9703c9f1d4040a49b0eaecabc5bc07ec9213da01d40408007ab56cbbc5bc0554a743ba01d404055682096cdbc5bc0ae4dbe34a01d4040d82c978dcebc5bc0f00e3a32a01d4040b4983336cfbc5bc05b4f6331a01d404018f9abb6d1bc5bc0ded15a2ca01d4040",-110.95010422,32.23115113)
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
    n=61  # stage-5: fine panelized arc (smooth curve), not stepped mission panels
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
    s.box(-W2-0.4,W2+0.4,-D2-0.4,D2+0.4,0,2.1,mat='trim')  # concrete podium
    pw(s,-W2,W2,-D2,D2,2.1,EAVE)
    for uu in (-W2+3.4,W2-3.4): pw(s,uu-3.4,uu+3.4,D2-7,D2+0.6,2.1,EAVE+0.5)  # shoulder masses
    for i in range(15):  # segmental vault, panelized strips
        a=-W2+W*i/15; b=-W2+W*(i+1)/15
        ha=EAVE+(TOTAL-EAVE)*(1-(2*(i+0.5)/15-1)**2)**0.55
        _quad(s,[(a,-D2+1,ha),(b,-D2+1,ha),(b,D2-1,ha),(a,D2-1,ha)],'roof')
    # Stage 2: openings/features
    # Stage 5 fix: entrance arch at full documented 17x24 ft (5.2x7.3 m), on a plane
    # proud of the wall with cast-concrete pilasters so it reads full-size, not obscured
    AF=sg(-W2,D2+0.18,W2,D2+0.18)
    wins(s,AF,[0.5],5.2,2.1,9.4,'arch')  # great entrance arch
    wins(s,AF,[0.5],4.4,2.1,5.6,'door')
    for uu in (-3.05,3.05): s.box(uu-0.4,uu+0.4,D2,D2+0.5,2.1,9.0,mat='trim')
    for t in (0.13,0.25,0.75,0.87):
        wins(s,F,[t],2.5,3.4,6.2); wins(s,F,[t],2.5,7.4,10.2)
    for seg in (Lf,Rt):
        for t in (0.10,0.22,0.34,0.46,0.58,0.70,0.82,0.93):
            wins(s,seg,[t],2.7,3.4,6.2); wins(s,seg,[t],2.7,7.4,10.2)
        wins(s,seg,[0.5],1.9,0.3,2.1,'door')
    for t in (0.18,0.36,0.64,0.82): wins(s,Bk,[t],2.5,3.4,6.2); wins(s,Bk,[t],2.5,7.4,10.2)
    wins(s,F,[0.30,0.38,0.62,0.70],1.3,0.55,1.75)  # podium windows
    # Stage 3: materials/refinement
    mission(s,0,D2+0.35,W2-6.8,EAVE-0.6,TOTAL-0.4,thick=0.55)  # curved front parapet
    mission(s,0,-D2-0.35,W2-6.8,EAVE-0.6,TOTAL-0.4,thick=0.55)
    s.box(-4.5,4.5,D2+0.64,D2+0.80,TOTAL-2.3,TOTAL-1.5,mat='trim')  # blank GYMNASIUM panel, proud of smooth parapet
    s.band(-W2,W2,-D2,D2,6.55,7.05,mat='trim',off=0.10)
    s.band(-W2,W2,-D2,D2,10.45,11.0,mat='trim',off=0.12)
    s.steps(F,0.5,w=5.6,top=2.1,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.6m: podium + two tiers + vault, documented arch 7.3m, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
