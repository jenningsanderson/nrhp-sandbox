#!/usr/bin/env python3
"""The Towers (69000001), Narragansett, Washington County, RI.
Evidence: Stone remnant of Narragansett Casino (1883-85, McKim Mead & White): two 3-storey coursed rock-faced granite blocks/pylons with semicircular ends, parallel segmental arches spanning highway carrying single great third-storey room, steep pavilion roof with semi-conical pylon terminations (Section 7).
Evidence: Landward low square wing inland; great room dumbbell plan, glazed openings, former sea balcony. Photo viewed: round turrets with conical roofs flanking arch, dormers, central cupola, arched span over road.
Match: Chosen 6c015e47 named 'The Towers' score 51.6 dist 3.4m area 485.7m2; outline includes both pylons, turrets and arch span (merged road void in footprint, modelled open). Rejected ca09660c Coast Guard House south.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="69000001"; NAME="The Towers"; GERS="6c015e47-2635-410e-8b01-e1d2e994a5a6"
ANG=0; EAVE=10.5; TOTAL=18.7
WALL=[0.56, 0.54, 0.51]; ROOF=[0.28, 0.27, 0.26]; ACCENT=[0.20, 0.22, 0.24]; TEXTURE="stone"
ANCHOR=(-71.45578956, 41.43049631)
FOOTPRINTS=[
 {'gersId': '6c015e47-2635-410e-8b01-e1d2e994a5a6', 'version': 3, 'outline': [[-71.4556917, 41.4305605], [-71.455688, 41.4305426], [-71.4558745, 41.4305205], [-71.4558783, 41.4305362], [-71.4558834, 41.4305439], [-71.4558909, 41.4305505], [-71.4559003, 41.4305554], [-71.4559111, 41.4305584], [-71.4559225, 41.4305592], [-71.4559339, 41.4305578], [-71.4559444, 41.4305544], [-71.4559534, 41.4305491], [-71.4559603, 41.4305422], [-71.4559647, 41.4305342], [-71.4560728, 41.4305214], [-71.4560695, 41.4305056], [-71.4561108, 41.4305007], [-71.4560956, 41.4304289], [-71.456053, 41.4304339], [-71.4560508, 41.4304234], [-71.4559466, 41.4304358], [-71.4559431, 41.4304293], [-71.4559377, 41.4304234], [-71.4559308, 41.4304185], [-71.4559227, 41.4304149], [-71.4559137, 41.4304126], [-71.4559043, 41.4304119], [-71.4558949, 41.4304127], [-71.4558859, 41.430415], [-71.4558778, 41.4304187], [-71.455871, 41.4304236], [-71.4558657, 41.4304295], [-71.4558622, 41.4304361], [-71.4558607, 41.4304431], [-71.4558613, 41.4304502], [-71.4556732, 41.4304726], [-71.455672, 41.4304667], [-71.4556673, 41.4304598], [-71.4556607, 41.4304538], [-71.4556524, 41.4304491], [-71.4556429, 41.430446], [-71.4556328, 41.4304445], [-71.4556224, 41.4304448], [-71.4556124, 41.4304469], [-71.4556033, 41.4304506], [-71.4555956, 41.4304558], [-71.4555896, 41.4304621], [-71.4555857, 41.4304693], [-71.4555841, 41.430477], [-71.4555854, 41.430483], [-71.4555525, 41.4304869], [-71.4555673, 41.430557], [-71.4556, 41.4305531], [-71.4556037, 41.4305711], [-71.4556095, 41.4305795], [-71.4556181, 41.4305863], [-71.4556289, 41.4305911], [-71.4556331, 41.4305919], [-71.4556411, 41.4305935], [-71.4556537, 41.4305933], [-71.4556657, 41.4305906], [-71.4556762, 41.4305854], [-71.4556844, 41.4305783], [-71.4556897, 41.4305698], [-71.4556917, 41.4305605]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000041000000c123850d2add51c08639419b1cb744407f4b00fe29dd51c0754419051cb7444024253d0c2ddd51c0f8e0b54b1bb74440305d2d1c2ddd51c03f5f69cf1bb74440847291312ddd51c004ff00101cb74440d18206512ddd51c063635e471cb7444024af73782ddd51c0e00e79701cb744408918c0a52ddd51c05182a3891cb74440adc090d52ddd51c0f77e59901cb74440d16861052edd51c0d4049b841cb74440d7b26b312edd51c00f9315681cb7444000602b572edd51c03fe99f3b1cb744408f311c742edd51c02146be011cb7444059a890862edd51c09e67a2be1bb744401726f84b30dd51c0349d42531bb74440ffcc203e30dd51c0575fb8ce1ab744408e565aeb30dd51c0dbb39da51ab744405e7699ab30dd51c06b60504b18b74440880fecf82fdd51c07ccb417518b7444023d4b1ef2fdd51c071372d1d18b744403ceea53a2edd51c08803328518b744408fd5f72b2edd51c0be5eab4e18b74440dda051152edd51c071372d1d18b744404ecf60f82ddd51c0f48b12f417b74440428067d62ddd51c0069bdfd517b7444018d3a7b02ddd51c0a66494c217b74440c5a63a892ddd51c09527b5bc17b74440727acd612ddd51c03b246bc317b7444048cd0d3c2ddd51c09b5ab6d617b744403c7e141a2ddd51c01d0bc0f517b74440780c8ffd2cdd51c09ab6da1e18b74440903754e72cdd51c0e8dd585018b74440e31ea6d82cdd51c04742b68718b7444007825bd22cdd51c0f9a46ec218b74440c5c0dfd42cdd51c041c7fdfd18b744407aeaecbf29dd51c07c69e5b919b74440fd6ce4ba29dd51c02e42678819b74440d3d62da729dd51c0119f854e19b74440a3247f8b29dd51c02fb8301c19b744400316af6829dd51c0db8bc3f418b74440e589d64029dd51c0d658c2da18b7444009bf791629dd51c01d1f2dce18b74440cdd4daea28dd51c0db5db1d018b74440bc69e9c028dd51c011154fe218b74440c85cbe9a28dd51c094c5580119b74440e58c727a28dd51c0cfaff72c19b744407419486128dd51c070d5d06119b744409e81ec5028dd51c04cb7369e19b74440f784364a28dd51c01157cede19b744403f62aa4f28dd51c0f33d23111ab744401b47acc527dd51c09f6dda311ab7444021a8bf0328dd51c02d08e57d1cb74440b003e78c28dd51c080d82d5d1cb74440f1db6b9c28dd51c0278d2cf41cb74440cd8fbfb428dd51c0fd69a33a1db74440cdbdd1d828dd51c0864dae731db7444032271e0629dd51c06e39f29b1db7444068debb1729dd51c01536a8a21db74440a9cd493929dd51c0622f14b01db744404af3226e29dd51c038b066ae1db744402cda77a029dd51c0867bc0971db74440322482cc29dd51c04a91216c1db7444008d3e6ee29dd51c0036f92301db74440f0a721052add51c098d244e91cb74440c123850d2add51c08639419b1cb74440",-71.45578956,41.43049631)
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
# Stage-5 fix (judge HELD 3.20, closest to passing): landward wing roofed
# (lower west block under its own steep gable, no open-topped shell);
# segmental arch deepened with spandrel walls, arch fascia and soffit over
# the road void, pylon walls thickened toward the opening; great-room
# glazing enlarged into a regular band with balcony rail line; granite
# string-course banding; roof dormers enlarged to photo scale (few, large).
def stage1(s):
    C(s,-15.0,-2.0)
    PW(s,-25.5,-17.0,-7.0,3.0,0,7.2)                       # landward low wing
    GABLE(s,-25.5,-17.0,-7.0,3.0,7.2,10.9,axis="u",over=0.45)
    PW(s,-26.8,-25.5,-4.5,1.5,0,5.2); HIP(s,-26.8,-25.5,-4.5,1.5,5.2,6.6,1.0)
    C(s,-11.5,-2.0)
    PW(s,-17.0,-6.0,-7.0,3.0,0,10.5)                       # west granite pylon
    C(s,14.5,2.0)
    PW(s,9.5,19.5,-2.5,6.8,0,10.5)                         # east granite pylon
    for cu,cv in ((-10.5,5.2),(-10.5,-5.2),(13.5,6.2),(13.5,-3.2)):
        s.cyl(cu,cv,4.4,0,10.5,seg=18)
        s.cone(cu,cv,4.95,10.5,15.4,seg=18)
    # great room over the arches; road void left open below
    C(s,1.75,0)
    PW(s,-7.0,10.5,-5.6,5.6,8.4,11.8,sides="NS")
    PW(s,-7.0,10.5,-5.6,5.6,8.4,11.8,sides="EW")
    GABLE(s,-14.5,17.5,-6.2,6.2,11.8,16.0,axis="u",over=0.45)  # pavilion roof
    # segmental arch: spandrel + fascia + soffit, springing h5.0, crown h8.4
    import math as _m
    for v,sgn in ((5.6,1),(-5.6,-1)):
        for i in range(14):
            u0=-7.0+17.5*i/14; u1=-7.0+17.5*(i+1)/14
            def arc(u): return 8.4-3.4*((u-1.75)/8.75)**2
            Q(s,"wall",[(u0,v,arc(u0)),(u1,v,arc(u1)),(u1,v,8.45),(u0,v,8.45)])
            Q(s,"trim",[(u0,v+sgn*0.22,arc(u0)-0.75),(u1,v+sgn*0.22,arc(u1)-0.75),
                        (u1,v+sgn*0.22,arc(u1)+0.05),(u0,v+sgn*0.22,arc(u0)+0.05)])
    for i in range(14):
        u0=-7.0+17.5*i/14; u1=-7.0+17.5*(i+1)/14
        def arc(u): return 8.4-3.4*((u-1.75)/8.75)**2
        Q(s,"wall",[(u0,-5.6,arc(u0)-0.7),(u1,-5.6,arc(u1)-0.7),
                    (u1,5.6,arc(u1)-0.7),(u0,5.6,arc(u0)-0.7)])
    # thickened arch piers at the road opening
    SLAB(s,-8.6,-6.2,-6.4,6.4,0,6.2,mat="wall"); SLAB(s,9.7,12.1,-6.4,6.4,0,6.2,mat="wall")
def stage2(s):
    C(s,1.75,0)
    # regular great-room glazing band + balcony rail line, both faces
    for v in (5.6,-5.6):
        for u in (-5.5,-3.5,-1.5,0.5,2.5,4.5,6.5,8.5):
            WIN(s,((-7.0,v),(10.5,v)),(u+7.0)/17.5,1.6,8.85,11.35)
        s.box(-7.0,10.5,v-0.16,v+0.16,8.55,8.8,mat="trim")
    C(s,-15.0,-2.0)
    for u in (-23.5,-20.5,-18.0):
        WIN(s,((-25.5,-7.0),(-17.0,-7.0)),(u+25.5)/8.5,1.15,1.6,4.2)
        WIN(s,((-25.5,3.0),(-17.0,3.0)),(u+25.5)/8.5,1.15,1.6,4.2)
    DOOR(s,((-25.5,-7.0),(-17.0,-7.0)),0.5,1.4,0.12,3.5)
    C(s,-11.5,-2.0)
    for u in (-15.5,-12.5,-9.5):
        for h0,h1 in ((1.6,4.2),(5.2,7.8),(8.6,10.1)):
            WIN(s,((-17.0,-7.0),(-6.0,-7.0)),(u+17.0)/11.0,1.15,h0,h1)
    C(s,14.5,2.0)
    for u in (12.0,15.5,18.2):
        for h0,h1 in ((1.6,4.2),(5.2,7.8)):
            WIN(s,((9.5,6.8),(19.5,6.8)),(u-9.5)/10.0,1.15,h0,h1)
            WIN(s,((9.5,-2.5),(19.5,-2.5)),(u-9.5)/10.0,1.15,h0,h1)
    # turret windows per storey, facing out
    for cu,cv in ((-10.5,9.55),(-10.5,-9.55),(13.5,10.55),(13.5,-7.55)):
        C(s,cu,cv- (4.35 if cv>0 else -4.35))
        for h0,h1 in ((1.8,4.4),(5.4,7.9),(8.6,10.1)):
            WIN(s,((cu-1.6,cv),(cu+1.6,cv)),0.5,0.8,h0,h1)
    # few large roof dormers at photo scale
    C(s,1.75,0)
    for u in (-5.0,0.0,5.0,10.0): DORMER(s,u,-5.9,"S",12.5,w=1.6,h=1.7,depth=1.8)
    for u in (-2.5,2.5,7.5): DORMER(s,u,5.9,"N",12.5,w=1.6,h=1.7,depth=1.8)
    s.cyl(1.5,0.0,1.5,15.3,17.4,seg=8); s.cone(1.5,0.0,1.95,17.4,18.7,seg=8)
    C(s,-11.5,-2.0); DOOR(s,((-17.0,-7.0),(-6.0,-7.0)),0.82,1.5,0.12,3.6)
    C(s,14.5,2.0); DOOR(s,((9.5,6.8),(19.5,6.8)),0.25,1.5,0.12,3.6)
def stage3(s):
    # granite string courses + cornices + plinths
    for (u0,u1,v0,v1,cu,cv) in ((-25.5,-17.0,-7.0,3.0,-21.0,-2.0),
                                 (-17.0,-6.0,-7.0,3.0,-11.5,-2.0),
                                 (9.5,19.5,-2.5,6.8,14.5,2.0)):
        C(s,cu,cv)
        BAND(s,u0,u1,v0,v1,3.45,3.7,mat="roof",off=0.1)
        BAND(s,u0,u1,v0,v1,6.95,7.2,mat="roof",off=0.1)
        BAND(s,u0,u1,v0,v1,0,0.9,mat="roof",off=0.11)
    C(s,-11.5,-2.0); BAND(s,-17.0,-6.0,-7.0,3.0,9.95,10.55,mat="trim",off=0.15)
    C(s,14.5,2.0); BAND(s,9.5,19.5,-2.5,6.8,9.95,10.55,mat="trim",off=0.15)
    C(s,1.75,0); BAND(s,-7.0,10.5,-5.6,5.6,11.3,11.85,mat="trim",off=0.15)
def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Pylon eave 10.5m/cones 15.4m/pavilion ridge 16.0m/cupola 18.7m from 3 storeys + steep roof in photo; coursed granite, road void modelled open in merged footprint; Overture ML height 9.86m is mean under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
