#!/usr/bin/env python3
"""Davids' Building (79000799), 3rd and Main Sts., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Two-story brick department store, SE corner Third/Main, original 80x104ft, six narrow bays deep on Third plus seventh matching bay added, Main upper facade five unequal bays (narrow alternating wide, A-B-C-B-A, paired windows in wide, single in narrow, round-arched centre / segmental corner+side, plain flat sash modelled), string courses, pilasters, outset/coffered/stepped/toothed bands between stories and above second-story windows; stepped corbel table, pilaster caps and pediment cornice ornament over Main entrance removed, facade later screened (1959 aggregate panels) with restoration intended. Photos ca.1910 and ca.1959 from northwest show historic facade; 1978 screened.
MATCH: Nearest footprint 38.1x22.9m: Main frontage 22.9m vs documented 80ft/24.4m, Third depth 38.1m vs 104ft/31.7m plus seventh bay; corner position matches. Candidate 665012e1-48ef-45c3-9977-6bd4405a2412 v2 score39.0 dist1.0m area848.5m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-117.001, 46.732133825], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Plain parapeted flat roof (no tile texture), stepped corbel/toothed bands with brackets, pilasters, tall round/segmental-arched bays (Main A-B-C-B-A rhythm) over a glazed department-store ground floor. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="79000799"; NAME="Davids' Building"; GERS="665012e1-48ef-45c3-9977-6bd4405a2412"
ANG=0; EAVE=9.2; TOTAL=10.6
WALL=[0.62, 0.34, 0.25, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.001,46.732133825)
FOOTPRINTS=[{'gersId': '665012e1-48ef-45c3-9977-6bd4405a2412', 'version': 2, 'outline': [[-117.0007542, 46.7322375], [-117.0012496, 46.7322332], [-117.0012458, 46.7320301], [-117.0007504, 46.7320345], [-117.0007542, 46.7322375]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006b15585b0c405dc0d0b359f5b95d474084c8337914405dc0d18547d1b95d47407990436914405dc004988d29b35d47405fdd674b0c405dc09885764eb35d47406b15585b0c405dc0d0b359f5b95d4740",-117.001,46.732133825)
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
        s.box(u-w/2,u+w/2,min(v,v+sgn*0.34),max(v,v+sgn*0.34),h0,h1,mat='wall')
        if cap: s.box(u-w/2-0.09,u+w/2+0.09,min(v,v+sgn*0.42),max(v,v+sgn*0.42),h1-0.28,h1,mat='trim')
def pil_v(s,u,vs,h0,h1,sgn,w=0.62,cap=True):
    for v in vs:
        s.box(min(u,u+sgn*0.34),max(u,u+sgn*0.34),v-w/2,v+w/2,h0,h1,mat='wall')
        if cap: s.box(min(u,u+sgn*0.42),max(u,u+sgn*0.42),v-w/2-0.09,v+w/2+0.09,h1-0.28,h1,mat='trim')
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
    flat_roof(s,U0,U1,V0,V1,EAVE,par=0.7)  # parapet, plain cap (no tile texture)
    # stepped corbel table / toothed band / string courses
    s.band(U0,U1,V0,V1,8.45,9.2,mat='wall',off=0.26)
    s.band(U0,U1,V0,V1,8.95,9.2,mat='trim',off=0.34)
    centre(s,(U0+U1)/2,(V0+V1)/2)
    s.brackets(((U0-0.22,V0+0.8),(U0-0.22,V1-0.8)),8.45,n=16)
    s.brackets(((U0+0.8,V1+0.22),(U1-0.8,V1+0.22)),8.45,n=22)
    s.band(U0,U1,V0,V1,4.4,4.95,mat='trim',off=0.20)
    s.band(U0,U1,V0,V1,8.05,8.3,mat='trim',off=0.15)
    # Main facade (west, U0): five unequal bays A-B-C-B-A, pilasters between
    pil_v(s,U0,[V0+(V1-V0)*f for f in [.015,.20,.43,.57,.80,.985]],0,8.5,-1,w=0.7)
    pil_u(s,V1,[U0+(U1-U0)*f for f in [.015,.17,.33,.50,.67,.83,.985]],0,8.5,1,w=0.7)
    centre(s,(U0+U1)/2,(V0+V1)/2)
    # tall round-arched centre bay, segmental (arch) paired/single bays
    win_v(s,U0,[.50],1.55,5.25,8.35,kind='arch')
    for f in [.30,.37,.63,.70]: win_v(s,U0,[f],1.15,5.25,8.25,kind='arch')
    for f in [.10,.90]: win_v(s,U0,[f],1.25,5.25,8.25,kind='arch')
    # Third St (north, V1): seven bays tall arched
    win_u(s,V1,[.08,.22,.36,.50,.64,.78,.92],1.35,5.25,8.3,kind='arch')
    win_u(s,V0,[.12,.30,.50,.70,.88],1.3,5.25,8.3,kind='arch')
    win_v(s,U1,[.18,.42,.66,.88],1.3,5.25,8.3,kind='arch')
    # glazed department-store ground floor between pilasters
    win_v(s,U0,[.11,.315,.50,.685,.89],3.1,0.35,4.15)
    win_u(s,V1,[.09,.25,.42,.58,.75,.91],3.4,0.35,4.15)
    win_u(s,V0,[.2,.45,.7,.9],3.0,0.35,4.0)
    s.win(((U0,(V0+V1)/2-1.25),(U0,(V0+V1)/2+1.25)),0.5,2.1,0,3.7,'door')
    s.box(U0-0.55,U0+0.1,(V0+V1)/2-2.3,(V0+V1)/2+2.3,9.2,10.0,mat='wall')  # parapet pediment block
    s.band(U0-0.55,U0+0.1,(V0+V1)/2-2.3,(V0+V1)/2+2.3,9.78,10.0,mat='trim',off=0.1)
    s.chimney(U1-5,V0+5,9.0,10.6,w=1.0,mat='wall')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
