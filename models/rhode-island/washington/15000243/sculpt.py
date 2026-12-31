#!/usr/bin/env python3
"""The Dunes Club (Clubhouse) (15000243), Narragansett, Washington County, RI.
Evidence: Clubhouse (1939) principal building: rambling 1.5-storey, 300ft long, massive cross-gable roof, large lantern cupola with seahorse weathervane at intersection, weathered gray vertical cedar siding, asphalt gable roof (Section 7).
Evidence: Rectangular E-W main block intersected by hipped N-S block: 1-storey entry portico north, 2-storey portico south/ocean, extensive south glazing, wave-motif frieze at north portico, bold wood piers.
Evidence: Aerial/site plan in Text PDF viewed: clubhouse diagonal along beach, deck/bathhouses east, cabana circles further east, staff housing north, gatehouse west - only clubhouse modelled, rest flagged.
Match: Chosen 24e664ed score 67.6 dist 2.4m area 851.8m2, polygon-overlap 1.00; diagonal 138m outline is clubhouse merged with deck/terraces (too-big/merged), modelled 91m documented clubhouse centred in it. Rejected c7756fcf/9644d5f5 (183/179m2 repeated cabana/bathhouse blocks east) and bb7c2a35 (2637m2 complex).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 35 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="15000243"; NAME="The Dunes Club (Clubhouse)"; GERS="24e664ed-1736-4234-aeb8-ebe11d06bff6"
ANG=35; EAVE=7.0; TOTAL=23.2
WALL=[0.55, 0.52, 0.47]; ROOF=[0.33, 0.31, 0.29]; ACCENT=[0.18, 0.24, 0.28]; TEXTURE="clapboard"
ANCHOR=(-71.44721886, 41.44077366)
FOOTPRINTS=[
 {'gersId': '24e664ed-1736-4234-aeb8-ebe11d06bff6', 'version': 1, 'outline': [[-71.4474736, 41.4405834], [-71.4474483, 41.4405798], [-71.447442, 41.4405728], [-71.4473652, 41.4406119], [-71.4473718, 41.4406192], [-71.4473662, 41.440641], [-71.4473183, 41.4406341], [-71.4472914, 41.4407384], [-71.4471414, 41.4408165], [-71.447006, 41.4407983], [-71.4469974, 41.440834], [-71.4469698, 41.4408303], [-71.4469646, 41.4408247], [-71.4468893, 41.4408639], [-71.4468943, 41.4408692], [-71.446889, 41.4408904], [-71.4468427, 41.4408839], [-71.4468172, 41.4409853], [-71.4466681, 41.4410631], [-71.4465328, 41.4410461], [-71.4465204, 41.4411011], [-71.446638, 41.4411159], [-71.4466385, 41.4411139], [-71.4466838, 41.4411196], [-71.4467012, 41.4411105], [-71.4467029, 41.4411124], [-71.4468656, 41.4410273], [-71.4468639, 41.4410255], [-71.4468806, 41.4410168], [-71.4468891, 41.440983], [-71.4468925, 41.4409835], [-71.4469189, 41.4408785], [-71.4469721, 41.4408508], [-71.4471117, 41.4408696], [-71.4471122, 41.4408673], [-71.4471561, 41.4408732], [-71.4471753, 41.4408631], [-71.447177, 41.4408649], [-71.4473405, 41.4407797], [-71.4473388, 41.4407779], [-71.4473567, 41.4407686], [-71.4473657, 41.4407338], [-71.4473678, 41.4407341], [-71.4473954, 41.4406274], [-71.4474497, 41.4405998], [-71.4475881, 41.4406194], [-71.4475886, 41.4406175], [-71.4476332, 41.4406238], [-71.4476526, 41.4406136], [-71.4476548, 41.4406159], [-71.4478341, 41.4405214], [-71.4478323, 41.4405194], [-71.4478507, 41.4405097], [-71.4478585, 41.4404737], [-71.4478609, 41.440474], [-71.4478807, 41.4403824], [-71.4478078, 41.4403735], [-71.4477853, 41.4404776], [-71.4476174, 41.440566], [-71.4474828, 41.4405469], [-71.4474736, 41.4405834]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000003d000000b2744f68a3dc51c08b146f0965b84440a7c931fea2dc51c09d233ceb64b84440d636c5e3a2dc51c0eac083b064b8444095d7a5a1a1dc51c03d5d82f865b84440c58954bda1dc51c0aefebe3566b844407e95d7a5a1dc51c06c239eec66b84440c059efdca0dc51c04e80bcb266b844400db21b6ca0dc51c0b20bab1d6ab84440036cf6f69ddc51c0c284d1ac6cb8444069c70dbf9bdc51c0f25025146cb844406999fb9a9bdc51c0817b9e3f6db844402e5338279bdc51c0feca94206db8444010de68119bdc51c06fe29af16cb84440ab1b94d599dc51c0563e703a6eb8444034d18cea99dc51c027e8e5666eb844404cfc51d499dc51c0688fbc186fb8444035bd1f1299dc51c09eea35e26eb8444094522ba798dc51c025c2d03472b84440a76acc3596dc51c077fc72c174b84440d8254ffe93dc51c0a1c3d73274b84440ccbf4cca93dc51c0645d370076b84440a7c98cb795dc51c0701f5e7c76b844409ca8a5b995dc51c0cf27976b76b84440cb29a67796dc51c0f3cf679b76b844406045a1c096dc51c00bb6114f76b84440d1a1c2c796dc51c017ee015f76b84440466d2c7299dc51c05412239573b84440d5100b6b99dc51c0dd99098673b84440e18d16b199dc51c0487e0e3d73b84440175cbdd499dc51c0c68b852172b84440f91400e399dc51c0ae49b72572b84440b7ddba519adc51c03881e9b46eb844405deedd309bdc51c02d358ccc6db844402c4a647a9ddc51c07ae6406a6eb8444021297d7c9ddc51c01bb0f5566eb844403e6d9e349edc51c068d773886eb844400e4526859edc51c0b041ba336eb844407fa1478c9edc51c027bad3426eb84440486b0c3aa1dc51c0cf1e1e786bb84440d70eeb32a1dc51c058a604696bb844406009ff7da1dc51c0460d011b6bb844408ab6bea3a1dc51c0f39e14f769b8444024928daca1dc51c0b2dd98f969b8444060d85020a2dc51c05a5c887a66b84440b9061104a3dc51c0e4cf019365b844400be58e48a5dc51c0d87d6c3766b84440ffc3a74aa5dc51c0cc457c2766b84440a5a6b805a6dc51c06c6b555c66b844400a3e1757a6dc51c01f16c50666b844406f795160a6dc51c07e4c101a66b8444026625b50a9dc51c01518570163b84440eba5ce48a9dc51c0742090f062b84440687ffb95a9dc51c00f89319f62b8444014afb2b6a9dc51c0c21f347161b844400eaac3c0a9dc51c0815eb87361b844409dc0cf13aadc51c0f3dd52735eb8444033f90be2a8dc51c03543aa285eb844404bc8ac83a8dc51c06f4feb9161b84440b78773c3a5dc51c061dd787764b8444071e1e58ea3dc51c056ed3fd763b84440b2744f68a3dc51c08b146f0965b84440",-71.44721886,41.44077366)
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
# Stage-5 fix (judge HELD 2.50): intersecting N-S block raised with a true
# cross-gable facing south/ocean and hipped north end, breaking the single
# slope; lantern cupola rebuilt large at the intersection with glazed sides
# and seahorse-weathervane finial; 1-storey north entry portico (wave
# frieze band, bold piers) and 2-storey south portico; extensive glazing
# along the full south elevation; deck trimmed to the 91 m clubhouse length
# inside the merged 138 m outline (not inflated to fill it).
def stage1(s):
    C(s,0,0)
    PW(s,-45.0,45.0,-6.5,5.5,0,7.0)                       # 300 ft E-W main block, two-storey wings (not inflated)
    GABLE(s,-45.0,45.0,-6.5,5.5,7.0,9.8,axis="u",over=0.5)
    PW(s,-10.0,10.0,-10.0,8.5,0,9.4)                      # intersecting N-S block, massive
    # stage-9: ocean gable triangle raised/steepened (ridge 13.2->17.6,
    # eave 8.2->9.4) so the massive triangular gable of photo q36 dominates
    # the wings instead of reading as a shallow pediment
    Q(s,"roof",[(10.6,-10.6,9.4),(10.6,9.2,9.4),(0,2.0,17.6),(0,-10.6,17.6)])
    Q(s,"roof",[(-10.6,9.2,9.4),(-10.6,-10.6,9.4),(0,-10.6,17.6),(0,2.0,17.6)])
    TRI(s,"wall",[(-10.0,-10.0,9.4),(10.0,-10.0,9.4),(0,-10.0,17.6)])
    TRI(s,"roof",[(-10.6,9.2,9.4),(10.6,9.2,9.4),(0,2.0,17.6)])
    SLAB(s,-46.0,46.0,-9.6,-6.5,0,0.5,mat="trim")         # ocean deck, clubhouse length only
    SLAB(s,-10.6,10.6,-14.0,-9.6,0,0.5,mat="trim")        # deck under ocean portico
def stage2(s):
    C(s,0,0)
    # extensive south/ocean glazing, full length, two storeys (stage-9:
    # wings no longer a single-storey bar), bold piers between
    for u in range(-42,44,6):
        if abs(u)>11:
            WIN(s,((-45.0,-6.5),(45.0,-6.5)),(u+45.0)/90.0,3.6,0.75,3.35)
            WIN(s,((-45.0,-6.5),(45.0,-6.5)),(u+45.0)/90.0,3.6,3.95,6.45)
    for u in range(-45,46,6):
        if abs(u)>10: s.box(u-0.35,u+0.35,-6.85,-6.35,0,7.0,mat="wall")
    for u in range(-40,42,8):
        if abs(u)>11:
            WIN(s,((-45.0,5.5),(45.0,5.5)),(u+45.0)/90.0,2.6,1.0,3.3)
            WIN(s,((-45.0,5.5),(45.0,5.5)),(u+45.0)/90.0,2.6,4.1,6.4)
    for v in (-4.0,0.0,3.5):
        WIN(s,((45.0,-6.5),(45.0,5.5)),(v+6.5)/12.0,1.7,1.0,3.3)
        WIN(s,((45.0,-6.5),(45.0,5.5)),(v+6.5)/12.0,1.7,4.1,6.4)
        WIN(s,((-45.0,5.5),(-45.0,-6.5)),(5.5-v)/12.0,1.7,1.0,3.3)
        WIN(s,((-45.0,5.5),(-45.0,-6.5)),(5.5-v)/12.0,1.7,4.1,6.4)
    # cross-block south gable: round window high in the raised triangle
    WIN(s,((-10.0,-10.0),(10.0,-10.0)),0.5,1.9,13.4,15.3,kind="disc")
    # north 1-storey entry portico, scaled up: bold piers, wave frieze
    for u in (-9.0,-3.0,3.0,9.0): s.box(u-0.55,u+0.55,9.6,10.8,0,6.2,mat="wall")
    SLAB(s,-10.6,10.6,8.3,11.4,6.2,6.9,mat="roof")
    s.box(-10.6,10.6,10.9,11.45,5.35,6.2,mat="trim")      # wave-motif frieze band
    for u in range(-10,11,2): s.box(u-0.45,u+0.45,11.0,11.55,5.35,5.85,mat="wall")  # wave scallops
    DOOR(s,((-10.0,8.5),(10.0,8.5)),0.5,2.8,0.12,5.2,double=True)
    for u in (-6.0,6.0):
        WIN(s,((-10.0,8.5),(10.0,8.5)),(u+10.0)/20.0,2.6,0.9,3.6)
        WIN(s,((-10.0,8.5),(10.0,8.5)),(u+10.0)/20.0,2.6,4.6,7.6)
    # south 2-storey ocean portico, scaled up to the raised gable
    for u in (-9.0,-3.0,3.0,9.0): s.box(u-0.55,u+0.55,-13.2,-12.0,0,8.6,mat="wall")
    SLAB(s,-10.6,10.6,-13.8,-9.8,8.6,9.35,mat="roof")
    SLAB(s,-10.6,10.6,-13.8,-10.0,4.4,4.65,mat="trim")    # balcony deck
    s.rail(((-10.3,-13.45),(10.3,-13.45)),4.65,5.55,n=25)
    for u in (-6.0,0.0,6.0):
        WIN(s,((-10.0,-10.0),(10.0,-10.0)),(u+10.0)/20.0,3.4,0.7,3.9)
        WIN(s,((-10.0,-10.0),(10.0,-10.0)),(u+10.0)/20.0,3.4,5.0,8.2)
    # stage-9 lantern: narrower (9.0->7.4 m) and taller (glazed stage
    # 3.1->4.1 m, top 18.2->23.2) at the crossing, glazed all round
    SLAB(s,-4.2,4.2,-3.8,3.2,14.6,15.3,mat="trim")
    PW(s,-3.7,3.7,-3.3,2.7,15.3,19.4,mat="accent")
    for u in (-3.7,3.7):
        for v in (-3.3,2.7): s.box(u-0.34,u+0.34,v-0.34,v+0.34,15.3,19.4,mat="trim")
    for u in (-2.4,0.0,2.4):
        WIN(s,((-3.7,-3.3),(3.7,-3.3)),(u+3.7)/7.4,1.4,15.8,18.9,mat="roof")
        WIN(s,((-3.7,2.7),(3.7,2.7)),(u+3.7)/7.4,1.4,15.8,18.9,mat="roof")
    for v in (-1.8,0.3):
        WIN(s,((3.7,-3.3),(3.7,2.7)),(v+3.3)/6.0,1.3,15.8,18.9,mat="roof")
        WIN(s,((-3.7,2.7),(-3.7,-3.3)),(2.7-v)/6.0,1.3,15.8,18.9,mat="roof")
    s.pyramid(0.0,-0.3,4.5,4.0,19.4,21.8)
    s.box(-0.09,0.09,-0.39,-0.21,21.7,23.2,mat="accent")  # weathervane finial
    s.box(-0.95,0.95,-0.37,-0.23,22.6,22.95,mat="accent") # seahorse vane (plain bar)
    s.chimney(-18.0,0.5,7.8,10.9,w=1.3,mat="roof"); s.chimney(20.0,0.5,7.8,10.7,w=1.2,mat="roof")
def stage3(s):
    C(s,0,0)
    BAND(s,-45.0,45.0,-6.5,5.5,0,0.7,mat="roof",off=0.1)
    BAND(s,-45.0,45.0,-6.5,5.5,3.52,3.82,mat="trim",off=0.13,sides="SN")  # storey band between wing glazing rows
    BAND(s,-45.0,45.0,-6.5,5.5,6.58,7.02,mat="trim",off=0.13)
    BAND(s,-10.0,10.0,-10.0,8.5,8.95,9.42,mat="trim",off=0.13)
    BRACKETS(s,((-45.0,-6.82),(45.0,-6.82)),6.58,n=31)
    BRACKETS(s,((-45.0,5.82),(45.0,5.82)),6.58,n=31)
def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wing eave 7.0m/main ridge 9.8m/cross-gable 17.6m/lantern 23.2m from 1.5 storeys + oversized lantern in nomination/aerial; weathered gray cedar; 91m clubhouse centred in merged deck outline; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
