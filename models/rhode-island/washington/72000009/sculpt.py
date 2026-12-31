#!/usr/bin/env python3
"""St. Paul's Church (72000009), North Kingstown, Washington County, RI.
Evidence: 1847 Thomas Tefft carpenters' Romanesque church: six-bayed nave under gable roof, tower with bell turret/clock left of projecting central entrance in tripartite facade, narthex addition, horizontal clapboard, tall narrow arched openings, corbel strips, wooden pilasters defining side bays, rosette in front gable, side chapel with arched entrance (Section 7).
Evidence: Photos viewed: tall spire over clock tower/belfry, nave arched side windows, low entrance porch, side chapel gable with arched double door and rosette/corbel table.
Match: Chosen 742d0e8e named 'Saint Pauls Episcopal Church' score 41.7 dist 16.5m area 562.3m2; outline merged with parish hall south (modelled subordinate), nave/tower in northern part. Rejected 01ba77e0/ed3a52da nearer unnamed neighbours east across Main St.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 10 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="72000009"; NAME="St. Paul's Church"; GERS="742d0e8e-79cc-4591-ba28-4882e83c6289"
ANG=10; EAVE=7.8; TOTAL=25.9
WALL=[0.94, 0.92, 0.87]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.22, 0.26, 0.30]; TEXTURE="clapboard"
ANCHOR=(-71.45006276, 41.57154425)
FOOTPRINTS=[
 {'gersId': '742d0e8e-79cc-4591-ba28-4882e83c6289', 'version': 2, 'outline': [[-71.449952, 41.5716354], [-71.4500131, 41.5716261], [-71.4500412, 41.5717299], [-71.4501784, 41.5717091], [-71.4501283, 41.571524], [-71.4501537, 41.5715201], [-71.4501358, 41.5714543], [-71.4500795, 41.5714628], [-71.4500565, 41.5713777], [-71.4498891, 41.5714031], [-71.449952, 41.5716354]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000044317903ccdc51c0311e4a592bc9444062d1be03cddc51c02085460b2bc9444091f69a79cddc51c09b5203722ec94440665710b9cfdc51c0ada987c32dc9444043e0ede6cedc51c08670ccb227c9444019eb7651cfdc51c0da40159227c9444090f06206cfdc51c04cd41c6a25c9444067463f1acedc51c0b7706ab125c944408b36c7b9cddc51c0f4948be722c94440ebd4a6fbcadc51c0a0aa9dbc23c9444044317903ccdc51c0311e4a592bc94440",-71.45006276,41.57154425)
T,_th=uv_transform(ANG)
# --- stage-5 fix helpers (geometry primitives only; every dimension below is
# hand-specified for this building from its nomination text/photos) ---
# Long walls/roofs are segmented into ~2 m panels and opening planes sit
# proud of the wall (trim 0.13 m, glazing 0.17 m) so regular bay rhythms
# read in painter-sorted and z-buffered renders alike.  C() sets the
# outward-reference centre inside the block being detailed, so openings on
# secondary blocks are not offset inward toward the footprint centroid.
import math
from sculpt_lib import P
def C(s,u,v): s.B.c=s.T(u,v)
def _n(a,b,step=2.0): return max(1,int(math.ceil(abs(b-a)/step)))
def PW(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    # panelised rectangular walls
    segs=[]
    if "N" in sides: segs.append(((u0,v1),(u1,v1)))
    if "S" in sides: segs.append(((u1,v0),(u0,v0)))
    if "E" in sides: segs.append(((u1,v0),(u1,v1)))
    if "W" in sides: segs.append(((u0,v1),(u0,v0)))
    mh=_n(h0,h1,2.6)
    for p,q in segs:
        n=_n(p[0],q[0]) if p[1]==q[1] else _n(p[1],q[1])
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n)
            b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
            for j in range(mh):
                s.seg(a,b,h0+(h1-h0)*j/mh,h0+(h1-h0)*(j+1)/mh,mat)
def Q(s,mat,pts):
    # panelised quad, pts=[(u,v,h)]*4 in order
    nu=max(_n(pts[0][0],pts[1][0]),_n(pts[0][1],pts[1][1]),_n(pts[0][2],pts[1][2]))
    nv=max(_n(pts[1][0],pts[2][0]),_n(pts[1][1],pts[2][1]),_n(pts[1][2],pts[2][2]))
    def mix(i,j):
        a,b=i/nu,j/nv
        return tuple(pts[0][k]*(1-a)*(1-b)+pts[1][k]*a*(1-b)+pts[2][k]*a*b+pts[3][k]*(1-a)*b for k in range(3))
    for i in range(nu):
        for j in range(nv):
            q=[mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1)]
            s.B.g.quad(mat,*[P(s.T(p[0],p[1]),p[2]) for p in q],u=3,v=2)
def TRI(s,mat,pts):
    # panelised triangle, pts=[(u,v,h)]*3
    n=max(_n(pts[0][0],pts[1][0]),_n(pts[1][0],pts[2][0]),_n(pts[0][1],pts[2][1]),2)
    def mix(i,j):
        k=n-i-j
        return tuple((pts[0][q]*k+pts[1][q]*i+pts[2][q]*j)/n for q in range(3))
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat,*[P(s.T(p[0],p[1]),p[2]) for p in (mix(i,j),mix(i+1,j),mix(i,j+1))])
            if i+j<n-1:
                s.B.g.triangle(mat,*[P(s.T(p[0],p[1]),p[2]) for p in (mix(i+1,j),mix(i+1,j+1),mix(i,j+1))])
def SLAB(s,u0,u1,v0,v1,h0,h1,mat="trim"):
    PW(s,u0,u1,v0,v1,h0,h1,mat)
    Q(s,mat,[(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
def GABLE(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.35,mat="roof",gmat="wall"):
    if axis=="u":
        vm=(v0+v1)/2
        Q(s,mat,[(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge)])
        Q(s,mat,[(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge)])
        TRI(s,gmat,[(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge)])
        TRI(s,gmat,[(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge)])
    else:
        um=(u0+u1)/2
        Q(s,mat,[(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge)])
        Q(s,mat,[(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge)])
        TRI(s,gmat,[(u0,v0,eave),(u1,v0,eave),(um,v0,ridge)])
        TRI(s,gmat,[(u1,v1,eave),(u0,v1,eave),(um,v1,ridge)])
def HIP(s,u0,u1,v0,v1,eave,top,inset,over=0.4,mat="roof"):
    u0,u1,v0,v1=u0-over,u1+over,v0-over,v1+over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset
        Q(s,mat,[(u0,v0,eave),(u1,v0,eave),(b,vm,top),(a,vm,top)])
        Q(s,mat,[(u1,v1,eave),(u0,v1,eave),(a,vm,top),(b,vm,top)])
        TRI(s,mat,[(u1,v0,eave),(u1,v1,eave),(b,vm,top)])
        TRI(s,mat,[(u0,v1,eave),(u0,v0,eave),(a,vm,top)])
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset
        Q(s,mat,[(u1,v0,eave),(u1,v1,eave),(um,b,top),(um,a,top)])
        Q(s,mat,[(u0,v1,eave),(u0,v0,eave),(um,a,top),(um,b,top)])
        TRI(s,mat,[(u0,v1,eave),(u1,v1,eave),(um,b,top)])
        TRI(s,mat,[(u1,v0,eave),(u0,v0,eave),(um,a,top)])
def FRUSTUM(s,u0,u1,v0,v1,h0,h1,i0,i1,mat="roof"):
    # one mansard/hip tier: rectangle inset i0 at h0 to inset i1 at h1
    a=[(u0+i0,v0+i0),(u1-i0,v0+i0),(u1-i0,v1-i0),(u0+i0,v1-i0)]
    b=[(u0+i1,v0+i1),(u1-i1,v0+i1),(u1-i1,v1-i1),(u0+i1,v1-i1)]
    for k in range(4):
        Q(s,mat,[(a[k][0],a[k][1],h0),(a[(k+1)%4][0],a[(k+1)%4][1],h0),
                 (b[(k+1)%4][0],b[(k+1)%4][1],h1),(b[k][0],b[k][1],h1)])
def MANSARD(s,u0,u1,v0,v1,eave,mid,top,i_mid,i_top,over=0.3,mat="roof"):
    # steep lower slope, shallow upper slope, flat cap; bracketed cornice
    # band is added by the caller at eave level
    FRUSTUM(s,u0-over,u1+over,v0-over,v1+over,eave,mid,0.0,i_mid+over,mat)
    FRUSTUM(s,u0,u1,v0,v1,mid,top,i_mid,i_top,mat)
    SLAB(s,u0+i_top,u1-i_top,v0+i_top,v1-i_top,top-0.12,top,mat)
def GAMBREL(s,u0,u1,v0,v1,eave,mid,top,axis="u",inset=2.0,over=0.3,mat="roof",gmat="wall"):
    # steep lower + shallow upper slopes; profiled gambrel ends
    if axis=="u":
        vm=(v0+v1)/2
        for sgn,vv in ((-1,v0),(1,v1)):
            Q(s,mat,[(u0-over,vv+sgn*over,eave),(u1+over,vv+sgn*over,eave),
                     (u1+over,vv-sgn*inset,mid),(u0-over,vv-sgn*inset,mid)] if sgn<0 else
                    [(u1+over,vv+sgn*over,eave),(u0-over,vv+sgn*over,eave),
                     (u0-over,vv-sgn*inset,mid),(u1+over,vv-sgn*inset,mid)])
            Q(s,mat,[(u0-over,vv-sgn*inset,mid),(u1+over,vv-sgn*inset,mid),
                     (u1+over,vm,top),(u0-over,vm,top)] if sgn<0 else
                    [(u1+over,vv-sgn*inset,mid),(u0-over,vv-sgn*inset,mid),
                     (u0-over,vm,top),(u1+over,vm,top)])
        for uu in (u0,u1):
            prof=[(vv:=v0,eave),(v0+inset,mid),(vm,top),(v1-inset,mid),(v1,eave)]
            for k in range(4):
                Q(s,gmat,[(uu,prof[k][0],prof[k][1]),(uu,prof[k+1][0],prof[k+1][1]),
                          (uu,vm,eave),(uu,vm,eave)])
    else:
        um=(u0+u1)/2
        for sgn,uu in ((-1,u0),(1,u1)):
            Q(s,mat,[(uu+sgn*over,v1+over,eave),(uu+sgn*over,v0-over,eave),
                     (uu-sgn*inset,v0-over,mid),(uu-sgn*inset,v1+over,mid)] if sgn<0 else
                    [(uu+sgn*over,v0-over,eave),(uu+sgn*over,v1+over,eave),
                     (uu-sgn*inset,v1+over,mid),(uu-sgn*inset,v0-over,mid)])
            Q(s,mat,[(uu-sgn*inset,v1+over,mid),(uu-sgn*inset,v0-over,mid),
                     (um,v0-over,top),(um,v1+over,top)] if sgn<0 else
                    [(uu-sgn*inset,v0-over,mid),(uu-sgn*inset,v1+over,mid),
                     (um,v1+over,top),(um,v0-over,top)])
        for vv in (v0,v1):
            prof=[(u0,eave),(u0+inset,mid),(um,top),(u1-inset,mid),(u1,eave)]
            for k in range(4):
                Q(s,gmat,[(prof[k][0],vv,prof[k][1]),(prof[k+1][0],vv,prof[k+1][1]),
                          (um,vv,eave),(um,vv,eave)])
def BAND(s,u0,u1,v0,v1,h0,h1,mat="trim",off=0.14,sides="NESW"):
    segs=[]
    if "N" in sides: segs.append(((u0,v1),(u1,v1)))
    if "S" in sides: segs.append(((u1,v0),(u0,v0)))
    if "E" in sides: segs.append(((u1,v0),(u1,v1)))
    if "W" in sides: segs.append(((u0,v1),(u0,v0)))
    for p,q in segs:
        n=_n(p[0],q[0]) if p[1]==q[1] else _n(p[1],q[1])
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n)
            b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
            s.B.strip(s.T(*a),s.T(*b),h0,h1,mat,off)
def _outline(kind,w,h0,h1):
    if kind=="arch":
        r=w/2; spring=h1-r; o=[(-.5,h0),(.5,h0),(.5,spring)]
        for i in range(1,9):
            a=math.pi*i/8; o.append((0.5*math.cos(a),spring+r*math.sin(a)))
        o.append((-.5,spring)); return o
    if kind=="gothic":
        return [(-.5,h0),(.5,h0),(.5,h1-w*.55),(0,h1),(-.5,h1-w*.55)]
    if kind=="disc":
        hc=(h0+h1)/2
        return [(0.5*math.cos(2*math.pi*i/16),hc+w/2*math.sin(2*math.pi*i/16)) for i in range(16)]
    return [(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)]
def WIN(s,seg,t,w,h0,h1,kind="rect",mat="accent",trim=True):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    if trim:
        s.B.poly(a,b,t,w+0.24,_outline(kind,w+0.24,h0-0.07,h1+0.09),"trim",0.13)
    s.B.poly(a,b,t,w,_outline(kind,w,h0,h1),mat,0.17)
    if kind in ("rect","arch","gothic") and w>0.5:
        s.B.poly(a,b,t,0.07,[(-.5,h0),(.5,h0),(.5,h1-w*0.25),(-.5,h1-w*0.25)],"trim",0.20)
        mid=(h0+h1)/2
        s.B.poly(a,b,t,w,[(-.5,mid-0.035),(.5,mid-0.035),(.5,mid+0.035),(-.5,mid+0.035)],"trim",0.20)
    if kind=="disc":
        hc=(h0+h1)/2
        s.B.poly(a,b,t,0.07,[(-.5,h0+0.08),(.5,h0+0.08),(.5,h1-0.08),(-.5,h1-0.08)],"trim",0.20)
        s.B.poly(a,b,t,w*0.84,[(-.5,hc-0.035),(.5,hc-0.035),(.5,hc+0.035),(-.5,hc+0.035)],"trim",0.20)
def DOOR(s,seg,t,w,h0,h1,mat="accent",double=False,transom=True):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.26,[(-.5,h0-0.05),(.5,h0-0.05),(.5,h1+0.1),(-.5,h1+0.1)],"trim",0.13)
    s.B.poly(a,b,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,0.17)
    s.B.poly(a,b,t,w*0.66,[(-.5,h1-0.95),(.5,h1-0.95),(.5,h1-0.2),(-.5,h1-0.2)],"trim",0.20)
    if double:
        s.B.poly(a,b,t,0.08,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",0.20)
    if transom:  # transom light above
        s.B.poly(a,b,t,w,[(-.5,h1+0.16),(.5,h1+0.16),(.5,h1+0.52),(-.5,h1+0.52)],mat,0.17)
def DORMER(s,u,v,face,h_base,w=1.1,h=1.5,depth=1.5,mat="accent",shed=False):
    # gable (or shallow shed) dormer; face = direction window faces
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*depth
        PW(s,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,"wall",
           sides="EW"+("S" if face=="S" else "N"))
        if shed:
            Q(s,"roof",[(u-w/2-0.12,v,h_base+h),(u+w/2+0.12,v,h_base+h),
                        (u+w/2+0.12,v1,h_base+h+0.45),(u-w/2-0.12,v1,h_base+h+0.45)])
        else:
            GABLE(s,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis="v",over=0.12)
        WIN(s,((u-w/2,v),(u+w/2,v)),0.5,w*0.6,h_base+0.22,h_base+h-0.12,mat=mat)
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*depth
        PW(s,min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,"wall",
           sides="NS"+("W" if face=="W" else "E"))
        if shed:
            Q(s,"roof",[(u,v-w/2-0.12,h_base+h),(u,v+w/2+0.12,h_base+h),
                        (u1,v+w/2+0.12,h_base+h+0.45),(u1,v-w/2-0.12,h_base+h+0.45)])
        else:
            GABLE(s,min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis="u",over=0.12)
        WIN(s,((u,v-w/2),(u,v+w/2)),0.5,w*0.6,h_base+0.22,h_base+h-0.12,mat=mat)
def BRACKETS(s,seg,h,n=10,mat="trim"):
    a,b=seg
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.1,u+0.1,v-0.1,v+0.1,h-0.45,h,mat=mat)
# Stage-5 fix (judge HELD 2.90): nave sides opened with tall narrow arched
# windows per bay between wooden pilasters with corbel strips; clock faces,
# belfry openings and front-gable rosette added proud of the walls; spire
# slimmed and heightened over the clock tower; parish hall subordinated
# (lower, plainer, clearly secondary merged mass); side chapel arched
# entrance with rosette/corbel table and narthex clarified.
def stage1(s):
    C(s,-0.4,9.3)
    PW(s,-6.2,5.4,-1.0,19.6,0,7.8)                          # six-bayed nave
    GABLE(s,-6.2,5.4,-1.0,19.6,7.8,11.8,axis="v",over=0.4)
    C(s,-6.4,-1.2)
    PW(s,-8.8,-4.0,-3.6,1.2,0,12.6)                         # clock tower LEFT of entrance (tripartite facade, photo c-5), within footprint west strip
    C(s,8.0,2.8)
    PW(s,5.4,10.6,-0.6,6.2,0,4.3)                           # side chapel, lowered
    GABLE(s,5.4,10.6,-0.6,6.2,4.3,6.4,axis="u",over=0.35)
    C(s,-0.4,-2.3)
    PW(s,-2.8,2.0,-3.6,-1.0,0,3.9)                          # narthex / projecting central entrance
    GABLE(s,-2.8,2.0,-3.6,-1.0,3.9,5.5,axis="v",over=0.3)
    C(s,1.6,-13.4)
    # stage-9: parish hall further subordinated — shortened/narrowed within
    # the merged footprint, eave 2.7->2.3, ridge 4.0->3.3, wider gap to nave
    PW(s,-5.4,8.6,-16.8,-10.0,0,2.3)
    GABLE(s,-5.4,8.6,-16.8,-10.0,2.3,3.3,axis="u",over=0.3)
def stage2(s):
    C(s,-0.4,9.3)
    # tall narrow arched nave windows, six bays each side, pilasters between
    for v in (2.2,5.4,8.6,11.8,15.0,18.0):
        WIN(s,((5.4,-1.0),(5.4,19.6)),(v+1.0)/20.6,1.35,2.0,6.9,kind="arch")
        WIN(s,((-6.2,19.6),(-6.2,-1.0)),(19.6-v)/20.6,1.35,2.0,6.9,kind="arch")
    for v in (0.6,3.8,7.0,10.2,13.4,16.6,19.2):
        s.box(5.3,5.74,v-0.28,v+0.28,0,7.8,mat="trim")
        s.box(-6.54,-6.1,v-0.28,v+0.28,0,7.8,mat="trim")
    # tripartite front: rosette in gable, arched entrance, flanking arches
    WIN(s,((-6.2,-1.0),(5.4,-1.0)),0.5,1.7,8.1,9.8,kind="disc")
    WIN(s,((-6.2,-1.0),(5.4,-1.0)),(3.2+6.2)/11.6,1.25,2.2,6.6,kind="arch")
    C(s,-0.4,-2.3)
    WIN(s,((-2.8,-3.6),(2.0,-3.6)),0.5,1.9,0.15,3.7,kind="arch")
    WIN(s,((-2.8,-3.6),(2.0,-3.6)),0.5,0.95,4.15,5.1,kind="disc")
    s.steps(((-2.8,-3.6),(2.0,-3.6)),0.5,w=2.6,top=0.45,n=3)
    # side chapel: arched entrance, rosette above, arched side windows
    C(s,8.0,2.8)
    WIN(s,((10.6,-0.6),(10.6,6.2)),0.5,2.2,0.15,4.1,kind="arch")
    WIN(s,((10.6,-0.6),(10.6,6.2)),0.5,1.3,4.85,6.15,kind="disc")
    for u in (6.8,9.2):
        WIN(s,((5.4,6.2),(10.6,6.2)),(u-5.4)/5.2,1.1,1.4,4.0,kind="arch")
        WIN(s,((5.4,-0.6),(10.6,-0.6)),(u-5.4)/5.2,1.1,1.4,4.0,kind="arch")
    # tower: distinct shaft / clock / belfry stages, tall slender spire
    # (stage-9: spire r 2.1->1.5 and 6.6->8.35 m tall over a square
    # belfry stage with arched openings on all faces, photo c-5)
    C(s,-6.4,-1.2)
    WIN(s,((-8.8,1.2),(-8.8,-3.6)),0.5,1.55,9.0,10.55,kind="disc")   # clock stage
    WIN(s,((-8.8,-3.6),(-4.0,-3.6)),0.5,1.55,9.0,10.55,kind="disc")
    WIN(s,((-4.0,1.2),(-8.8,1.2)),0.5,1.55,9.0,10.55,kind="disc")
    WIN(s,((-4.0,-3.6),(-4.0,1.2)),0.5,1.55,9.0,10.55,kind="disc")
    for v in (-2.6,-1.2,0.2):
        WIN(s,((-8.8,1.2),(-8.8,-3.6)),(1.2-v)/4.8,0.85,5.4,8.2,kind="arch")
    for u in (-7.6,-5.2):
        WIN(s,((-8.8,-3.6),(-4.0,-3.6)),(u+8.8)/4.8,0.85,5.4,8.2,kind="arch")
    s.box(-9.1,-3.7,-3.9,1.5,12.6,13.0,mat="trim")           # corbelled tower cap
    FRUSTUM(s,-9.0,-3.8,-3.8,1.4,13.0,14.2,0.0,1.1,mat="roof")  # flared skirt below belfry
    PW(s,-7.7,-5.1,-2.5,0.1,14.2,16.4)                      # belfry stage
    for u in (-7.7,-5.1):
        for v in (-2.5,0.1): s.box(u-0.22,u+0.22,v-0.22,v+0.22,14.2,16.4,mat="trim")
    WIN(s,((-7.7,0.1),(-7.7,-2.5)),0.5,1.0,14.55,16.15,kind="arch")
    WIN(s,((-7.7,-2.5),(-5.1,-2.5)),0.5,1.0,14.55,16.15,kind="arch")
    WIN(s,((-5.1,-2.5),(-5.1,0.1)),0.5,1.0,14.55,16.15,kind="arch")
    WIN(s,((-5.1,0.1),(-7.7,0.1)),0.5,1.0,14.55,16.15,kind="arch")
    s.box(-8.0,-4.8,-2.8,0.4,16.4,16.85,mat="trim")          # belfry cornice
    s.cone(-6.4,-1.2,1.5,16.85,25.2,seg=8)                   # tall slender spire
    s.box(-6.48,-6.32,-1.28,-1.12,25.0,25.9,mat="accent")
    # parish hall: plain, fewer, smaller windows (secondary merged mass)
    C(s,1.6,-13.4)
    for u in (-1.5,4.5):
        WIN(s,((-5.4,-16.8),(8.6,-16.8)),(u+5.4)/14.0,0.95,0.8,1.95,mat="roof")
    WIN(s,((8.6,-16.8),(8.6,-10.0)),0.5,0.95,0.8,1.95,mat="roof")
    DOOR(s,((-5.4,-10.0),(8.6,-10.0)),0.5,1.15,0.12,2.05,mat="roof",transom=False)
def stage3(s):
    C(s,-0.4,9.3)
    BAND(s,-6.2,5.4,-1.0,19.6,7.15,7.82,mat="trim",off=0.15)  # corbel table
    BRACKETS(s,((5.78,-0.8),(5.78,19.4)),7.15,n=21)
    BRACKETS(s,((-6.58,19.4),(-6.58,-0.8)),7.15,n=21)
    BAND(s,-6.2,5.4,-1.0,19.6,0,0.75,mat="roof",off=0.11)
    C(s,-6.4,-1.2)
    BAND(s,-8.8,-4.0,-3.6,1.2,8.55,8.85,mat="trim",off=0.13)   # below clock stage
    BAND(s,-8.8,-4.0,-3.6,1.2,11.85,12.2,mat="trim",off=0.13)  # above clock stage
    BAND(s,-8.8,-4.0,-3.6,1.2,0,0.75,mat="roof",off=0.11)
    C(s,8.0,2.8)
    BAND(s,5.4,10.6,-0.6,6.2,3.95,4.32,mat="trim",off=0.13)   # chapel corbel table
    BRACKETS(s,((10.85,-0.4),(10.85,6.0)),3.95,n=7)
def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 7.8m/ridge 11.8m, clock tower 13.0m/belfry 16.85m/spire 25.9m from photo proportions; white clapboard, dark roof; parish hall merged mass modelled subordinate; no Overture height for named footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
