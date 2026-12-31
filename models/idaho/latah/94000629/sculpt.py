#!/usr/bin/env python3
"""Hotel Bovill (94000629), 602 Park St. (ID 3), Bovill, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-20). Two-and-one-half-story gabled wood-frame hotel, cross-gabled store section projecting from right/south end of front elevation; long hotel section 78x36ft, store extension roughly 34x33ft, drop siding east/north, asbestos siding elsewhere; front west elevation shed bay with three grouped two-over-two sash, two entrances and five first-story sash, six original dormers in attic story, full-length porch removed; east rear two first-story sash, four dormers plus two shed dormers, one-story shed addition full length; south store elevation four sash/door and shed dormer, west gabled store front large six-light windows flanking recessed entry, two-over-two sash flanking second-story door, porch/balcony missing; north brick chimney/exterior stair, composition hotel roof, corrugated metal store roof, central brick chimney. Photos camera east and southeast.
MATCH: Point-in-footprint score 90; rotated L outline matches long hotel plus projecting store ell, simplified in detail so wrong-shape. Candidate 319ab1c8-b511-40d8-8a8e-4e0c85d37ac4 v5 score90.0 dist0.0m area452.1m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean [-116.396436075, 46.860930725], never NRHP point. Frame u at 121deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD): Store ell demoted to documented 34x33 ft and fully windowed (six-light storefront, recessed entry, upper sash/door, porch); hotel first/second-story sash and entrances on all faces, shed bay with grouped sash, six large front dormers plus rear dormers, light siding/roof. Panelized large quads, openings proud, white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, no floating elements."""
import math, sys
from pathlib import Path
REF="94000629"; NAME="Hotel Bovill"; GERS="319ab1c8-b511-40d8-8a8e-4e0c85d37ac4"
ANG=121; EAVE=5.8; TOTAL=9.3
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.52, 0.5, 0.47, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.396436075,46.860930725)
FOOTPRINTS=[{'gersId': '319ab1c8-b511-40d8-8a8e-4e0c85d37ac4', 'version': 5, 'outline': [[-116.3962391, 46.8609348], [-116.396411, 46.8611284], [-116.3965467, 46.8610721], [-116.3964307, 46.8609414], [-116.3965806, 46.8608792], [-116.3964985, 46.8607868], [-116.3963779, 46.8608368], [-116.3964041, 46.8608663], [-116.3962391, 46.8609348]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000060f93dfb5b195dc081fe8c1c336e474094313ecc5e195dc012d49574396e47408df5680561195dc0c07f4e9c376e474058e8de1e5f195dc0e062ea53336e474098ce989361195dc040e7244a316e4740709a3e3b60195dc00c6a09432e6e4740dc5669415e195dc0be9877e62f6e474005604daf5e195dc0405deedd306e474060f93dfb5b195dc081fe8c1c336e4740",-116.396436075,46.860930725)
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
    # Hotel 78x36 ft, two stories + dormer attic; store ell at documented
    # 34x33 ft (demoted from oversized blank slab), cross-gabled.
    ha,hb,hc,hd=U0+9,U1-1,V0+1,V0+11.5
    pwalls(s,ha,hb,hc,hd,0,5.8)
    pgable(s,ha,hb,hc,hd,5.8,8.65,axis='u',over=0.5)
    sa,sb,sc,sd=U0+0.5,U0+10.5,V0+3.5,V0+13.8
    pwalls(s,sa,sb,sc,sd,0,5.5)
    pgable(s,sa,sb,sc,sd,5.5,8.15,axis='v',over=0.5)
    pwalls(s,U0+10,U1-2,V0-1.0,V0+1.2,0,2.9)  # one-story rear shed addition
    s.roof_shed_v(U0+10,U1-2,V0-1.2,V0+1.2,2.75,3.5,over=0.2)
    centre(s,(ha+hb)/2,(hc+hd)/2)
    # front (hd): five first-story sash + two entrances, six second-story sash
    win_u(s,hd,[.10,.26,.46,.66,.86],1.0,1.15,3.35,a=ha,b=hb)
    win_u(s,hd,[.08,.22,.36,.52,.68,.84,.95],0.98,3.95,5.55,a=ha,b=hb)
    for f in [.36,.76]:
        cu=ha+(hb-ha)*f; s.win(((cu-0.8,hd),(cu+0.8,hd)),0.5,1.22,0.15,2.95,'door')
    # shed bay with three grouped sash, proud of front wall
    bx=ha+(hb-ha)*0.56
    pwalls(s,bx-1.9,bx+1.9,hd,hd+0.85,0.55,3.55)
    s.roof_shed_v(bx-2.05,bx+2.05,hd-0.1,hd+1.05,3.85,3.5,over=0.1)
    centre(s,bx,hd+0.4); win_u(s,hd+0.85,[.2,.5,.8],0.95,1.25,3.3,a=bx-1.9,b=bx+1.9)
    centre(s,(ha+hb)/2,(hc+hd)/2)
    # rear (hc): two first-story sash, second-story row; ends windowed
    win_u(s,hc,[.3,.7],1.0,1.15,3.35,a=ha,b=hb)
    win_u(s,hc,[.14,.32,.5,.68,.86],0.98,3.95,5.55,a=ha,b=hb)
    win_u(s,V0-1.0,[.16,.36,.56,.76,.92],0.95,1.0,2.55,a=U0+10,b=U1-2)  # rear shed sash
    win_v(s,hb,[.3,.7],1.0,1.15,3.35,a=hc,b=hd)
    win_v(s,hb,[.3,.7],0.98,3.95,5.55,a=hc,b=hd)
    win_v(s,ha,[.35,.7],0.98,3.95,5.55,a=hc,b=hd)
    # six large front dormers, four rear + two shed dormers
    for f in [.13,.27,.41,.57,.71,.85]:
        dormer(s,ha+(hb-ha)*f,hd-1.05,'N',5.45,w=1.45,h=2.0,depth=1.9)
    for f in [.18,.38,.62,.82]:
        dormer(s,ha+(hb-ha)*f,hc+1.05,'S',5.45,w=1.45,h=2.0,depth=1.9)
    # store: large six-light windows flanking recessed entry, sash + door above
    centre(s,(sa+sb)/2,(sc+sd)/2)
    win_u(s,sd,[.24,.76],2.3,0.75,3.35,a=sa,b=sb)
    s.win(((U0+4.2,sd),(U0+6.8,sd)),0.5,1.45,0.15,3.1,'door')
    win_u(s,sd,[.26,.74],1.0,3.95,5.35,a=sa,b=sb)
    s.win(((U0+4.5,sd),(U0+6.5,sd)),0.5,1.15,3.85,5.5,'door')
    win_u(s,sc,[.25,.55,.85],1.0,1.15,3.35,a=sa,b=sb)
    win_u(s,sc,[.25,.55,.85],0.98,3.95,5.35,a=sa,b=sb)
    win_v(s,sa,[.25,.5,.75],1.0,1.15,3.35,a=sc,b=sd)
    win_v(s,sa,[.35,.7],0.98,3.95,5.35,a=sc,b=sd)
    win_v(s,sb,[.3,.65],1.0,1.15,3.35,a=sc,b=sd)
    dormer(s,U0+5.5,sc+1.2,'S',5.2,w=1.5,h=1.9,depth=1.9)  # store shed dormer
    # store porch/balcony posts + roof, steps
    porch(s,sa+0.4,sb-0.4,sd-0.05,sd+1.75,0.3,3.55,'N',[(sa+0.8,sd+1.45),(sb-0.8,sd+1.45)])
    centre(s,(sa+sb)/2,(sc+sd)/2)
    s.steps(((U0+4.2,sd+1.75),(U0+6.8,sd+1.75)),0.5,w=2.2,top=0.3,n=2)
    s.chimney(U0+16.5,V0+6.2,7.6,9.3,w=0.9,mat='roof')  # central brick, seated
    s.chimney(hb-1.2,V0+6.2,6.8,8.95,w=0.9,mat='roof')  # north brick chimney
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 9.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    # white baseColorFactor: wall texture carries WALL colour unmultiplied
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
