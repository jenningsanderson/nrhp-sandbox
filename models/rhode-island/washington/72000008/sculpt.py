#!/usr/bin/env python3
"""Babcock-Smith House (72000008), Westerly, Washington County, RI.
Evidence: c.1750 timber-frame clapboard 2.5-storey house on stone basement, large central stone chimney, wood-shingle gambrel roof brought down east over rear lean-to/saltbox, c.1848 ell north flush with entrance front, ell central chimney (Section 7).
Evidence: Main 5-bay front, ell extends N-S elevation by four bays, imposing centre doorway with fluted Tuscan pilasters/broken-scroll pediment, ell Greek Revival doorway, modillioned cornice, 9/9 sash, heavy window caps. Photos viewed: front main+lower ell, SE saltbox rear.
Match: REASSIGNED by plan: rejected top 487f267e score 30.8 dist 9.2m (20.4x14.3m E-W block, wrong axis) for 77ab600c score 29.1 dist 10.9m area 212.0m2 whose 21.5m N-S plan = 5-bay main (south, deeper) + 4-bay narrower ell (north) flush west front, exactly as described. Identity convergent by plan, flagged unsure-match.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="72000008"; NAME="Babcock-Smith House"; GERS="77ab600c-75a5-4350-b0e8-b30d592aa4ca"
ANG=0; EAVE=6.6; TOTAL=10.4
# stage-9: roof lightened from near-black slab to weathered wood-shingle
# gray-brown; glazing/doors moved to the (darkened) accent so they stay dark
WALL=[0.94, 0.92, 0.87]; ROOF=[0.52, 0.49, 0.44]; ACCENT=[0.38, 0.36, 0.33]; TEXTURE="clapboard"
ANCHOR=(-71.81992657, 41.37139425)
FOOTPRINTS=[
 {'gersId': '77ab600c-75a5-4350-b0e8-b30d592aa4ca', 'version': 1, 'outline': [[-71.8200138, 41.3714795], [-71.819996, 41.3712899], [-71.8198543, 41.3712974], [-71.8198647, 41.3714083], [-71.8199116, 41.3714059], [-71.819919, 41.3714845], [-71.8200138, 41.3714795]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003251291b7bf451c035d1e7a38caf444074b680d07af451c0e5ea6c6d86af44400a7f2b7e78f451c0800b57ac86af44404569caa978f451c042fba24e8aaf44401be7806e79f451c04e05813a8aaf44409e978a8d79f451c0473cd9cd8caf44403251291b7bf451c035d1e7a38caf4440",-71.81992657,41.37139425)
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
# Stage-5 fix (judge HELD 2.80): gambrel roof brought down on the east over
# the rear lean-to (saltbox profile), ell roof lower and distinct; flush
# west front restored as 5 bays (main) + 4 bays (ell) of regular 9/9 sash
# with heavy caps and modillioned cornice; centre doorway with Tuscan
# pilasters and broken-scroll pediment, ell Greek Revival doorway, stone
# basement and stone central chimney.  Identity remains provisional
# (unsure-match) per README; footprint/anchor unchanged.
# Roof profile (u,h): west eave -> gambrel break -> ridge -> long east
# saltbox slope over the lean-to.
# stage-9 profile: upper slope re-pitched from over-flat (~16 deg) to a
# shallow gambrel (~26 deg, ridge 9.6->10.4, break lowered/inboard), east
# side straightened into one long rear lean-to/saltbox slope (photo 1)
PROF=[(-6.85,6.35),(-4.9,8.15),(-0.3,10.4),(3.2,6.2),(6.3,2.9)]  # projecting west eave, steep gambrel lower slope, shallow upper, long east saltbox slope
def stage1(s):
    C(s,-0.3,-5.0)
    PW(s,-6.0,5.4,-11.5,1.5,0,6.6)
    PW(s,3.2,6.0,-10.8,0.8,0,3.1,sides="NES")               # east lean-to walls
    for k in range(len(PROF)-1):
        (u0,h0),(u1,h1)=PROF[k],PROF[k+1]
        Q(s,"roof",[(u0,-11.8,h0),(u0,1.8,h0),(u1,1.8,h1),(u1,-11.8,h1)])
    for vv in (-11.5,1.5):                                   # profiled gambrel/saltbox ends
        for k in range(len(PROF)-1):
            (u0,h0),(u1,h1)=PROF[k],PROF[k+1]
            Q(s,"wall",[(u0,vv,h0),(u1,vv,h1),(-0.3,vv,6.6),(-0.3,vv,6.6)])
    # trim outline tracing the gambrel-over-saltbox profile on both ends
    for vv in (-11.72,1.72):
        for k in range(len(PROF)-1):
            (u0,h0),(u1,h1)=PROF[k],PROF[k+1]
            for j in range(7):
                uu=u0+(u1-u0)*(j+0.5)/7; hh=h0+(h1-h0)*(j+0.5)/7
                s.box(uu-0.18,uu+0.18,vv-0.11,vv+0.11,hh-0.07,hh+0.07,mat="trim")
    # projecting gambrel eaves legible from the west front: fascia
    # at the eave, a batten line at the gambrel break, ridge cap
    # (stage-9: trim thinned so the roof no longer reads as a heavy slab)
    s.box(-6.95,-6.6,-11.9,1.9,6.08,6.4,mat="trim")
    s.box(-5.06,-4.74,-11.85,1.85,8.02,8.3,mat="trim")
    s.box(-0.52,-0.08,-11.85,1.85,10.32,10.56,mat="trim")
    C(s,-2.9,5.75)
    PW(s,-6.6,0.8,1.5,10.0,0,5.6)                           # c.1848 ell, flush west front
    GABLE(s,-6.6,0.8,1.5,10.0,5.6,7.9,axis="v",over=0.45)
def stage2(s):
    C(s,-0.3,-5.0)
    # west front, main 5 bays: 9/9 sash, heavy caps, centre pediment doorway
    for v in (-10.0,-7.6,-2.8,-0.4):
        WIN(s,((-6.0,-11.5),(-6.0,1.5)),(v+11.5)/13.0,1.15,1.35,3.6,mat="accent")
        WIN(s,((-6.0,-11.5),(-6.0,1.5)),(v+11.5)/13.0,1.15,4.5,6.25,mat="accent")
        s.box(-6.32,-5.98,v-0.8,v+0.8,3.6,3.85,mat="trim")
        s.box(-6.32,-5.98,v-0.8,v+0.8,6.25,6.5,mat="trim")
    WIN(s,((-6.0,-11.5),(-6.0,1.5)),0.5,1.15,4.5,6.25,mat="accent")
    DOOR(s,((-6.0,-11.5),(-6.0,1.5)),0.5,1.55,0.15,3.9,mat="accent")
    for v in (-6.55,-3.45):                                  # fluted Tuscan pilasters
        s.box(-6.5,-6.05,v-0.26,v+0.26,0.15,3.95,mat="trim")
        s.box(-6.58,-6.0,v-0.36,v+0.36,3.95,4.2,mat="trim")
    s.box(-6.85,-5.9,-6.9,-3.1,4.2,4.5,mat="trim")          # entablature
    Q(s,"trim",[(-6.85,-6.9,4.5),(-5.9,-6.9,4.5),(-5.9,-5.35,5.35),(-6.85,-5.35,5.35)])
    Q(s,"trim",[(-6.85,-3.1,4.5),(-5.9,-3.1,4.5),(-5.9,-4.65,5.35),(-6.85,-4.65,5.35)])
    s.box(-6.7,-6.05,-5.35,-4.65,4.5,5.15,mat="trim")       # broken-scroll centre block
    s.steps(((-6.0,-11.5),(-6.0,1.5)),0.5,w=2.2,top=0.4,n=3)
    # ends + rear saltbox lean-to openings
    for u in (-3.8,0.0,3.8):
        WIN(s,((-6.0,-11.5),(5.4,-11.5)),(u+6.0)/11.4,1.05,1.2,3.8,mat="accent")
        WIN(s,((-6.0,-11.5),(5.4,-11.5)),(u+6.0)/11.4,1.05,4.4,6.3,mat="accent")
    WIN(s,((-6.0,-11.5),(5.4,-11.5)),0.5,0.85,7.0,8.5,mat="accent")
    for v in (-8.5,-5.0,-1.5):
        WIN(s,((6.0,-10.8),(6.0,0.8)),(v+10.8)/11.6,1.05,0.95,2.85,mat="accent")
    DOOR(s,((6.0,-10.8),(6.0,0.8)),0.5,1.25,0.1,2.9,mat="accent",transom=False)
    s.chimney(-0.3,-5.0,8.6,11.5,w=1.5,mat="accent")        # large central stone chimney
    C(s,-2.9,5.75)
    # ell west front, 4 bays + Greek Revival doorway
    for v in (3.2,5.3,8.6):
        WIN(s,((-6.6,1.5),(-6.6,10.0)),(v-1.5)/8.5,1.05,1.05,3.55,mat="accent")
        WIN(s,((-6.6,1.5),(-6.6,10.0)),(v-1.5)/8.5,1.05,3.95,5.35,mat="accent")
        s.box(-6.92,-6.58,v-0.72,v+0.72,3.55,3.78,mat="trim")
    DOOR(s,((-6.6,1.5),(-6.6,10.0)),(7.0-1.5)/8.5,1.35,0.15,3.55,mat="accent")
    for v in (6.15,7.85): s.box(-7.05,-6.62,v-0.24,v+0.24,0.15,3.7,mat="trim")
    s.box(-7.15,-6.55,5.9,8.1,3.7,4.05,mat="trim")
    for u in (-4.8,-2.4,0.0):
        WIN(s,((-6.6,10.0),(0.8,10.0)),(u+6.6)/7.4,1.0,1.1,3.5,mat="accent")
        WIN(s,((-6.6,10.0),(0.8,10.0)),(u+6.6)/7.4,1.0,3.95,5.3,mat="accent")
    for v in (3.5,6.0,8.5):
        WIN(s,((0.8,1.5),(0.8,10.0)),(v-1.5)/8.5,1.0,1.1,3.5,mat="accent")
    s.chimney(-2.9,5.8,6.4,9.0,w=0.85,mat="accent")
def stage3(s):
    C(s,-0.3,-5.0)
    BAND(s,-6.0,5.4,-11.5,1.5,0,0.85,mat="accent",off=0.12)  # stone basement
    BAND(s,-6.0,5.4,-11.5,1.5,6.22,6.62,mat="trim",off=0.15) # modillioned cornice
    BRACKETS(s,((-6.38,-11.3),(-6.38,1.3)),6.22,n=17)
    C(s,-2.9,5.75)
    BAND(s,-6.6,0.8,1.5,10.0,0,0.75,mat="accent",off=0.11)
    BAND(s,-6.6,0.8,1.5,10.0,5.28,5.62,mat="trim",off=0.13)
def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.6m/gambrel-saltbox 10.4m, ell eave 5.6m from 2.5/2 storeys in front photo; white clapboard, weathered wood-shingle roof, stone basement/chimney; Overture ML height 5.05m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
