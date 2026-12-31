#!/usr/bin/env python3
"""McConnell-McGuire Building (78001076), Main and 1st Sts., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Three-story stone building, cast-iron ornament; facade three bays demarcated by iron pilasters, each bay three pairs of double-hung sash in upper stories, third-story round iron arches with keystones (modelled as plain flat sash), lion-head/bust tympanums, galvanized-iron cornice and stone parapet, left side first-story semicircular stained-glass windows and side entry at rear, first story altered with covered columns/mezzanine, original parapet pediment gone. Photo: front view from northwest, long north facade and shorter west side with fire escape.
MATCH: Nearest footprint 36.0x24.4m at Main/1st corner matches photo proportions (long 3-bay facade, shorter side); no competing candidate of this size. Candidate 8fa8df70-886e-4e7e-9526-095fb7a3d037 v1 score38.2 dist1.8m area872.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-117.0010014, 46.73348315], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Plain roof-material cap behind a stone parapet with trim coping, galvanized cornice band with brackets, third-story round arches with keystones and lion-head tympanum discs, cast-iron pilasters with capitals, taller paired sash and arched side stained glass; undocumented chimney removed. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements. Stage-6 fix (re-judge 3.20): cast-iron pilasters rebuilt in proud trim with capitals/bases on all faces, lion-head medallions as proud trim blocks on dark arches, cornice prouder with dentil course, wider paired sash and denser side/rear rhythm."""
import math, sys
from pathlib import Path
REF="78001076"; NAME="McConnell-McGuire Building"; GERS="8fa8df70-886e-4e7e-9526-095fb7a3d037"
ANG=0; EAVE=12.6; TOTAL=13.4
WALL=[0.74, 0.65, 0.52, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-117.0010014,46.73348315)
FOOTPRINTS=[{'gersId': '8fa8df70-886e-4e7e-9526-095fb7a3d037', 'version': 1, 'outline': [[-117.0007662, 46.7335934], [-117.0012374, 46.7335926], [-117.0012365, 46.7333729], [-117.0007655, 46.7333737], [-117.0007662, 46.7335934]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000004dfcac8d0c405dc0ddc77663e65d47400d22084614405dc037cbc05ce65d4740f0c3414214405dc0e7a2c629df5d4740c45dbd8a0c405dc08e9f7c30df5d47404dfcac8d0c405dc0ddc77663e65d4740",-117.0010014,46.73348315)
T,_th=uv_transform(ANG)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(p[0] for p in _uv); U1=max(p[0] for p in _uv); V0=min(p[1] for p in _uv); V1=max(p[1] for p in _uv)

# Stage-5 helpers: panelized large quads, openings offset proud of the wall
# plane (Builder.poly offsets), centre() so outward offsets/normals are
# computed from the modelled block, not the merged-footprint centroid.
def centre(s,u,v): s.B.c=s.T(u,v)
def win_u(s,v,fs,w,h0,h1,a=None,b=None,kind='rect'):
    a=U0 if a is None else a; b=U1 if b is None else b
    for f in fs: s.win(((a,v),(b,v)),f,w,h0,h1,kind)
def win_v(s,u,fs,w,h0,h1,a=None,b=None,kind='rect'):
    a=V0 if a is None else a; b=V1 if b is None else b
    for f in fs: s.win(((u,a),(u,b)),f,w,h0,h1,kind)
def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    centre(s,(u0+u1)/2,(v0+v1)/2)
    edges=[]
    if 'N' in sides: edges.append(((u0,v1),(u1,v1)))
    if 'S' in sides: edges.append(((u1,v0),(u0,v0)))
    if 'E' in sides: edges.append(((u1,v0),(u1,v1)))
    if 'W' in sides: edges.append(((u0,v1),(u0,v0)))
    m=max(1,math.ceil(abs(h1-h0)/2.6))
    for p,q in edges:
        n=max(1,math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/2.6))
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n)
            b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
            for j in range(m):
                s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
def pcap(s,u0,u1,v0,v1,h,mat='roof'):
    nu=max(1,math.ceil(abs(u1-u0)/2.6)); nv=max(1,math.ceil(abs(v1-v0)/2.6))
    for i in range(nu):
        for j in range(nv):
            a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
            c=v0+(v1-v0)*j/nv; d=v0+(v1-v0)*(j+1)/nv
            s.B.roof_quad(mat,(s.T(a,c),h),(s.T(b,c),h),(s.T(b,d),h),(s.T(a,d),h))
def flat_roof(s,u0,u1,v0,v1,h,par=0.55,pmat='wall'):
    # plain roof-material cap (never wall texture) behind a real parapet
    pcap(s,u0+0.05,u1-0.05,v0+0.05,v1-0.05,h,'roof')
    pwalls(s,u0,u1,v0,v1,h,h+par,mat=pmat)
    centre(s,(u0+u1)/2,(v0+v1)/2)
    s.band(u0,u1,v0,v1,h+par-0.13,h+par,mat='trim',off=0.10)
def _slope(s,p,q,r,t,mat):
    # panelized roof quad p,q eave -> r,t upper (uv,h tuples)
    n=max(1,math.ceil(math.dist(p[:2],q[:2])/2.4))
    for i in range(n):
        def mix(A,B,f): return (A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f,A[2]+(B[2]-A[2])*f)
        a,b,c,d=mix(p,q,i/n),mix(q,p,1-(i+1)/n),mix(t,r,1-(i+1)/n),mix(r,t,i/n)
        s.B.roof_quad(mat,(s.T(a[0],a[1]),a[2]),(s.T(b[0],b[1]),b[2]),
                      (s.T(c[0],c[1]),c[2]),(s.T(d[0],d[1]),d[2]))
def _gtri(s,p,q,r,mat):
    c=((p[0]+q[0]+r[0])/3,(p[1]+q[1]+r[1])/3,(p[2]+q[2]+r[2])/3)
    for a,b in [(p,q),(q,r),(r,p)]:
        s.B.g.triangle(mat,P(s.T(c[0],c[1]),c[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]))
def pgable(s,u0,u1,v0,v1,eave,ridge,axis='u',over=0.35,mat='roof',gmat='wall'):
    if axis=='u':
        vm=(v0+v1)/2
        _slope(s,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge),mat)
        _slope(s,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge),mat)
        _gtri(s,(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge),gmat)
        _gtri(s,(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge),gmat)
    else:
        um=(u0+u1)/2
        _slope(s,(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v0-over,ridge),(um,v1+over,ridge),mat)
        _slope(s,(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v1+over,ridge),(um,v0-over,ridge),mat)
        _gtri(s,(u0,v0,eave),(u1,v0,eave),(um,v0,ridge),gmat)
        _gtri(s,(u1,v1,eave),(u0,v1,eave),(um,v1,ridge),gmat)
def phip(s,u0,u1,v0,v1,eave,top,inset,over=0.3,mat='roof'):
    u0,u1,v0,v1=u0-over,u1+over,v0-over,v1+over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset
        _slope(s,(u0,v0,eave),(u1,v0,eave),(a,vm,top),(b,vm,top),mat)
        _slope(s,(u1,v1,eave),(u0,v1,eave),(b,vm,top),(a,vm,top),mat)
        _gtri(s,(u1,v0,eave),(u1,v1,eave),(b,vm,top),mat)
        _gtri(s,(u0,v1,eave),(u0,v0,eave),(a,vm,top),mat)
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset
        _slope(s,(u1,v0,eave),(u1,v1,eave),(um,a,top),(um,b,top),mat)
        _slope(s,(u0,v1,eave),(u0,v0,eave),(um,b,top),(um,a,top),mat)
        _gtri(s,(u0,v1,eave),(u1,v1,eave),(um,b,top),mat)
        _gtri(s,(u1,v0,eave),(u0,v0,eave),(um,a,top),mat)
def gambrel(s,u0,u1,v0,v1,eave,mid,ridge,over=0.35):
    vm=(v0+v1)/2; inset=(v1-v0)*0.20
    _slope(s,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u0-over,v0+inset,mid),(u1+over,v0+inset,mid),'roof')
    _slope(s,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u1+over,v1-inset,mid),(u0-over,v1-inset,mid),'roof')
    _slope(s,(u0-over,v0+inset,mid),(u1+over,v0+inset,mid),(u0-over,vm,ridge),(u1+over,vm,ridge),'roof')
    _slope(s,(u1+over,v1-inset,mid),(u0-over,v1-inset,mid),(u1+over,vm,ridge),(u0-over,vm,ridge),'roof')
    for u in (u0,u1):
        _gtri(s,(u,v0,eave),(u,v0+inset,mid),(u,vm,ridge),'wall')
        _gtri(s,(u,v1,eave),(u,vm,ridge),(u,v1-inset,mid),'wall')
        _gtri(s,(u,v0,eave),(u,vm,ridge),(u,v1,eave),'wall')
def arc(s,cu,cv,r,a0,a1,h0,h1,mat='wall'):
    centre(s,cu,cv); n=10
    for i in range(n):
        t0=a0+(a1-a0)*i/n; t1=a0+(a1-a0)*(i+1)/n
        s.seg((cu+r*math.cos(t0),cv+r*math.sin(t0)),(cu+r*math.cos(t1),cv+r*math.sin(t1)),h0,h1,mat)
def pil_u(s,v,us,h0,h1,sgn,w=0.62,cap=True):
    # stage-6: cast-iron pilasters in trim, proud 0.48 -- actually visible
    for u in us:
        s.box(u-w/2,u+w/2,min(v,v+sgn*0.48),max(v,v+sgn*0.48),h0,h1,mat='trim')
        if cap: s.box(u-w/2-0.16,u+w/2+0.16,min(v,v+sgn*0.58),max(v,v+sgn*0.58),h1-0.42,h1,mat='trim')
        s.box(u-w/2-0.12,u+w/2+0.12,min(v,v+sgn*0.54),max(v,v+sgn*0.54),h0,h0+0.5,mat='trim')
def pil_v(s,u,vs,h0,h1,sgn,w=0.62,cap=True):
    for v in vs:
        s.box(min(u,u+sgn*0.48),max(u,u+sgn*0.48),v-w/2,v+w/2,h0,h1,mat='trim')
        if cap: s.box(min(u,u+sgn*0.58),max(u,u+sgn*0.58),v-w/2-0.16,v+w/2+0.16,h1-0.42,h1,mat='trim')
        s.box(min(u,u+sgn*0.54),max(u,u+sgn*0.54),v-w/2-0.12,v+w/2+0.12,h0,h0+0.5,mat='trim')
def shutters_u(s,v,us,w,h0,h1,sgn):
    for u in us:
        for d in (-1,1):
            c=u+d*(w/2+0.24)
            s.box(c-0.20,c+0.20,min(v,v+sgn*0.10),max(v,v+sgn*0.10),h0,h1,mat='trim')
def shutters_v(s,u,vs,w,h0,h1,sgn):
    for v in vs:
        for d in (-1,1):
            c=v+d*(w/2+0.24)
            s.box(min(u,u+sgn*0.10),max(u,u+sgn*0.10),c-0.20,c+0.20,h0,h1,mat='trim')
def dormer(s,u,v,face,base,w=1.45,h=1.95,depth=1.8):
    centre(s,u,v); s.dormer(u,v,face,base,w=w,h=h,depth=depth)
def porch(s,u0,u1,v0,v1,deck,roofh,edge,posts):
    # open-post porch: deck, posts, sloped roof slab, rail on open edge
    s.box(u0,u1,v0,v1,0,deck,mat='trim')
    for (pu,pv) in posts: s.column(pu,pv,deck,roofh,r=0.13,mat='trim')
    if edge=='N': s.roof_shed_v(u0,u1,v0,v1+0.25,roofh+0.5,roofh,over=0.12)
    elif edge=='S': s.roof_shed_v(u0,u1,v0-0.25,v1,roofh,roofh+0.5,over=0.12)
    elif edge=='E': s.roof_shed_u(u0,u1+0.25,v0,v1,roofh+0.5,roofh,over=0.12)
    else: s.roof_shed_u(u0-0.25,u1,v0,v1,roofh,roofh+0.5,over=0.12)
    centre(s,(u0+u1)/2,(v0+v1)/2)
    if edge=='N': s.rail(((u0+0.15,v1-0.08),(u1-0.15,v1-0.08)),deck,deck+0.85,n=max(5,int((u1-u0)/0.55)))
    elif edge=='S': s.rail(((u0+0.15,v0+0.08),(u1-0.15,v0+0.08)),deck,deck+0.85,n=max(5,int((u1-u0)/0.55)))
    elif edge=='E': s.rail(((u1-0.08,v0+0.15),(u1-0.08,v1-0.15)),deck,deck+0.85,n=max(5,int((v1-v0)/0.55)))
    else: s.rail(((u0+0.08,v0+0.15),(u0+0.08,v1-0.15)),deck,deck+0.85,n=max(5,int((v1-v0)/0.55)))

def build():
    s=UVSculptor(PTS,T,_th); centre(s,(U0+U1)/2,(V0+V1)/2)
    pwalls(s,U0,U1,V0,V1,0,EAVE)
    flat_roof(s,U0,U1,V0,V1,EAVE,par=0.75)  # stone parapet, plain cap
    # galvanized cornice + brackets, string courses
    s.band(U0,U1,V0,V1,11.95,12.6,mat='trim',off=0.44)
    centre(s,(U0+U1)/2,(V0+V1)/2)
    s.brackets(((U0+0.6,V1+0.18),(U1-0.6,V1+0.18)),11.95,n=18)
    s.brackets(((U0-0.18,V0+0.6),(U0-0.18,V1-0.6)),11.95,n=12)
    s.band(U0,U1,V0,V1,4.35,4.75,mat='trim',off=0.16)
    s.band(U0,U1,V0,V1,8.35,8.65,mat='trim',off=0.13)
    # cast-iron pilasters demarcating three bays, capitals each floor
    pil_u(s,V1,[U0+0.5,U0+(U1-U0)/3,U0+2*(U1-U0)/3,U1-0.5],0,12.0,1,w=0.9)
    pil_v(s,U0,[V0+0.5,V1-0.5],0,12.0,-1,w=0.9)
    pil_v(s,U1,[V0+0.5,V1-0.5],0,12.0,1,w=0.9)
    pil_u(s,V0,[U0+0.5,U1-0.5],0,12.0,-1,w=0.9)
    # stage-6 dentil course under cornice, proud blocks N + W
    for _i in range(28):
        _u=U0+0.7+_i*(U1-U0-1.4)/27
        s.box(_u-0.28,_u+0.28,V1+0.18,V1+0.52,11.5,11.95,mat='trim')
    for _i in range(18):
        _v=V0+0.7+_i*(V1-V0-1.4)/17
        s.box(U0-0.52,U0-0.18,_v-0.28,_v+0.28,11.5,11.95,mat='trim')
    centre(s,(U0+U1)/2,(V0+V1)/2)
    # third story: round arches with keystones + lion-head tympanum discs
    fs=[.10,.18,.26,.43,.51,.59,.76,.84,.92]
    win_u(s,V1,fs,1.7,8.9,11.9,kind='arch')
    # lion-head tympanum medallions: proud trim blocks on the dark arch
    for f in fs:
        _u=U0+(U1-U0)*f
        s.box(_u-0.42,_u+0.42,V1+0.02,V1+0.26,10.62,11.48,mat='trim')
        s.box(_u-0.2,_u+0.2,V1+0.26,V1+0.34,10.86,11.24,mat='accent')
    win_v(s,U0,[.15,.32,.49,.66,.83],1.55,8.9,11.9,kind='arch')
    # second story paired plain sash, dark glazing
    win_u(s,V1,fs,1.65,5.1,8.1); win_v(s,U0,[.15,.32,.49,.66,.83],1.5,5.1,8.1)
    win_u(s,V0,[.12,.27,.42,.58,.73,.88],1.5,5.1,8.1); win_u(s,V0,[.12,.27,.42,.58,.73,.88],1.55,8.9,11.9,kind='arch')
    win_v(s,U1,[.15,.32,.49,.66,.83],1.5,5.1,8.1); win_v(s,U1,[.15,.32,.49,.66,.83],1.55,8.9,11.9,kind='arch')
    win_u(s,V0,[.2,.5,.8],4.6,0.35,3.9); win_v(s,U1,[.3,.7],2.6,0.35,3.9)
    # ground storefronts + awnings; side semicircular stained glass
    win_u(s,V1,[.18,.51,.84],5.2,0.35,3.9)
    for f in [.18,.51,.84]:
        cu=U0+(U1-U0)*f; s.roof_shed_v(cu-2.9,cu+2.9,V1,V1+1.6,4.25,3.65,over=0.05,mat='roof')
    win_v(s,U0,[.22,.48,.74],2.3,0.6,3.6,kind='arch')
    s.win(((U0,V0+2),(U0,V0+5)),0.5,1.5,0,3.1,'door')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.6m/total 13.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,wall_color_from_stage=6,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
