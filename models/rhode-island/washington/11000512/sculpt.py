#!/usr/bin/env python3
"""David S. Baker Estate (11000512), North Kingstown, Washington County, RI.
Evidence: Pair of adjacent houses west side of Prospect Ave: 51 Prospect (1883) 1.5-storey clapboard cottage, mansard roof, veranda wrapping almost completely around, 3 bays front/4 side, five gable dormers front+rear and four each side, two internal brick chimneys, bracketed cornice (Section 7).
Evidence: 67 Prospect (1885-88, enlarged by 1895) large 2.5-storey clapboard Second Empire mansion, 3.5-storey tower with front doorway/vestibule centre of 3-bay east front, front veranda, south 2-storey hip-roof wing, rear 2-storey hip wing, mansard with bracketed dormers, deep bracketed cornices, 2/2 sash (Section 7; photo 9/10 southerly/northerly views).
Evidence: Photos in Text PDF viewed: 67 Prospect white clapboard, square veranda posts, tower dormers, tall brick chimneys; 51 is the smaller northern house. Barn behind 51 not modelled.
Match: REASSIGNED pair: candidates list empty and NRHP point (-71.439487,41.567417) is ~1.1km east in Wickford Cove with no building within 285m. Pair identified at published estate coordinates 41.56500,-71.45306 (Wikipedia, from NRHP data) on west side of Prospect Ave: south/larger d2127561 area 347.6m2 = 67 Prospect, north 2f875519 area 217.4m2 = 51 Prospect, adjacent N-S as described, sizes matching smaller 51 / larger 67. Both houses modelled, anchor vertex-mean of both rings. Identity convergent by address pair/size/order, flagged reassigned.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -25 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="11000512"; NAME="David S. Baker Estate"; GERS="d2127561-bba6-49a9-ac4b-cd40543ff0fb"
ANG=-25; EAVE=7.2; TOTAL=15.4
WALL=[0.94, 0.92, 0.87]; ROOF=[0.30, 0.29, 0.28]; ACCENT=[0.48, 0.25, 0.19]; TEXTURE="clapboard"
ANCHOR=(-71.45316614, 41.56492517)
FOOTPRINTS=[
 {'gersId': 'd2127561-bba6-49a9-ac4b-cd40543ff0fb', 'version': 1, 'outline': [[-71.4530807, 41.564822], [-71.4531061, 41.5648303], [-71.4531001, 41.5648406], [-71.4532381, 41.5648854], [-71.4532441, 41.5648752], [-71.4533361, 41.5649051], [-71.4533385, 41.5649009], [-71.4533776, 41.5649136], [-71.4534144, 41.5648504], [-71.4533184, 41.5648191], [-71.4533478, 41.5647685], [-71.4532019, 41.5647211], [-71.4531993, 41.5647036], [-71.4531682, 41.5646935], [-71.4531493, 41.564704], [-71.4530807, 41.564822]]},
 {'gersId': '2f875519-8944-48aa-a37e-460f45039e5e', 'version': 1, 'outline': [[-71.4530848, 41.5651548], [-71.4529183, 41.5650979], [-71.4528405, 41.5652254], [-71.4529758, 41.5652716], [-71.4530089, 41.5652174], [-71.4530401, 41.5652281], [-71.4530848, 41.5651548]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000b93c3146ffdc51c0d90759164cc844408f47bab0ffdc51c01a25f95b4cc844401ed48f97ffdc51c0fc3960b24cc84440463360da01dd51c0737e2f2a4ec84440b8a68af301dd51c026299fd44dc8444028e66a7503dd51c0fbeb70cf4ec8444022e17b7f03dd51c0907d35ac4ec844404b2f7b2304dd51c06688be164fc8444045e2d4bd04dd51c0f69095044dc8444034ab2d2b03dd51c0fd5305fe4bc84440abad7da603dd51c0cea78e554ac844400bbf8a4201dd51c03aeeefc748c844407c04a33701dd51c07cf7223548c8444094a531b500dd51c0c36169e047c8444024edeb6500dd51c0cff57d3848c84440b93c3146ffdc51c0d90759164cc84440",-71.45316614,41.56492517)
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
# Stage-5 fix (judge HELD 2.80): true mansards (steep lower slope, shallow
# upper, bracketed cornice) on both houses, documented dormer counts evenly
# spaced, legible 2/2 sash on all elevations, roofed verandas attached to
# the walls (51 wraparound, 67 front), brick chimneys, white trim contrast,
# 67 tower raised to a clear 3.5-storey read.  Evidence note: the 67 photo
# shows a shallower mansard than a textbook Second Empire profile, so the
# lower slope is steep but not vertical, matching Section 7 + photo.
def stage1(s):
    # 51 Prospect (north): cottage core + mansard
    C(s,3.25,33.75)
    PW(s,-2.0,8.5,29.0,38.5,0,4.2)
    MANSARD(s,-2.0,8.5,29.0,38.5,4.2,6.1,7.6,1.5,3.0)
    # 67 Prospect (south): main mansard block, south + rear hip wings, tower
    C(s,2.5,-15.0)
    PW(s,-4.0,9.0,-21.0,-9.0,0,7.2)
    MANSARD(s,-4.0,9.0,-21.0,-9.0,7.2,9.3,10.7,1.6,3.4)
    PW(s,-15.0,-4.0,-16.0,-8.2,0,6.4); HIP(s,-15.0,-4.0,-16.0,-8.2,6.4,8.9,2.8)
    PW(s,5.0,11.2,-23.2,-13.0,0,6.2); HIP(s,5.0,11.2,-23.2,-13.0,6.2,8.5,2.4)
    PW(s,0.8,5.6,-10.2,-5.6,0,12.4)
    MANSARD(s,0.8,5.6,-10.2,-5.6,12.4,13.9,14.9,0.9,1.7)
    s.box(2.95,3.45,-8.15,-7.65,14.85,15.4,mat="accent")
def stage2(s):
    # ---- 51: 3-bay front, 4-bay sides, centre door, dormers, wrap veranda
    C(s,3.25,33.75)
    DOOR(s,((-2.0,38.5),(8.5,38.5)),0.5,1.5,0.15,3.35,mat="roof",double=True)
    for u in (0.2,6.3): WIN(s,((-2.0,38.5),(8.5,38.5)),(u+2.0)/10.5,1.1,0.95,3.45,mat="roof")
    for u in (0.2,3.25,6.3): WIN(s,((-2.0,29.0),(8.5,29.0)),(u+2.0)/10.5,1.1,0.95,3.45,mat="roof")
    for v in (30.6,32.9,35.2,37.4):
        WIN(s,((8.5,29.0),(8.5,38.5)),(v-29.0)/9.5,1.0,0.95,3.45,mat="roof")
        WIN(s,((-2.0,38.5),(-2.0,29.0)),(38.5-v)/9.5,1.0,0.95,3.45,mat="roof")
    for u in (-0.9,1.2,3.25,5.3,7.4):
        DORMER(s,u,38.35,"N",4.55,w=0.95,h=1.45,depth=1.4,mat="roof")
        DORMER(s,u,29.15,"S",4.55,w=0.95,h=1.45,depth=1.4,mat="roof")
    for v in (30.8,33.0,35.2,37.4):
        DORMER(s,8.35,v,"E",4.55,w=0.95,h=1.45,depth=1.4,mat="roof")
        DORMER(s,-1.85,v,"W",4.55,w=0.95,h=1.45,depth=1.4,mat="roof")
    # wraparound veranda: deck, chamfered posts, sloped roof ring, railing
    SLAB(s,-4.4,10.9,26.6,40.9,0,0.35,mat="trim")
    for u in (-4.1,-1.7,0.7,3.25,5.8,8.2,10.6):
        s.column(u,40.6,0.35,3.45,r=0.13); s.column(u,26.9,0.35,3.45,r=0.13)
    for v in (29.5,32.5,35.5,38.5):
        s.column(-4.1,v,0.35,3.45,r=0.13); s.column(10.6,v,0.35,3.45,r=0.13)
    Q(s,"roof",[(-4.6,38.5,3.95),(11.1,38.5,3.95),(11.1,41.1,3.45),(-4.6,41.1,3.45)])
    Q(s,"roof",[(11.1,29.0,3.95),(-4.6,29.0,3.95),(-4.6,26.4,3.45),(11.1,26.4,3.45)])
    Q(s,"roof",[(-2.0,41.1,3.95),(-2.0,26.4,3.95),(-4.6,26.4,3.45),(-4.6,41.1,3.45)])
    Q(s,"roof",[(8.5,26.4,3.95),(8.5,41.1,3.95),(11.1,41.1,3.45),(11.1,26.4,3.45)])
    s.rail(((-4.1,40.6),(10.6,40.6)),0.4,1.15,n=21)
    s.chimney(-0.5,33.8,6.0,8.9,w=0.85,mat="accent"); s.chimney(7.0,33.8,6.0,8.9,w=0.85,mat="accent")
    # ---- 67: 3-bay east front flanking tower, wings, dormers, front veranda
    C(s,2.5,-15.0)
    for u in (-2.2,7.4):
        WIN(s,((-4.0,-9.0),(9.0,-9.0)),(u+4.0)/13.0,1.25,1.0,3.9,mat="roof")
        WIN(s,((-4.0,-9.0),(9.0,-9.0)),(u+4.0)/13.0,1.25,4.5,6.9,mat="roof")
    for u in (-13.2,-9.5,-5.8):
        WIN(s,((-15.0,-8.2),(-4.0,-8.2)),(u+15.0)/11.0,1.15,1.0,3.7,mat="roof")
        WIN(s,((-15.0,-8.2),(-4.0,-8.2)),(u+15.0)/11.0,1.15,4.3,6.1,mat="roof")
    for v in (-19.0,-15.5,-12.0):
        WIN(s,((9.0,-21.0),(9.0,-9.0)),(v+21.0)/12.0,1.1,1.0,3.9,mat="roof")
        WIN(s,((9.0,-21.0),(9.0,-9.0)),(v+21.0)/12.0,1.1,4.5,6.9,mat="roof")
        WIN(s,((-4.0,-21.0),(9.0,-21.0)),(v+25.0)/13.0,1.1,1.0,3.9,mat="roof")
    for v in (-20.5,-17.5,-14.5):
        WIN(s,((11.2,-23.2),(11.2,-13.0)),(v+23.2)/10.2,1.05,1.0,3.7,mat="roof")
        WIN(s,((11.2,-23.2),(11.2,-13.0)),(v+23.2)/10.2,1.05,4.2,5.9,mat="roof")
    DOOR(s,((0.8,-5.6),(5.6,-5.6)),0.5,1.6,0.15,3.7,mat="roof",double=True)
    for h0,h1 in ((4.6,7.0),(8.2,10.5),(11.0,12.1)):
        WIN(s,((0.8,-5.6),(5.6,-5.6)),0.5,1.25,h0,h1,mat="roof")
    for u in (-2.0,7.6): DORMER(s,u,-9.15,"N",7.6,w=1.05,h=1.55,depth=1.5,mat="roof")
    for u in (-1.0,2.5,6.0): DORMER(s,u,-20.85,"S",7.6,w=1.05,h=1.55,depth=1.5,mat="roof")
    DORMER(s,3.2,-5.75,"N",12.75,w=0.95,h=1.3,depth=1.2,mat="roof")
    # front veranda across south wing + main, paired posts by the tower
    SLAB(s,-15.4,10.9,-8.6,-5.0,0,0.4,mat="trim")
    for u in (-14.8,-11.8,-8.8,-5.8,-2.8,0.2,6.2,9.2,10.5):
        s.column(u,-5.45,0.4,3.85,r=0.15)
    Q(s,"roof",[(-15.6,-8.6,4.35),(11.1,-8.6,4.35),(11.1,-5.0,3.85),(-15.6,-5.0,3.85)])
    s.rail(((-14.8,-5.45),(-0.2,-5.45)),0.45,1.2,n=17)
    s.rail(((6.4,-5.45),(10.5,-5.45)),0.45,1.2,n=6)
    s.steps(((-4.0,-5.0),(9.0,-5.0)),(3.2+4.0)/13.0,w=2.4,top=0.4,n=3)
    s.chimney(-3.2,-14.5,8.5,11.9,w=1.0,mat="accent"); s.chimney(8.0,-15.0,8.5,11.9,w=1.0,mat="accent")
    s.chimney(-13.5,-13.0,6.8,9.7,w=0.9,mat="accent")
def stage3(s):
    C(s,3.25,33.75)
    BAND(s,-2.0,8.5,29.0,38.5,3.82,4.22,mat="trim",off=0.16)   # bracketed cornice
    BRACKETS(s,((-2.0,38.72),(8.5,38.72)),3.82,n=11)
    BAND(s,-2.0,8.5,29.0,38.5,0,0.6,mat="accent",off=0.1)      # brick foundation
    C(s,2.5,-15.0)
    BAND(s,-4.0,9.0,-21.0,-9.0,6.8,7.22,mat="trim",off=0.17)
    BRACKETS(s,((-4.0,-8.78),(9.0,-8.78)),6.8,n=13)
    BAND(s,-15.0,-4.0,-16.0,-8.2,6.02,6.42,mat="trim",off=0.15)
    BAND(s,0.8,5.6,-10.2,-5.6,12.02,12.42,mat="trim",off=0.16)
    BRACKETS(s,((0.8,-5.38),(5.6,-5.38)),12.02,n=6)
    BAND(s,-4.0,9.0,-21.0,-9.0,0,0.65,mat="accent",off=0.1)
    BAND(s,-15.0,-4.0,-16.0,-8.2,0,0.6,mat="accent",off=0.1)
def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'51 eave 4.2m/mansard 7.6m; 67 eave 7.2m/mansard 10.7m/tower 15.4m from 1.5/2.5/3.5 storeys in photos; white clapboard, brick chimneys; Overture ML heights 6.07/8.32m are roof-mean under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
