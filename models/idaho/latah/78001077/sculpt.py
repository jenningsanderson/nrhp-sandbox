#!/usr/bin/env python3
"""Skattaboe Block (78001077), Main and 4th Sts., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Two-story brick commercial block, rounded corner, Romanesque; second-story round-arched windows rising from brick pilasters with caps (plain flat sash modelled), wide brick banding between stories, brick cornice with round-arched recesses and square caps, all first-story openings and recessed corner entry segmental-arched, front second-story windows segmental. Photo: front corner from northeast, rounded NW corner, sign band, globe lights/filled transoms from 1972 remodel.
MATCH: Point-in-footprint score 90, 36.5x14.9m east of Main at 4th; rounded corner at NW matches photo/caption. Candidate 57d03ac2-fa38-44a6-a9fa-b23013623d4c v2 score90.0 dist0.0m area532.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-117.0018244, 46.73140145], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Plain flat cap behind brick parapet (arc parapet at rounded corner), arched cornice recesses with square caps, round-arched second-story windows between capped pilasters, segmental-arched ground openings and recessed arched corner entry; misplaced white sign band replaced by brick banding. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements. Stage-6 fix (re-judge 3.20): cornice arch recesses rebuilt proud of cornice band with square caps (were sunk), trim sign/story/cornice arc bands + wrapping corner windows so rounded corner reads, corner entry moved onto cylinder surface (was inside it), denser ground-floor arches, deeper pilasters/bigger caps."""
import math, sys
from pathlib import Path
REF="78001077"; NAME="Skattaboe Block"; GERS="57d03ac2-fa38-44a6-a9fa-b23013623d4c"
ANG=0; EAVE=8.6; TOTAL=9.25
WALL=[0.58, 0.29, 0.21, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.0018244,46.73140145)
FOOTPRINTS=[{'gersId': '57d03ac2-fa38-44a6-a9fa-b23013623d4c', 'version': 2, 'outline': [[-117.0020618, 46.7314677], [-117.0020602, 46.7313336], [-117.0015835, 46.7313358], [-117.0015921, 46.7314687], [-117.0020618, 46.7314677]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008ae4d0c721405dc049caccbba05d4740e3e71ac121405dc0a43be3569c5d4740a52daef119405dc06eb257699c5d4740a55bc0151a405dc0194630c4a05d47408ae4d0c721405dc049caccbba05d4740",-117.0018244,46.73140145)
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
    for u in us:
        s.box(u-w/2,u+w/2,min(v,v+sgn*0.52),max(v,v+sgn*0.52),h0,h1,mat='wall')
        if cap: s.box(u-w/2-0.18,u+w/2+0.18,min(v,v+sgn*0.62),max(v,v+sgn*0.62),h1-0.45,h1,mat='trim')
def pil_v(s,u,vs,h0,h1,sgn,w=0.62,cap=True):
    for v in vs:
        s.box(min(u,u+sgn*0.52),max(u,u+sgn*0.52),v-w/2,v+w/2,h0,h1,mat='wall')
        if cap: s.box(min(u,u+sgn*0.62),max(u,u+sgn*0.62),v-w/2-0.18,v+w/2+0.18,h1-0.45,h1,mat='trim')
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
    pwalls(s,U0+2.4,U1,V0,V1,0,EAVE,sides='NES')
    pwalls(s,U0,U1,V0,V1-2.4,0,EAVE,sides='W')
    s.cyl(U0+2.4,V1-2.4,2.4,0,EAVE,mat='wall',seg=24)  # rounded NW corner
    # plain flat cap behind brick parapet (arc parapet at rounded corner)
    pcap(s,U0+0.1,U1-0.05,V0+0.05,V1-0.05,EAVE,'roof')
    pwalls(s,U0+2.4,U1,V0,V1,EAVE,EAVE+0.62,sides='NES')
    pwalls(s,U0,U1,V0,V1-2.4,EAVE,EAVE+0.62,sides='W')
    arc(s,U0+2.4,V1-2.4,2.4,math.pi/2,math.pi,EAVE,EAVE+0.62)
    centre(s,(U0+U1)/2,(V0+V1)/2)
    s.band(U0+2.4,U1,V0,V1,EAVE+0.48,EAVE+0.62,mat='trim',off=0.09)
    # brick cornice with round-arched recesses + square caps
    s.band(U0,U1,V0,V1,7.85,8.6,mat='wall',off=0.22)
    centre(s,(U0+U1)/2,(V0+V1)/2)
    # arched cornice recesses seated PROUD of the cornice band + square caps
    for _f in [.14,.25,.36,.47,.58,.69,.80,.91]:
        _u=U0+(U1-U0)*_f
        s.box(_u-0.38,_u+0.38,V1+0.2,V1+0.36,7.92,8.42,mat='accent')
        s.box(_u-0.24,_u+0.24,V1+0.2,V1+0.36,8.42,8.62,mat='accent')
        s.box(_u+1.55,_u+2.15,V1+0.2,V1+0.42,8.4,8.68,mat='trim')
    for _f in [.16,.36,.56,.76]:
        _v=V0+(V1-V0)*_f
        s.box(U0-0.36,U0-0.2,_v-0.38,_v+0.38,7.92,8.42,mat='accent')
        s.box(U0-0.36,U0-0.2,_v-0.24,_v+0.24,8.42,8.62,mat='accent')
        s.box(U0-0.42,U0-0.2,_v+1.15,_v+1.75,8.4,8.68,mat='trim')
    # rounded corner reads: trim arc bands (sign band, story band, cornice)
    arc(s,U0+2.4,V1-2.4,2.54,math.pi/2,math.pi,7.05,7.55,mat='trim')
    arc(s,U0+2.4,V1-2.4,2.56,math.pi/2,math.pi,3.95,4.82,mat='wall')
    arc(s,U0+2.4,V1-2.4,2.58,math.pi/2,math.pi,7.85,8.6,mat='wall')
    centre(s,(U0+U1)/2,(V0+V1)/2)
    # wide brick banding between stories (not a white string course)
    s.band(U0,U1,V0,V1,3.95,4.65,mat='wall',off=0.17)
    s.band(U0,U1,V0,V1,4.65,4.82,mat='trim',off=0.13)
    # pilasters with caps, round-arched second-story windows between
    pil_u(s,V1,[U0+(U1-U0)*f for f in [.09,.23,.37,.51,.65,.79,.93]],0,7.9,1,w=0.66)
    pil_v(s,U0,[V0+(V1-V0)*f for f in [.05,.32,.59,.86]],0,7.9,-1,w=0.66)
    centre(s,(U0+U1)/2,(V0+V1)/2)
    win_u(s,V1,[.16,.30,.44,.58,.72,.86],1.4,4.85,7.75,kind='arch')
    win_v(s,U0,[.18,.45,.72],1.3,4.85,7.75,kind='arch')
    win_u(s,V0,[.18,.38,.58,.78],1.3,4.85,7.75,kind='arch')
    win_v(s,U1,[.3,.65],1.3,4.85,7.75,kind='arch')
    # segmental-arched ground openings, recessed arched corner entry
    win_u(s,V1,[.22,.44,.66,.86],2.7,0.45,3.75,kind='arch')
    win_u(s,V1,[.33,.55,.76],2.1,0.45,3.6,kind='arch')
    win_v(s,U0,[.28,.60],2.1,0.45,3.65,kind='arch')
    win_v(s,U0,[.44],1.7,0.45,3.5,kind='arch')
    win_u(s,V0,[.18,.38,.58,.78],2.2,0.45,3.6,kind='arch')
    win_v(s,U1,[.3,.65],2.0,0.45,3.6,kind='arch')
    # recessed corner entry ON the rounded-corner surface (was inside cyl)
    _seg=((U0+1.32,V1-0.02),(U0+0.02,V1-1.32))
    s.win(_seg,0.5,1.7,0,3.35,'door')
    s.win(_seg,0.5,2.0,3.35,4.3,'arch')
    s.steps(((U0+1.55,V1+0.25),(U0-0.25,V1-1.55)),0.5,w=2.1,top=0.35,n=2)
    # narrow arched windows wrapping the rounded corner, both stories
    for _deg in (102,135,168):
        _a=math.radians(_deg); _cx,_cy=U0+2.4,V1-2.4
        _mx,_my=_cx+2.46*math.cos(_a),_cy+2.46*math.sin(_a)
        _tx,_ty=-math.sin(_a),math.cos(_a)
        _sg=((_mx-_tx*0.55,_my-_ty*0.55),(_mx+_tx*0.55,_my+_ty*0.55))
        if _deg!=135: s.win(_sg,0.5,0.85,4.9,7.7,'arch')
        if _deg!=135: s.win(_sg,0.5,0.85,0.5,3.6,'arch')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.25m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,wall_color_from_stage=6,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
