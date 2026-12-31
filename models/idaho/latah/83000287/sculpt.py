#!/usr/bin/env python3
"""University of Idaho Gymnasium and Armory (83000287), University of Idaho campus, Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Rectangular 64x129ft plan, two full brick stories over tall stone basement fully above grade on north side of sloping site; complex roof, long front-to-back ridge stopping short of end walls, end pavillions projecting slightly with hipped laterally-ridged sections; main entrance east end, secondary entrances centered on other walls, shouldered flatheaded parapets breaking modillioned eaves, stone coping, pike niche, Palladian window group with round-headed centre (plain flat sash), outset front porch with notched parapet over round-arched entrance, broad parapeted steps, side entrances to basement, upper rectilinear windows, first-story round/segmental heads, squat basement windows; converted to architecture classrooms, connected at rear to modern buildings. Photo from east (Albion sibling supplementary, not this building).
MATCH: Top-scored name-similar candidates (Swim Center/Library/Student Union, 97-153m) rejected as wrong buildings; Art & Architecture South footprint 42.0x22.8m, 6.2m from point, matches documented 39.3x19.5m plan plus projecting pavillions and the nomination's architecture-department conversion. Candidate c3417ecd-cb96-4a97-8d48-c3d7f5840428 v2 score33.8 dist6.2m area889.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-117.0123137625, 46.726424287499995], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): End pavilions project with hipped roofs, main ridge stops short, shouldered parapets with stone coping, modillion brackets, Palladian group with round-headed centre, arched porch entrance with parapeted steps, wider windows on all faces over stone basement. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="83000287"; NAME="University of Idaho Gymnasium and Armory"; GERS="c3417ecd-cb96-4a97-8d48-c3d7f5840428"
ANG=0; EAVE=11.5; TOTAL=14.55
WALL=[0.56, 0.3, 0.21, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.0123137625,46.726424287499995)
FOOTPRINTS=[{'gersId': 'c3417ecd-cb96-4a97-8d48-c3d7f5840428', 'version': 2, 'outline': [[-117.0123773, 46.7263349], [-117.0121166, 46.7263361], [-117.0121165, 46.726322], [-117.0119742, 46.7263227], [-117.0119762, 46.7265258], [-117.0121185, 46.7265251], [-117.0121184, 46.7265173], [-117.0123711, 46.7265162], [-117.0123712, 46.7265284], [-117.0125246, 46.7265277], [-117.0125237, 46.7264358], [-117.0125046, 46.7264359], [-117.0125043, 46.7264074], [-117.0125233, 46.7264073], [-117.0125225, 46.7263227], [-117.0123772, 46.7263233], [-117.0123773, 46.7263349]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000009ead28caca405dc0c2b8c08af85c4740472fb484c6405dc0bcb3d194f85c47407dcf4884c6405dc0c32e8a1ef85c474054596f2fc4405dc0d46b6924f85c474025d5d237c4405dc0a15923ccfe5c47404d4bac8cc6405dc0901c44c6fe5c474083eb408cc6405dc036bdd584fe5c4740987a27b0ca405dc0d1819b7bfe5c474063da92b0ca405dc0bfcef2e1fe5c474050d9fa33cd405dc0ad9113dcfe5c4740327b3430cd405dc061d229d9fb5c47402c0318e0cc405dc0f69100dafb5c4740cde3d5decc405dc04449edeafa5c474008fc862ecd405dc0af8916eafa5c4740b5fd2b2bcd405dc0d46b6924f85c4740d44dbdc9ca405dc051e97129f85c47409ead28caca405dc0c2b8c08af85c4740",-117.0123137625,46.726424287499995)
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
    s=UVSculptor(PTS,T,_th); vm=(V0+V1)/2; centre(s,(U0+U1)/2,vm)
    # documented 64x129 ft plan; end pavilions project, main ridge stops short
    pwalls(s,U0+6,U1-6,V0+0.6,V1-0.6,0,11.5)
    for (px0,px1) in [(U0,U0+7),(U1-7,U1)]:
        pwalls(s,px0,px1,V0,V1,0,11.5)
        phip(s,px0,px1,V0,V1,11.5,13.55,3.4,over=0.4)
    pgable(s,U0+6.5,U1-6.5,V0+1.1,V1-1.1,11.5,14.55,axis='u',over=0.4)
    centre(s,(U0+U1)/2,vm)
    s.band(U0+6,U1-6,V0+0.6,V1-0.6,0,3.4,mat='trim',off=0.14)  # stone basement
    s.band(U0,U0+7,V0,V1,0,3.4,mat='trim',off=0.14)
    s.band(U1-7,U1,V0,V1,0,3.4,mat='trim',off=0.14)
    s.band(U0+6,U1-6,V0+0.6,V1-0.6,3.4,3.75,mat='trim',off=0.2)
    s.band(U0+6,U1-6,V0+0.6,V1-0.6,10.95,11.5,mat='trim',off=0.3)  # modillioned eaves
    s.band(U0,U0+7,V0,V1,10.95,11.5,mat='trim',off=0.3)
    s.band(U1-7,U1,V0,V1,10.95,11.5,mat='trim',off=0.3)
    centre(s,(U0+U1)/2,vm)
    s.brackets(((U0+0.7,V1+0.2),(U1-0.7,V1+0.2)),10.95,n=26)
    s.brackets(((U0+0.7,V0-0.2),(U1-0.7,V0-0.2)),10.95,n=26)
    # shouldered parapets with stone coping over entrances/pavilions
    for (a,b,c,d) in [(U1-0.3,U1+0.4,vm-3.1,vm+3.1),(U0-0.4,U0+0.3,vm-3.1,vm+3.1)]:
        s.box(a,b,c,d,11.5,13.15,mat='wall'); s.box(a-0.08,b+0.08,c-0.15,d+0.15,13.15,13.42,mat='trim')
        s.box(a,b,c+0.9,d-0.9,13.42,13.95,mat='wall')
    cu=(U0+U1)/2
    s.box(cu-3.1,cu+3.1,V1-0.3,V1+0.4,11.5,13.0,mat='wall')
    s.box(cu-3.25,cu+3.25,V1-0.38,V1+0.48,13.0,13.27,mat='trim')
    centre(s,cu,vm)
    # wide rectilinear upper windows, round/segmental first story, squat basement
    for v in (V1-0.6,V0+0.6):
        win_u(s,v,[.10,.22,.34,.66,.78,.90],1.5,7.55,10.55)
        win_u(s,v,[.10,.22,.34,.66,.78,.90],1.45,4.15,6.85,kind='arch')
        win_u(s,v,[.16,.30,.70,.84],1.25,0.85,2.35)
    for u in (U0,U1):
        win_v(s,u,[.20,.80],1.45,7.55,10.55)
        win_v(s,u,[.20,.80],1.4,4.15,6.85,kind='arch')
    # Palladian group east: round-headed centre, smaller sides, pilasters
    win_v(s,U1,[.50],1.35,8.35,11.15,kind='arch')
    win_v(s,U1,[.405,.595],0.95,8.35,10.65)
    pil_v(s,U1,[vm-2.15,vm+2.15],7.9,11.3,1,w=0.5)
    centre(s,cu,vm)
    s.win(((U1,vm-0.45),(U1,vm+0.45)),0.5,0.6,11.55,12.35,'disc','trim')  # pike niche
    # outset porch, round-arched entrance, broad parapeted steps
    for dv in (-2.3,2.3): s.box(U1+1.35,U1+2.05,vm+dv-0.35,vm+dv+0.35,2.6,6.3,mat='wall')
    s.box(U1,U1+2.25,vm-2.95,vm+2.95,6.3,6.85,mat='wall')
    s.box(U1-0.05,U1+2.35,vm-3.05,vm+3.05,6.85,7.12,mat='trim')
    s.win(((U1,vm-1.3),(U1,vm+1.3)),0.5,2.15,2.6,6.15,kind='arch')
    s.steps(((U1+2.25,vm-1.8),(U1+2.25,vm+1.8)),0.5,w=3.4,top=2.6,n=7)
    for dv in (-3.2,3.2): s.box(U1+0.4,U1+2.6,vm+dv-0.28,vm+dv+0.28,0,2.6,mat='trim')
    # secondary entrances centred on other walls
    s.win(((cu-1.05,V1-0.6),(cu+1.05,V1-0.6)),0.5,1.8,0.4,3.6,'door')
    s.win(((cu-1.05,V0+0.6),(cu+1.05,V0+0.6)),0.5,1.8,0.4,3.6,'door')
    s.win(((U0,vm-1.05),(U0,vm+1.05)),0.5,1.8,2.6,5.6,kind='arch')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 14.55m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
