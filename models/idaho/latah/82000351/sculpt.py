#!/usr/bin/env python3
"""St. Joseph's Catholic Church (82000351), 1st and Cedar, Bovill, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Frame bungalow-style church, front-facing gable steeper than Parma sibling, outset enclosed entry, steepled cross-gabled belfry with square shingles and small iron cross, narrow clapboards to eaves, molding strip at sill level, elaborate notched bargeboards/brackets, gable apron of vertical strips, exposed rafters, rectangular double-hung nave windows four bays deep, pointed transom over double doors and louvered belfry openings (plain flat modelled), compatible bungaloid rear addition, brick chimney capped at roofline, concrete stoop; moved ca.1935 from Elk River. Photo from southwest.
MATCH: Point-in-footprint score 90, 37.2x10.0m at First/Cedar; length includes rear addition beyond four-bay nave, so too-big; nave modelled at west/front, rear addition lower east. Candidate 650d1d2c-aeb5-45b0-b40d-e15f9e561e17 v4 score90.0 dist0.0m area222.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-116.39607752500001, 46.858401650000005], never NRHP point. Frame u at 6deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Nave inset at four-bay documented scale in the merged outline with lower/shorter rear addition; cross-gabled steepled belfry with louvered openings and iron cross replacing the squat pyramid; white clapboard, sill molding, rafter brackets, taller nave sash. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="82000351"; NAME="St. Joseph's Catholic Church"; GERS="650d1d2c-aeb5-45b0-b40d-e15f9e561e17"
ANG=6; EAVE=4.4; TOTAL=12.55
WALL=[0.97, 0.96, 0.93, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.39607752500001,46.858401650000005)
FOOTPRINTS=[{'gersId': '650d1d2c-aeb5-45b0-b40d-e15f9e561e17', 'version': 4, 'outline': [[-116.3958333, 46.8583927], [-116.3958422, 46.8584471], [-116.3963217, 46.8584106], [-116.3963129, 46.8583562], [-116.3958333, 46.8583927]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000bd8a315555195dc005d0decfdf6d47401cd8857a55195dc04bec3598e16d47407d0cb1555d195dc016c50666e06d4740e81ec8305d195dc0d0a8af9dde6d4740bd8a315555195dc005d0decfdf6d4740",-116.39607752500001,46.858401650000005)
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
    s=UVSculptor(PTS,T,_th); vm=(V0+V1)/2
    # Four-bay nave at documented scale inset in merged 37 m outline;
    # rear addition lower and shorter, not stretched to the outline.
    nx0,nx1=U0+3,U0+18
    pwalls(s,nx0,nx1,V0+0.2,V1-0.2,0,4.4)
    pgable(s,nx0,nx1,V0+0.2,V1-0.2,4.4,7.5,axis='u',over=0.5)
    pwalls(s,U0+0.6,U0+3.4,vm-1.7,vm+1.7,0,3.6)  # outset enclosed entry
    pgable(s,U0+0.6,U0+3.4,vm-1.7,vm+1.7,3.6,5.3,axis='u',over=0.35)
    pwalls(s,nx1,U0+27,V0+0.9,V1-0.9,0,3.3)  # bungaloid rear addition
    pgable(s,nx1,U0+27,V0+0.9,V1-0.9,3.3,5.2,axis='u',over=0.35)
    # cross-gabled steepled belfry over entry/nave junction
    bx=U0+3.4
    pwalls(s,bx-1.15,bx+1.15,vm-1.15,vm+1.15,5.6,8.7)
    s.band(bx-1.15,bx+1.15,vm-1.15,vm+1.15,8.4,8.7,mat='trim',off=0.16)
    pgable(s,bx-1.3,bx+1.3,vm-1.3,vm+1.3,8.7,10.15,axis='u',over=0.18)
    pgable(s,bx-1.3,bx+1.3,vm-1.3,vm+1.3,8.7,10.15,axis='v',over=0.18)
    s.pyramid(bx,vm,0.85,0.85,9.9,11.9,mat='roof')
    s.box(bx-0.07,bx+0.07,vm-0.05,vm+0.05,11.8,12.55,mat='trim')  # iron cross
    s.box(bx-0.3,bx+0.3,vm-0.05,vm+0.05,12.15,12.3,mat='trim')
    centre(s,(nx0+nx1)/2,vm)
    s.band(nx0,nx1,V0+0.2,V1-0.2,1.4,1.62,mat='trim',off=0.08)  # sill molding
    s.brackets(((nx0+0.4,V1+0.12),(nx1-0.4,V1+0.12)),4.4,n=14)  # exposed rafters
    s.brackets(((nx0+0.4,V0-0.12),(nx1-0.4,V0-0.12)),4.4,n=14)
    win_u(s,V1-0.2,[.14,.38,.62,.86],1.0,1.65,3.85,a=nx0,b=nx1)
    win_u(s,V0+0.2,[.14,.38,.62,.86],1.0,1.65,3.85,a=nx0,b=nx1)
    centre(s,U0+2,vm)
    s.win(((U0+0.6,vm-1.0),(U0+0.6,vm+1.0)),0.5,1.75,0.4,3.05,'door')
    s.win(((U0+0.6,vm-0.8),(U0+0.6,vm+0.8)),0.5,1.1,3.55,4.55,kind='gothic')
    centre(s,bx,vm)  # louvered belfry openings, four faces
    s.win(((bx-1.15,vm-0.7),(bx-1.15,vm+0.7)),0.5,0.85,6.35,8.25,kind='gothic')
    s.win(((bx+1.15,vm-0.7),(bx+1.15,vm+0.7)),0.5,0.85,6.35,8.25,kind='gothic')
    win_u(s,vm+1.15,[.5],0.85,6.35,8.25,a=bx-1.15,b=bx+1.15,kind='gothic')
    win_u(s,vm-1.15,[.5],0.85,6.35,8.25,a=bx-1.15,b=bx+1.15,kind='gothic')
    centre(s,(nx1+U0+27)/2,vm)
    win_u(s,V1-0.9,[.25,.55,.85],0.95,1.2,2.9,a=nx1,b=U0+27)
    win_u(s,V0+0.9,[.25,.55,.85],0.95,1.2,2.9,a=nx1,b=U0+27)
    win_v(s,U0+27,[.5],0.95,1.2,2.9,a=V0+0.9,b=V1-0.9)
    centre(s,U0+2,vm)
    s.steps(((U0+0.6,vm-1.1),(U0+0.6,vm+1.1)),0.5,w=2.2,top=0.4,n=3)
    s.chimney(U0+15.5,vm+1.4,5.6,7.9,w=0.75,mat='roof')  # brick, capped at roofline
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 12.55m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
