#!/usr/bin/env python3
"""Anthony-Kinney Farm (Kinney Bungalow) (13000178), Narragansett, Washington County, RI.
Evidence: East Indian-style Bungalow (1900-01) principal building: rectangular 2-storey 60x42ft, facing north, hip-on-hip roof, external cobblestone chimney centred on east elevation, low granite foundation (Section 7).
Evidence: Second storey 4ft overhang on chamfered posts/granite footings forming broad veranda; shingled first-storey walls, north double-leaf entry flanked by full-length windows, second-floor low balustrade wall with large square paired 4/4 windows, clock centred in north balustrade, louvre banks above windows to roof, wide eaves/projecting rafters, asphalt shingles.
Evidence: Photo in Text PDF viewed: veranda posts, glazed upper band, wide hip roof. Farmhouse north across driveway, barn complex west, outhouse not modelled (complex, matched building only).
Match: REASSIGNED by name: candidates at NRHP point (-71.480763,41.411806) are ~550m north of the farmstead (faac8511/bfc6b266 polygon-overlap only, rejected). Named Overture footprint 477fdc3a 'Kinney Bungalow' v3 area 475.5m2 at 41.40687,-71.47919, south of farmhouse across driveway as described, 25.2x19.0m rectangle incl. veranda/terrace vs documented 18.3x12.8m core. Identity confident by name/position; footprint too-big (terrace included).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="13000178"; NAME="Anthony-Kinney Farm (Kinney Bungalow)"; GERS="477fdc3a-5a27-4b2c-8564-e12428be980f"
ANG=-4; EAVE=6.0; TOTAL=9.3
WALL=[0.84, 0.80, 0.72]; ROOF=[0.42, 0.40, 0.36]; ACCENT=[0.46, 0.39, 0.31]; TEXTURE="shingle"
ANCHOR=(-71.47919060, 41.40686920)
FOOTPRINTS=[
 {'gersId': '477fdc3a-5a27-4b2c-8564-e12428be980f', 'version': 3, 'outline': [[-71.4793329, 41.4069624], [-71.4793488, 41.4067918], [-71.4790483, 41.406776], [-71.4790324, 41.4069466], [-71.4793329, 41.4069624]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006659e663adde51c0d0590b5817b444401ed896a6adde51c0f7a3f2c011b44440156d33baa8de51c01b66683c11b444405cee8277a8de51c0f41b81d316b444406659e663adde51c0d0590b5817b44440",-71.47919060,41.40686920)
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
# Stage-5 fix (judge HELD 2.70): modelled core shrunk to the documented
# 60x42 ft (18.3x12.8 m) rectangle centred in the terrace-inclusive
# footprint; veranda is only the 4 ft (1.22 m) overhang zone, posts
# attached under the overhang on granite footings; hip-on-hip roof with
# wide eaves/rafter tails; cobblestone chimney on the exterior east face;
# north entry + full-length windows, balustrade, centred clock, regular
# paired 4/4 upper windows with louvre banks; shingled lower / pale upper /
# granite foundation differentiated.
def stage1(s):
    C(s,0,0)
    PW(s,-7.93,7.93,-5.18,5.18,0,3.4,mat="accent")        # shingled first storey, inset 4 ft
    PW(s,-9.15,9.15,-6.4,6.4,3.4,6.0)                     # overhanging glazed upper storey, lowered
    SLAB(s,-9.15,9.15,-6.4,6.4,3.22,3.42,mat="trim")      # overhang soffit plate
    # hip-on-hip in documented tiers: wide shallow lower hip skirt
    # (truncated, not run to a ridge), inset louvre clerestory band,
    # then the smaller upper hip -- no single dominant slab
    FRUSTUM(s,-10.1,10.1,-7.35,7.35,6.0,7.15,0.0,2.5)
    PW(s,-7.0,7.0,-4.25,4.25,7.15,7.68,mat="roof")        # louvre clerestory between tiers
    HIP(s,-7.0,7.0,-4.25,4.25,7.68,9.3,3.1,over=0.55)     # upper hip tier
def stage2(s):
    C(s,0,0)
    # chamfered veranda posts directly under the overhang, granite footings
    for u in (-8.85,-6.3,-3.75,-1.25,1.25,3.75,6.3,8.85):
        s.column(u,6.1,0.45,3.35,r=0.17); s.column(u,-6.1,0.45,3.35,r=0.17)
        s.box(u-0.34,u+0.34,5.76,6.44,0,0.45,mat="roof"); s.box(u-0.34,u+0.34,-6.44,-5.76,0,0.45,mat="roof")
    for v in (-4.1,-2.05,0.0,2.05,4.1):
        s.column(8.85,v,0.45,3.35,r=0.17); s.column(-8.85,v,0.45,3.35,r=0.17)
        s.box(8.51,9.19,v-0.34,v+0.34,0,0.45,mat="roof"); s.box(-9.19,-8.51,v-0.34,v+0.34,0,0.45,mat="roof")
    # north double-leaf entry flanked by full-length windows
    DOOR(s,((-7.93,5.18),(7.93,5.18)),0.5,1.9,0.12,3.25,mat="roof",double=True)
    for u in (-6.4,-4.3,-2.2,2.2,4.3,6.4):
        WIN(s,((-7.93,5.18),(7.93,5.18)),(u+7.93)/15.86,1.45,0.45,3.3,mat="roof")
    for u in (-6.0,-3.0,3.0,6.0):
        WIN(s,((-7.93,-5.18),(7.93,-5.18)),(u+7.93)/15.86,1.4,0.7,3.2,mat="roof")
    DOOR(s,((-7.93,-5.18),(7.93,-5.18)),0.5,1.5,0.12,3.15,mat="roof")
    for v in (-3.2,3.2):
        WIN(s,((7.93,-5.18),(7.93,5.18)),(v+5.18)/10.36,1.3,0.7,3.2,mat="roof")
        WIN(s,((-7.93,5.18),(-7.93,-5.18)),(5.18-v)/10.36,1.3,0.7,3.2,mat="roof")
    # upper storey: regular paired square 4/4 windows, clock north centre
    for u in (-7.5,-5.0,-2.5,2.5,5.0,7.5):
        WIN(s,((-9.15,6.4),(9.15,6.4)),(u+9.15)/18.3,1.75,4.02,5.52,mat="roof")
    for u in (-7.5,-5.0,-2.5,0.0,2.5,5.0,7.5):
        WIN(s,((-9.15,-6.4),(9.15,-6.4)),(u+9.15)/18.3,1.75,4.02,5.52,mat="roof")
    for v in (-4.6,-2.3,0.0,2.3,4.6):
        WIN(s,((9.15,-6.4),(9.15,6.4)),(v+6.4)/12.8,1.6,4.02,5.52,mat="roof")
        WIN(s,((-9.15,6.4),(-9.15,-6.4)),(6.4-v)/12.8,1.6,4.02,5.52,mat="roof")
    WIN(s,((-9.15,6.4),(9.15,6.4)),0.5,1.2,3.55,4.75,kind="disc",mat="accent")
    # external cobblestone chimney centred on east elevation, full height:
    # gray stone body with coursed cobble bands, not a plain brown block
    SLAB(s,9.15,10.0,-0.85,0.85,0,8.75,mat="roof")
    for hh in (0.9,1.9,2.9,3.9,4.9,5.9,6.9,7.9):
        s.box(9.12,10.06,-0.92,0.92,hh,hh+0.16,mat="accent")
    s.box(9.0,10.18,-1.02,1.02,8.5,8.85,mat="trim")
    s.steps(((-7.93,6.4),(7.93,6.4)),0.5,w=3.0,top=0.45,n=3)
def stage3(s):
    C(s,0,0)
    BAND(s,-7.93,7.93,-5.18,5.18,0,0.55,mat="roof",off=0.12)    # granite foundation
    BAND(s,-9.15,9.15,-6.4,6.4,3.42,3.98,mat="trim",off=0.15)   # low balustrade wall
    BAND(s,-9.15,9.15,-6.4,6.4,5.54,6.02,mat="roof",off=0.13)   # louvre bank
    BAND(s,-7.0,7.0,-4.25,4.25,7.2,7.64,mat="accent",off=0.12)  # clerestory louvre slats
    BRACKETS(s,((-9.6,7.05),(9.6,7.05)),6.0,n=17)               # projecting rafter tails
    BRACKETS(s,((-9.6,-7.05),(9.6,-7.05)),6.0,n=17)
    BRACKETS(s,((9.8,-6.4),(9.8,6.4)),6.0,n=11)
    BRACKETS(s,((-9.8,6.4),(-9.8,-6.4)),6.0,n=11)
def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Documented 60x42ft core centred in terrace-inclusive footprint; eave 6.0m/hip-on-hip tiers to 9.3m; pale upper walls, shingled lower, granite foundation; Overture ML height 7.21m consistent as roof mean.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
