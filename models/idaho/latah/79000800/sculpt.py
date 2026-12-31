#!/usr/bin/env python3
"""Moscow Carnegie Library (79000800), 110 S. Jefferson St., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). One-story brick Spanish Mission library, raised cutstone basement, gracefully curved/angled gables protruding above roofline, capped corner piers incorporated into gables, front portico with round-arched opening and false gable front (plain opening modelled, portico as columns+thin roof, not solid), centered steps replacing baroque side steps, large 1930s rear addition between parapeted brick walls, modern bookmobile vehicle port on south side, all first-floor windows fanlights (plain tall sash). Photos: front from southwest, rear addition from north/northeast/south.
MATCH: Named Moscow-Latah County Library footprint, score 53; outline includes original block plus 1930s rear and modern additions, so too-big for historic building alone; historic block modelled at south/west, addition lower to north. Candidate 92bf7f14-940f-42dc-9fd6-809e91d2f895 v1 score53.1 dist3.9m area900.5m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-116.99823283333333, 46.73338151111111], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Historic Mission block made dominant (taller, stepped curved/angled gable parapets, capped corner piers, tall arched fanlight windows, solid arched portico with false gable); merged modern slab demoted to a lower, narrower, inset parapeted rear addition plus open bookmobile canopy only. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="79000800"; NAME="Moscow Carnegie Library"; GERS="92bf7f14-940f-42dc-9fd6-809e91d2f895"
ANG=0; EAVE=6.8; TOTAL=9.55
WALL=[0.7, 0.46, 0.33, 1]; ROOF=[0.42, 0.3, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.99823283333333,46.73338151111111)
FOOTPRINTS=[{'gersId': '92bf7f14-940f-42dc-9fd6-809e91d2f895', 'version': 1, 'outline': [[-116.9980325, 46.7335795], [-116.9984795, 46.733575], [-116.9982595, 46.7334133], [-116.9982585, 46.733381], [-116.9983605, 46.7333799], [-116.9983555, 46.7331375], [-116.9981575, 46.7331396], [-116.9981635, 46.7334132], [-116.9980285, 46.7334146], [-116.9980325, 46.7335795]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a00000016f6b4c3df3f5dc00dc2dceee55d47407e8e8f16e73f5dc0e4141dc9e55d4740f75ad07be33f5dc0c9f9ac7ce05d47400f9d9e77e33f5dc0ff40b96ddf5d474091477023e53f5dc09a057f64df5d47400892770ee53f5dc050fc1873d75d474075b0fecfe13f5dc086b3b684d75d4740e62329e9e13f5dc0343ad67be05d474076feedb2df3f5dc058b49487e05d474016f6b4c3df3f5dc00dc2dceee55d4740",-116.99823283333333,46.73338151111111)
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
    s=UVSculptor(PTS,T,_th)
    # Historic Mission block dominant at south/west; merged outline's modern
    # slab demoted: 1930s rear addition lower/narrower/inset, rest omitted.
    hx0,hx1,hv0,hv1=U0+2,U0+20,V0+1,V0+19
    pwalls(s,hx0,hx1,hv0,hv1,0,6.8)
    pgable(s,hx0,hx1,hv0,hv1,6.8,8.7,axis='v',over=0.35)
    # curved/angled Mission gable parapets: stepped profiles, capped piers
    for (a,b,h) in [(2,20,7.6),(4.5,17.5,8.4),(7.5,14.5,9.15),(9.6,12.4,9.55)]:
        s.box(U0+a,U0+b,hv0-0.22,hv0+0.28,6.4,h,mat='wall')
    for (a,b,h) in [(1,19,7.6),(3.5,16.5,8.4),(6.5,13.5,9.15)]:
        s.box(hx0-0.22,hx0+0.28,V0+a,V0+b,6.4,h,mat='wall')
    for (pu,pv) in [(hx0,hv0),(hx1,hv0),(hx0,hv1),(hx1,hv1)]:
        s.box(pu-0.42,pu+0.42,pv-0.42,pv+0.42,0,8.15,mat='wall')
        s.box(pu-0.55,pu+0.55,pv-0.55,pv+0.55,8.15,8.45,mat='trim')
    centre(s,(hx0+hx1)/2,(hv0+hv1)/2)
    s.band(hx0,hx1,hv0,hv1,0,1.55,mat='trim',off=0.12)  # cutstone basement
    s.band(hx0,hx1,hv0,hv1,6.35,6.8,mat='trim',off=0.16)
    # tall arched fanlight windows
    win_v(s,hx0,[.20,.42,.66,.86],1.65,2.1,5.9,a=hv0,b=hv1,kind='arch')
    win_u(s,hv0,[.20,.42,.62,.84],1.65,2.1,5.9,a=hx0,b=hx1,kind='arch')
    win_v(s,hx1,[.3,.62],1.5,2.1,5.7,a=hv0,b=hv1,kind='arch')
    # arched portico: solid piers, false gable front, centered steps
    for dv in (7.4,12.6): s.box(hx0-2.3,hx0-1.55,V0+dv-0.42,V0+dv+0.42,0.7,5.1,mat='wall')
    s.box(hx0-2.45,hx0-1.4,V0+6.9,V0+13.1,5.1,5.55,mat='wall')
    _gtri(s,(hx0-2.45,V0+6.9,5.55),(hx0-2.45,V0+13.1,5.55),(hx0-2.45,V0+10,7.15),'wall')
    _slope(s,(hx0-2.45,V0+6.9,5.55),(hx0-1.2,V0+6.9,5.55),(hx0-2.45,V0+10,7.15),(hx0-1.2,V0+10,7.15),'roof')
    _slope(s,(hx0-1.2,V0+13.1,5.55),(hx0-2.45,V0+13.1,5.55),(hx0-1.2,V0+10,7.15),(hx0-2.45,V0+10,7.15),'roof')
    s.win(((hx0,V0+8.2),(hx0,V0+11.8)),0.5,2.0,0.7,4.3,'arch')
    s.steps(((hx0-2.3,V0+8.2),(hx0-2.3,V0+11.8)),0.5,w=2.8,top=0.7,n=4)
    # 1930s rear addition: lower, inset, parapeted, windowed (demoted slab)
    ax0,ax1,av0,av1=U0+5,U1-5,V0+19,V0+34
    pwalls(s,ax0,ax1,av0,av1,0,4.3)
    flat_roof(s,ax0,ax1,av0,av1,4.3,par=0.5)
    centre(s,(ax0+ax1)/2,(av0+av1)/2)
    win_v(s,ax0,[.18,.38,.58,.78],1.35,1.5,3.7,a=av0,b=av1)
    win_v(s,ax1,[.18,.38,.58,.78],1.35,1.5,3.7,a=av0,b=av1)
    win_u(s,av1,[.25,.5,.75],1.35,1.5,3.7,a=ax0,b=ax1)
    # modern bookmobile port: open canopy only, no solid slab
    for du in (13,19): s.column(U0+du,hv0-2.6,0,3.9,r=0.16,mat='trim')
    s.box(U0+11.8,U0+20.2,hv0-3.1,hv0-0.2,3.9,4.2,mat='roof')
    s.chimney(U0+15,V0+14,7.8,9.4,w=0.9,mat='wall')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.55m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
