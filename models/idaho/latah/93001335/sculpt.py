#!/usr/bin/env python3
"""Sigma Alpha Epsilon Fraternity House (93001335), 920 Deakin St., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Two-and-one-half stories over full basement, set diagonally facing Deakin/Sweet intersection; narrow gabled ell full height center rear, flat-roofed two-story sleeping-porch ell at each end set back, frame above basement, solid windows with rune-light fixed glazing and panelled lower walls, roof decks with balustrade; main facade five bays, side ells three bays, dark red wire-raked brick facade/sides, recessed center entry with sidelights/fanlight, pilasters/columns, concrete deck, facade windows singly two each side of entry repeated above with smaller center window, eight-over-one sash, shutters, three gabled facade dormers, gambrel roof stained wood shingles, gable ends eave returns and large brick chimneys, dentilled cornice. Photos looking NE at facade, NW and west at east end with SAE sign on chimney (lettering not modelled).
MATCH: Named Sigma Alpha Epsilon footprint, diagonal outline matches diagonal siting; outline simplifies ells/porches so wrong-shape in detail, massing follows diagonal frame. Candidate a680872b-94cc-4088-9d4e-476189b6104a v2 score47.7 dist9.5m area306.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-117.00638283333335, 46.726215700000004], never NRHP point. Frame u at -53deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Steep panelized gambrel reads; sleeping-porch ells rebuilt as brick basement plus frame/panelled upper walls with rune-light glazing and balustraded roof decks (not blank cream slabs); shuttered facade sash, pilastered recessed entry with fanlight, three large proud dormers. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="93001335"; NAME="Sigma Alpha Epsilon Fraternity House"; GERS="a680872b-94cc-4088-9d4e-476189b6104a"
ANG=-53; EAVE=8.2; TOTAL=13.05
WALL=[0.46, 0.2, 0.15, 1]; ROOF=[0.34, 0.28, 0.23, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.00638283333335,46.726215700000004)
FOOTPRINTS=[{'gersId': 'a680872b-94cc-4088-9d4e-476189b6104a', 'version': 2, 'outline': [[-117.0062316, 46.7262395], [-117.0062877, 46.7262906], [-117.006329, 46.7262693], [-117.0063445, 46.7262834], [-117.0063974, 46.7262561], [-117.0063776, 46.7262381], [-117.0064231, 46.7262146], [-117.0064684, 46.7262559], [-117.006587, 46.7261948], [-117.0064413, 46.7260619], [-117.0063288, 46.7261199], [-117.0063776, 46.7261643], [-117.0062316, 46.7262395]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000ea8c391966405dc01dc87a6af55c47407e77860467405dc034322317f75c47400c01c0b167405dc05ecb7564f65c47409b00c3f267405dc05850bddaf65c4740e2f1a3d068405dc0a002bbf5f55c474053db977d68405dc0fa4dbc5ef55c4740181c6f3c69405dc059709a99f45c4740479d6ffa69405dc076830df4f55c47400a65e1eb6b405dc03c4382f3f35c47400036c58869405dc091afa998ef5c47407841e9b067405dc0c6bc337ff15c474053db977d68405dc0e902a8f3f25c4740ea8c391966405dc01dc87a6af55c4740",-117.00638283333335,46.726215700000004)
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
        pts=[(u,v0,eave),(u,v0+inset,mid),(u,vm,ridge),(u,v1-inset,mid),(u,v1,eave)]
        for i in range(1,4): _gtri(s,pts[0],pts[i],pts[i+1],'wall')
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
    a,b,c,d=U0+5,U1-5,V0+2,V1-1
    pwalls(s,a,b,c,d,0,8.2)  # dark red brick centre
    gambrel(s,a,b,c,d,8.2,10.75,12.35,over=0.45)  # steep lower gambrel slope
    # sleeping-porch ells: brick basement, frame/panelled upper, roof decks
    for (e0,e1) in [(U0+0.5,U0+5.5),(U1-5.5,U1-0.5)]:
        pwalls(s,e0,e1,V0+3,V1-2,0,2.3,mat='wall')
        pwalls(s,e0,e1,V0+3,V1-2,2.3,7.6,mat='trim')
        s.box(e0-0.2,e1+0.2,V0+2.8,V1-1.8,7.6,7.92,mat='roof')
        centre(s,(e0+e1)/2,vm)
        s.rail(((e0+0.15,V1-2.05),(e1-0.15,V1-2.05)),7.92,8.72,n=9)
        s.rail(((e0+0.15,V0+3.05),(e1-0.15,V0+3.05)),7.92,8.72,n=9)
        # rune-light fixed glazing over panelled lower walls, both floors/faces
        for (h0,h1) in [(2.75,4.55),(5.15,7.05)]:
            win_u(s,V1-2,[.22,.5,.78],1.25,h0,h1,a=e0,b=e1)
            win_u(s,V0+3,[.22,.5,.78],1.25,h0,h1,a=e0,b=e1)
            s.box(e0+0.25,e1-0.25,V1-2.06,V1-1.9,h0-0.55,h0-0.08,mat='trim')
            s.box(e0+0.25,e1-0.25,V0+2.9,V0+3.06,h0-0.55,h0-0.08,mat='trim')
        win_v(s,e0 if e0<U0+3 else e1,[.3,.7],1.2,1.0,2.05,a=V0+3,b=V1-2)
        for (h0,h1) in [(2.75,4.55),(5.15,7.05)]:
            win_v(s,e0 if e0<U0+3 else e1,[.22,.5,.78],1.25,h0,h1,a=V0+3,b=V1-2)
    # narrow gabled rear ell, full height
    cu=(U0+U1)/2
    pwalls(s,cu-2.2,cu+2.2,V0-1.5,V0+2.5,0,8.2)
    pgable(s,cu-2.2,cu+2.2,V0-1.5,V0+2.5,8.2,10.5,axis='v',over=0.4)
    centre(s,cu,vm)
    s.band(a,b,c,d,7.7,8.2,mat='trim',off=0.2)  # dentilled cornice
    s.brackets(((a+0.5,d+0.16),(b-0.5,d+0.16)),7.7,n=16)
    # five-bay facade: shuttered eight-over-one sash, smaller centre above
    fus=[a+(b-a)*f for f in [.15,.35,.65,.85]]
    win_u(s,d,[.15,.35,.65,.85],1.08,1.35,3.95,a=a,b=b)
    win_u(s,d,[.15,.35,.65,.85],1.08,4.75,7.45,a=a,b=b)
    win_u(s,d,[.5],0.9,5.15,7.2,a=a,b=b)
    shutters_u(s,d,fus,1.08,1.35,3.95,1); shutters_u(s,d,fus,1.08,4.75,7.45,1)
    win_u(s,c,[.18,.38,.62,.82],1.05,1.35,3.95,a=a,b=b)
    win_u(s,c,[.18,.38,.62,.82],1.05,4.75,7.45,a=a,b=b)
    shutters_u(s,c,[a+(b-a)*f for f in [.18,.38,.62,.82]],1.05,4.75,7.45,-1)
    # recessed centre entry: pilasters/columns, sidelights, fanlight, deck
    pil_u(s,d,[cu-1.55,cu+1.55],0.3,4.35,1,w=0.5)
    for du in (-1.15,1.15): s.column(cu+du,d+0.75,0.3,4.1,r=0.16,mat='trim')
    s.box(cu-1.85,cu+1.85,d,d+1.05,4.1,4.42,mat='trim')
    s.box(cu-1.9,cu+1.9,d-0.1,d+1.1,0,0.32,mat='trim')
    centre(s,cu,vm)
    s.win(((cu-1.0,d),(cu+1.0,d)),0.5,1.5,0.32,3.45,'door')
    s.win(((cu-0.85,d),(cu+0.85,d)),0.5,1.25,3.6,4.35,kind='arch')
    win_u(s,d,[.425,.575],0.55,0.8,3.3,a=a,b=b)
    s.steps(((cu-1.2,d+1.1),(cu+1.2,d+1.1)),0.5,w=2.2,top=0.32,n=2)
    # three large gabled facade dormers, proud of the gambrel slope
    for f in [.34,.50,.66]: dormer(s,U0+(U1-U0)*f,d-1.15,'N',7.85,w=1.65,h=2.15,depth=2.0)
    s.chimney(a+0.85,vm,10.2,13.05,w=1.2,mat='wall')  # large brick chimneys
    s.chimney(b-0.85,vm,10.2,13.05,w=1.2,mat='wall')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 13.05m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
