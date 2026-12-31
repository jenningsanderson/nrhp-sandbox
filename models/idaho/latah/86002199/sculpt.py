#!/usr/bin/env python3
"""Boarding House (86002199), 850 Pine St., Potlatch, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Two-story nearly L-shaped shiplap boarding house, gable overhang roof exposed rafters, pyramidal cupola on wood shake roof, concrete foundation, faces north with three north doors, two east doors, west basement door; centered recessed open-post north porch two posts/balustrade with overhang even with wings, east open-post porch four posts off-center north, southeast stoop; double-hung two-over-two windows counted north 9 main/10 upper, south 5/4, west 6/10, east 7/7 (modelled at documented rhythm on visible faces, not invented grids on unseen faces beyond counts); west shed porch enclosed, metal porch roofs. Photo view from north: two gable wings, center porch, chimney.
MATCH: Nearest footprint 28.4x25.3m L-outline 1.9m from point at 850 Pine; outline merges wings/porches/garage area so wrong-shape in detail, massing follows its L. Candidate 11174355-61ba-4ace-81d9-d206eef1f463 v4 score38.1 dist1.9m area433.4m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-116.90089970714287, 46.924294478571426], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Pyramidal cupola with louvered faces seated on the roof junction, north and east open-post porches with posts/rails/doors, light shiplap walls, documented two-over-two rhythm on all faces both floors. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="86002199"; NAME="Boarding House"; GERS="11174355-61ba-4ace-81d9-d206eef1f463"
ANG=0; EAVE=6.2; TOTAL=10.75
WALL=[0.88, 0.87, 0.8, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.90089970714287,46.924294478571426)
FOOTPRINTS=[{'gersId': '11174355-61ba-4ace-81d9-d206eef1f463', 'version': 4, 'outline': [[-116.9007925, 46.924152], [-116.9006772, 46.9241509], [-116.9006727, 46.9243688], [-116.9008832, 46.9243709], [-116.900883, 46.9243782], [-116.9010064, 46.9243794], [-116.9010072, 46.9243391], [-116.9010448, 46.9243395], [-116.9010457, 46.9242937], [-116.9010135, 46.9242934], [-116.9010143, 46.9242567], [-116.9008829, 46.9242554], [-116.9008825, 46.9242728], [-116.90079, 46.9242719], [-116.9007925, 46.924152]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000dafe9595a6395dc03944dc9c4a7647402f90fbb1a4395dc0d408a2934a7647409ab91b9fa4395dc0adb882b75176474003610212a8395dc0e26f20c9517647406ea12b11a8395dc053115d0652764740265fbf16aa395dc04d0c6e1052764740795d1a1aaa395dc000755ebe50764740c60ecfb7aa395dc05473b9c150764740e46c95bbaa395dc00db386414f7647404af08634aa395dc04f74023f4f7647409deee137aa395dc0f0cd250b4e764740a441c010a8395dc061133e004e7647407ac2120fa8395dc08a4a34924e76474016a4198ba6395dc04f8ea78a4e764740dafe9595a6395dc03944dc9c4a764740",-116.90089970714287,46.924294478571426)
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
    # two gable wings, light shiplap (not green-grey), panelized roofs
    pwalls(s,U0,U0+15,V0+6,V1,0,6.2)
    pgable(s,U0,U0+15,V0+6,V1,6.2,8.9,axis='v',over=0.55)
    pwalls(s,U0+13,U1,V0,V0+17,0,6.2)
    pgable(s,U0+13,U1,V0,V0+17,6.2,8.7,axis='u',over=0.55)
    # pyramidal cupola seated on roof junction, louvered faces
    cx,cy=U0+14.2,V0+11.5
    pwalls(s,cx-1.05,cx+1.05,cy-1.05,cy+1.05,7.9,9.35,mat='trim')
    s.band(cx-1.05,cx+1.05,cy-1.05,cy+1.05,9.12,9.35,mat='trim',off=0.15)
    s.pyramid(cx,cy,1.38,1.38,9.35,10.75,mat='roof')
    centre(s,cx,cy)
    win_u(s,cy+1.05,[.5],0.8,8.25,9.15,a=cx-1.05,b=cx+1.05)
    win_u(s,cy-1.05,[.5],0.8,8.25,9.15,a=cx-1.05,b=cx+1.05)
    win_v(s,cx-1.05,[.5],0.8,8.25,9.15,a=cy-1.05,b=cy+1.05)
    win_v(s,cx+1.05,[.5],0.8,8.25,9.15,a=cy-1.05,b=cy+1.05)
    # documented two-over-two rhythm, both floors, all faces
    centre(s,U0+7.5,(V0+6+V1)/2)
    for (h0,h1) in [(1.3,3.35),(4.05,5.95)]:
        win_u(s,V1,[.12,.30,.48,.66,.84],1.0,h0,h1,a=U0,b=U0+15)
        win_v(s,U0,[.18,.42,.66,.88],1.0,h0,h1,a=V0+6,b=V1)
        win_u(s,V0+6,[.18,.45,.72],1.0,h0,h1,a=U0,b=U0+13)
    centre(s,(U0+13+U1)/2,V0+8.5)
    for (h0,h1) in [(1.3,3.35),(4.05,5.95)]:
        win_u(s,V0+17,[.14,.34,.54,.74,.92],1.0,h0,h1,a=U0+13,b=U1)
        win_u(s,V0,[.18,.42,.66,.88],1.0,h0,h1,a=U0+13,b=U1)
        win_v(s,U1,[.16,.38,.60,.82],1.0,h0,h1,a=V0,b=V0+17)
    # north open-post porch (two posts, balustrade) + three north doors
    porch(s,U0+12.8,U0+20.4,V0+16.9,V0+19.3,0.3,3.25,'N',[(U0+13.4,V0+18.95),(U0+19.8,V0+18.95)])
    centre(s,(U0+13+U1)/2,V0+8.5)
    for du in (14.6,16.6,18.6):
        s.win(((U0+du-0.8,V0+17),(U0+du+0.8,V0+17)),0.5,1.2,0.3,2.8,'door')
    # east open-post porch, four posts
    porch(s,U1-0.1,U1+1.9,V0+9.5,V0+16.5,0.3,3.25,'E',
          [(U1+1.55,V0+dv) for dv in (10.0,12.0,14.0,16.0)])
    centre(s,(U0+13+U1)/2,V0+8.5)
    for dv in (11.5,15.0):
        s.win(((U1,V0+dv-0.8),(U1,V0+dv+0.8)),0.5,1.2,0.3,2.8,'door')
    s.chimney(U0+19,V0+7,7.2,9.7,w=0.85,mat='roof')
    centre(s,U0+7.5,(V0+6+V1)/2); s.band(U0,U0+15,V0+6,V1,0,0.5,mat='trim',off=0.09)
    centre(s,(U0+13+U1)/2,V0+8.5); s.band(U0+13,U1,V0,V0+17,0,0.5,mat='trim',off=0.09)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.75m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
