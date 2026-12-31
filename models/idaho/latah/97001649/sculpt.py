#!/usr/bin/env python3
"""Bank of Juliaetta (97001649), 301 Main St., Juliaetta, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). One-story red pressed-brick commercial bank, rectangular, inset angled entry at juncture of south/east elevations (southeast corner), east Main elevation three bays two large fixed windows with transoms between raised brick pilasters concrete capitals/sills, south 3rd elevation four bays non-uniform windows as sidewalk rises, wide concrete belt course above openings, brick frieze corbeled brackets/pilaster continuations, pressed-metal cornice wide eaves/modillions, plain brick parapet concrete cap, flat tar/gravel roof, north unadorned, small 1946 concrete-block rear west addition with door at west end of south elevation. Photos from east, northeast, southeast, south.
MATCH: Point-in-footprint score 90 at NW corner 3rd/Main; outline includes main bank plus rear addition/neighbouring mass, one-of-several; bank modelled as main block, addition lower west. Candidate 57c23a53-c0d7-40d2-b875-3cdad975e893 v4 score90.0 dist0.0m area151.4m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-116.70700228333334, 46.577947216666665], never NRHP point. Frame u at -33deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Inset angled southeast corner entry with proud diagonal door, transom and steps; plain parapeted flat roof with pressed-metal cornice/modillions and concrete belt course; transomed fixed windows between capped pilasters; rear addition demoted and windowed. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="97001649"; NAME="Bank of Juliaetta"; GERS="57c23a53-c0d7-40d2-b875-3cdad975e893"
ANG=-33; EAVE=4.9; TOTAL=5.55
WALL=[0.56, 0.26, 0.19, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.70700228333334,46.577947216666665)
FOOTPRINTS=[{'gersId': '57c23a53-c0d7-40d2-b875-3cdad975e893', 'version': 4, 'outline': [[-116.7069721, 46.5779689], [-116.7070896, 46.5780209], [-116.7071494, 46.5779571], [-116.7069354, 46.5778623], [-116.7068853, 46.5779156], [-116.7069819, 46.5779585], [-116.7069721, 46.5779689]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000ce2be8073f2d5dc074cd89e2fa494740dfd5bcf4402d5dc0c6f3be96fc494740b5988eef412d5dc0d97e8d7ffa4947409fd8f96d3e2d5dc0b10b5064f74947407b61d79b3d2d5dc092ec6c23f94947404bd702313f2d5dc0fdf84b8bfa494740ce2be8073f2d5dc074cd89e2fa494740",-116.70700228333334,46.577947216666665)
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
    # Main bank block with inset angled southeast corner entry; rear
    # concrete-block addition lower/inset (neighbouring mass omitted).
    a,b,c,d=U0+4,U1-0.5,V0+0.5,V1-2.5
    cut=2.3  # angled corner cut at (b,c)
    pwalls(s,a,b-cut,c,d,0,4.9,sides='NSW')
    pwalls(s,a,b,c+cut,d,0,4.9,sides='E')
    centre(s,(a+b)/2,(c+d)/2)
    s.seg((b-cut,c),(b,c+cut),0,4.9,'wall')
    # plain flat tar/gravel cap, brick parapet, concrete cap, metal cornice
    pcap(s,a+0.05,b-0.05,c+0.05,d-0.05,4.9,'roof')
    pwalls(s,a,b-cut,c,d,4.9,5.5,sides='NSW'); pwalls(s,a,b,c+cut,d,4.9,5.5,sides='E')
    centre(s,(a+b)/2,(c+d)/2); s.seg((b-cut,c),(b,c+cut),4.9,5.5,'wall')
    s.band(a,b,c,d,5.36,5.52,mat='trim',off=0.1)
    s.band(a,b,c,d,4.42,4.9,mat='trim',off=0.32)  # pressed-metal cornice
    centre(s,(a+b)/2,(c+d)/2)
    s.brackets(((a+0.6,c-0.24),(b-2.8,c-0.24)),4.42,n=12)  # modillions
    s.brackets(((b+0.24,c+2.8),(b+0.24,d-0.6)),4.42,n=7)
    s.band(a,b,c,d,3.62,4.02,mat='trim',off=0.16)  # wide concrete belt course
    s.band(a,b,c,d,0,0.55,mat='trim',off=0.1)
    # raised brick pilasters, concrete capitals/sills
    pil_u(s,c,[a+(b-a)*f for f in [.04,.30,.55,.80]],0,4.45,1,w=0.6)
    pil_v(s,b,[c+(d-c)*f for f in [.52,.80,.97]],0,4.45,1,w=0.6)
    centre(s,(a+b)/2,(c+d)/2)
    # south: four non-uniform bays; east: two fixed windows with transoms
    win_u(s,c,[.17,.42,.67],1.55,0.85,3.45,a=a,b=b)
    win_u(s,c,[.17,.42,.67],1.55,3.5,3.62,a=a,b=b)
    win_v(s,b,[.63,.88],1.7,0.85,3.35,a=c,b=d)
    win_v(s,b,[.63,.88],1.7,3.4,3.62,a=c,b=d)
    win_u(s,d,[.3,.65],1.3,1.0,3.3,a=a,b=b)
    # inset angled entry: door proud on diagonal, surround, steps
    s.win(((b-cut,c),(b,c+cut)),0.5,1.5,0,3.25,'door')
    s.win(((b-cut,c),(b,c+cut)),0.5,1.7,3.3,3.62,kind='arch')
    s.steps(((b-cut-0.3,c-0.3),(b+0.3,c+cut+0.3)),0.5,w=2.1,top=0.35,n=3)
    # 1946 rear addition, demoted, with door/windows
    pwalls(s,U0+0.5,a+0.2,V0+1.5,V1-3.5,0,3.3,mat='trim')
    flat_roof(s,U0+0.5,a+0.2,V0+1.5,V1-3.5,3.3,par=0.32,pmat='trim')
    centre(s,(U0+0.5+a)/2,(V0+1.5+V1-3.5)/2)
    win_u(s,V0+1.5,[.35,.75],1.05,1.1,2.7,a=U0+0.5,b=a)
    win_v(s,U0+0.5,[.5],1.05,1.1,2.7,a=V0+1.5,b=V1-3.5)
    s.win(((U0+1.2,V0+1.5),(U0+2.8,V0+1.5)),0.5,1.15,0,2.6,'door')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 5.55m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
