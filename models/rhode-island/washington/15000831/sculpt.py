#!/usr/bin/env python3
"""Ram Point (Main House) (15000831), Westerly, Washington County, RI.
Evidence: Main house ca.1903 Colonial Revival wood-shingled summer residence: 3-bay x 2-bay 2-storey gambrel main block, 2-storey gambrel ell off rear, faces NW to Pawcatuck River, fieldstone foundation, cedar shingle walls/roof, shallow shed dormers, three brick chimneys (Section 7).
Evidence: Deep front porch recessed under roof across NW front, square shingled columns on fieldstone piers with shingled parapet, wraps NE (open front/screened back, sleeping porch above) and SW (enclosed sunroom, hipped roof); centre entrance with sidelights, 6/6 sash, tall arched stair window rear.
Evidence: Rear photo in Text PDF viewed: gambrel main block, ell, arched landing window, shutters. Carriage/boat/play/well houses and potting shed not modelled.
Match: REASSIGNED within estate: candidates score 0 (NRHP point at estate south). Chosen 846a7265 v2 area 238.7m2 dist 64.9m, largest/northernmost footprint at northern end of peninsula where main house sits, main+ell plan; rejected 78a7d548 (53m2 small outbuilding east) and 1e26f2f7 (87.3m2 SE, carriage-house scale/position). Identity convergent by position/size/plan, flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 35 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="15000831"; NAME="Ram Point (Main House)"; GERS="846a7265-e5e7-41f7-b68e-153422358fcb"
ANG=35; EAVE=6.2; TOTAL=9.8
WALL=[0.52, 0.46, 0.39]; ROOF=[0.42, 0.38, 0.33]; ACCENT=[0.20, 0.24, 0.20]; TEXTURE="shingle"
ANCHOR=(-71.82925814, 41.33771937)
FOOTPRINTS=[
 {'gersId': '846a7265-e5e7-41f7-b68e-153422358fcb', 'version': 2, 'outline': [[-71.829339, 41.3378], [-71.8294081, 41.3376186], [-71.8293026, 41.337596], [-71.8292559, 41.3377184], [-71.8291761, 41.3377013], [-71.8291512, 41.3377666], [-71.8292149, 41.3377803], [-71.8292173, 41.3377738], [-71.829339, 41.3378]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000893e2e313f551c05e4bc8073dab44406622b60515f551c0bac2161637ab4440385f364b13f551c055a1815836ab4440f7a0568712f551c0f4a0455b3aab4440fd07a23811f551c089a8d3cb39ab44401bdc31d010f551c02f579aef3bab4440c7365fdb11f551c0d5dd86623cab4440c13170e511f551c00b39002c3cab44400893e2e313f551c05e4bc8073dab4440",-71.82925814,41.33771937)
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
# Stage-5 fix (judge HELD 2.80): true gambrel profiles with legible ends on
# main block and ell; recessed wraparound front porch (square shingled
# columns on fieldstone piers, shingled parapet, hipped SW sunroom);
# regular 6/6 sash with shutters, centre entrance with sidelights, tall
# arched rear stair window; weathered cedar-shingle walls/roof, fieldstone
# foundation, brick-tone chimneys, shallow shed dormers (not pointed).
def _shuttered(s,seg,t,w,h0,h1):
    WIN(s,seg,t,w,h0,h1)
    a,b=seg; L=((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5
    for sgn in (-1,1):
        tt=t+sgn*(w/2+0.34)/L
        u=a[0]+(b[0]-a[0])*tt; v=a[1]+(b[1]-a[1])*tt
        s.box(u-0.17,u+0.17,v-0.17,v+0.17,h0,h1,mat="accent")
def stage1(s):
    C(s,-7.5,1.0)
    PW(s,-15.0,0.0,-6.0,8.0,0,6.2)
    GAMBREL(s,-15.0,0.0,-6.0,8.0,6.2,8.15,9.8,axis="u",inset=3.1,over=0.35)
    # trim outline tracing the gambrel profile on both ends, so the
    # broken gambrel ends read instead of hip-like slabs
    for uu in (-15.22,0.22):
        prof=[(-6.0,6.2),(-2.9,8.15),(1.0,9.8),(4.9,8.15),(8.0,6.2)]
        for k in range(len(prof)-1):
            (v0,h0),(v1,h1)=prof[k],prof[k+1]
            for j in range(6):
                vv=v0+(v1-v0)*(j+0.5)/6; hh=h0+(h1-h0)*(j+0.5)/6
                s.box(uu-0.11,uu+0.11,vv-0.27,vv+0.27,hh-0.09,hh+0.09,mat="trim")
    C(s,4.75,-1.25)
    PW(s,0.0,9.5,-5.5,3.0,0,5.8)
    GAMBREL(s,0.0,9.5,-5.5,3.0,5.8,7.65,9.0,axis="u",inset=2.6,over=0.35)
def stage2(s):
    C(s,-7.5,1.0)
    # recessed front porch across NW front (+v), wrapping NE/SW
    # deep recessed porch brought forward: square shingled columns on
    # fieldstone piers at the front edge, shingled parapet between them
    # (centre gap for the entrance steps), porch floor and roof carried
    # on the columns -- not a floating deck on stub piers
    SLAB(s,-15.4,0.4,8.0,11.6,0.32,0.58,mat="trim")               # porch floor
    for u in (-14.6,-11.0,-7.5,-4.0,-0.4):
        s.box(u-0.55,u+0.55,10.85,11.75,0,0.95,mat="roof")        # fieldstone pier
        s.box(u-0.31,u+0.31,11.0,11.62,0.95,3.85,mat="wall")       # square shingled column
        s.box(u-0.42,u+0.42,10.92,11.7,3.55,3.85,mat="trim")       # column capital
        s.box(u-0.42,u+0.42,10.92,11.7,0.95,1.28,mat="trim")      # column base
    SLAB(s,-15.4,-8.7,11.05,11.6,0.58,1.38,mat="wall")            # shingled parapet, west run
    SLAB(s,-6.3,0.4,11.05,11.6,0.58,1.38,mat="wall")              # shingled parapet, east run
    s.box(-15.4,-8.7,10.98,11.68,1.38,1.56,mat="trim")            # parapet caps
    s.box(-6.3,0.4,10.98,11.68,1.38,1.56,mat="trim")
    for uu in (-15.15,0.15):                                       # parapet returns (wrap)
        SLAB(s,uu-0.28,uu+0.28,8.2,11.6,0.58,1.38,mat="wall")
        s.box(uu-0.36,uu+0.36,8.2,11.68,1.38,1.56,mat="trim")
    Q(s,"roof",[(-15.7,7.8,4.35),(0.7,7.8,4.35),(0.7,11.95,3.88),(-15.7,11.95,3.88)])  # 1-storey porch roof, upper sash visible above
    s.box(-15.7,0.7,11.72,11.98,3.62,3.92,mat="trim")             # porch roof fascia
    s.steps(((-15.0,11.6),(0.0,11.6)),0.5,w=2.4,top=0.58,n=3)
    # centre entrance with sidelights; shuttered 6/6 sash both floors
    DOOR(s,((-15.0,8.0),(0.0,8.0)),0.5,1.55,0.15,3.45,transom=False)
    for u in (-8.75,-6.25): WIN(s,((-15.0,8.0),(0.0,8.0)),(u+15.0)/15.0,0.55,0.7,3.3)
    for u in (-12.4,-10.2,-4.8,-2.6):
        _shuttered(s,((-15.0,8.0),(0.0,8.0)),(u+15.0)/15.0,1.15,1.15,3.4)
    for u in (-12.4,-10.2,-7.5,-4.8,-2.6):
        _shuttered(s,((-15.0,8.0),(0.0,8.0)),(u+15.0)/15.0,1.1,4.3,5.78)
    # SW enclosed sunroom, hipped roof, glazed
    PW(s,-18.2,-15.0,-2.0,8.0,0,3.4)
    HIP(s,-18.2,-15.0,-2.0,8.0,3.4,4.7,1.2)
    for v in (0.5,3.5,6.5): WIN(s,((-18.2,8.0),(-18.2,-2.0)),(8.0-v)/10.0,1.6,0.85,3.1)
    for u in (-17.4,-16.0): WIN(s,((-18.2,8.0),(-15.0,8.0)),(u+18.2)/3.2,1.1,0.85,3.1)
    # NE sleeping porch above screened porch
    PW(s,0.0,3.2,3.0,8.0,3.1,6.0)
    SLAB(s,-0.2,3.4,2.8,8.4,6.0,6.35,mat="roof")
    for v in (4.2,6.2): WIN(s,((3.2,3.0),(3.2,8.0)),(v-3.0)/5.0,1.35,3.7,5.7)
    # rear: shuttered sash + tall arched stair window
    for u in (-12.4,-10.2,-4.8,-2.6):
        _shuttered(s,((-15.0,-6.0),(0.0,-6.0)),(u+15.0)/15.0,1.1,1.0,3.65)
        _shuttered(s,((-15.0,-6.0),(0.0,-6.0)),(u+15.0)/15.0,1.05,4.15,5.9)
    WIN(s,((-15.0,-6.0),(0.0,-6.0)),0.5,1.3,3.2,6.15,kind="arch")
    DOOR(s,((-15.0,-6.0),(0.0,-6.0)),0.5,1.3,0.15,3.0)
    # shallow shed dormers on the gambrel slopes
    for u in (-12.0,-7.5,-3.0): DORMER(s,u,7.55,"N",6.6,w=1.8,h=1.1,depth=1.8,shed=True)
    for u in (-12.0,-3.0): DORMER(s,u,-5.55,"S",6.6,w=1.8,h=1.1,depth=1.8,shed=True)
    C(s,4.75,-1.25)
    for u in (2.5,5.5,8.0):
        _shuttered(s,((0.0,-5.5),(9.5,-5.5)),u/9.5,1.1,1.0,3.5)
        _shuttered(s,((0.0,-5.5),(9.5,-5.5)),u/9.5,1.05,3.95,5.5)
        _shuttered(s,((0.0,3.0),(9.5,3.0)),u/9.5,1.1,1.0,3.5)
    for v in (-3.5,0.5):
        _shuttered(s,((9.5,-5.5),(9.5,3.0)),(v+5.5)/8.5,1.05,1.0,3.5)
        _shuttered(s,((9.5,-5.5),(9.5,3.0)),(v+5.5)/8.5,1.0,3.95,5.5)
    for u in (2.8,6.8): DORMER(s,u,-5.05,"S",6.15,w=1.6,h=1.05,depth=1.6,shed=True)
    s.chimney(-11.5,1.0,7.8,10.6,w=0.95,mat="roof"); s.chimney(-3.5,1.0,7.8,10.6,w=0.95,mat="roof")
    s.chimney(6.5,-1.2,7.2,9.8,w=0.9,mat="roof")
def stage3(s):
    C(s,-7.5,1.0)
    BAND(s,-15.0,0.0,-6.0,8.0,0,0.8,mat="roof",off=0.12)      # fieldstone foundation
    BAND(s,-15.0,0.0,-6.0,8.0,5.88,6.22,mat="trim",off=0.12)
    C(s,4.75,-1.25)
    BAND(s,0.0,9.5,-5.5,3.0,0,0.75,mat="roof",off=0.11)
    BAND(s,0.0,9.5,-5.5,3.0,5.5,5.82,mat="trim",off=0.11)
def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/gambrel top 9.8m from 2 storeys + gambrel in rear photo; weathered cedar shingle walls/roof, fieldstone foundation; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
