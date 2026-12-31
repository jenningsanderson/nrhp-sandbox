#!/usr/bin/env python3
"""Greenvale Farm (80000082), Portsmouth, Newport County, RI.
Evidence: Greenvale main house 1864-65 John Hubbard Sturgis Stick style: nominally Gothic wood frame, very large 1.5-story cottage, asymmetrical elevations, fragmented projections, clapboard first floor, board-and-batten and mock half-timbering above, complex intersecting gables, large dormers/cross gables, tall pilastered chimney stacks, red/gray slate diaper roof brought down very low, jerkinheads, panelled vergeboards, king-post bracing, somber light/dark grey scheme; two rectangles body+ell at right angle; entrance front faces north; encircling porches removed 1918 (not modelled). Photo p5 shows steep jerkinhead/cross gables, tall chimneys, grey siding, slate roof. Stable/caretaker farmhouse not modelled.
Match: Stored top a3c51429 v2 score30.0 polygon-overlap only dist146.8m from parcel point area380.5m2; pool check: 01dea628 rectangle west is vineyard-scale building at published vineyard location, rejected; a3c51429 irregular large footprint southeast toward bluff is main house, ~66m from published 41.5342,-71.2372. Provisional, one-of-several estate buildings.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge
fixes; stage-7 re-judge fixes; stage-9 re-judge fixes (candidate): taller walls /
reduced roof proportion, fenestrated west gable, asymmetrical south ell,
irregular subtle diaper, somber grey half-timber."""
import base64, json, struct, sys
from pathlib import Path
REF="80000082"; NAME="Greenvale Farm"; GERS="a3c51429-1ee5-450e-ad3c-b2a142522f9b"
ANG=0; EAVE=5.5; TOTAL=10.6
WALL=[0.58, 0.60, 0.56]; ROOF=[0.53, 0.57, 0.59]; ACCENT=[0.50, 0.30, 0.24]; TRIM=[0.69, 0.71, 0.66]; TEXTURE="clapboard"  # stage-9 somber grey trim (grey-on-grey, not cream)
EXTRA={"glazing":[0.20,0.26,0.30], "slate-red":[0.57,0.48,0.43], "slate-light":[0.60,0.63,0.62], "stone":[0.45,0.44,0.40]}  # diaper tones close to roof field  # roof=light grey slate; accent=dull red brick/door only
ANCHOR=(-71.23690964, 41.53364910)
FOOTPRINTS=[
 {'gersId': 'a3c51429-1ee5-450e-ad3c-b2a142522f9b', 'version': 2, 'outline': [[-71.2369378, 41.5337594], [-71.237046, 41.5337476], [-71.2370208, 41.533619], [-71.237112, 41.533609], [-71.2371058, 41.5335775], [-71.237009, 41.5335881], [-71.2370041, 41.5335632], [-71.2369128, 41.5335732], [-71.2369203, 41.5336117], [-71.2368991, 41.533614], [-71.236891, 41.5335726], [-71.2368202, 41.5335804], [-71.2368245, 41.5336023], [-71.2368005, 41.5336231], [-71.2368043, 41.5336425], [-71.2368309, 41.5336513], [-71.2368362, 41.5336787], [-71.2367919, 41.5336835], [-71.2367976, 41.5337122], [-71.2368452, 41.533707], [-71.2368607, 41.5337863], [-71.2369413, 41.5337775], [-71.2369378, 41.5337594]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000017000000eb8b29fd29cf51c05f775f3a52c444407369fcc22bcf51c0c42863d751c44440311e4a592bcf51c01ac39ca04dc444404e5fcfd72ccf51c0f6ecb94c4dc44440482ccebd2ccf51c0d3307c444cc44440e4f6cb272bcf51c07484679d4cc4444025a13e132bcf51c0b02c87cc4bc444403e004e9429cf51c0d3026a204cc444408b10c3b329cf51c0a92160634dc44440ebbcd75a29cf51c00858ab764dc44440df6dde3829cf51c05685611b4cc444400f82e90f28cf51c0afe4cf5c4cc444400f99f22128cf51c002c985144dc444404bcb48bd27cf51c0f07101c34dc44440570339cd27cf51c0baa0be654ec44440aa8bca3c28cf51c0e47b90af4ec444409260055328cf51c0318969954fc444404b9d369927cf51c01975adbd4fc444405df11eb127cf51c0f43c6eae50c44440bc0dc57828cf51c0b952cf8250c444404a0dc8b928cf51c0c4c6061c53c4444097a4d70b2acf51c09aeb34d252c44440eb8b29fd29cf51c05f775f3a52c44440",-71.23690964,41.53364910)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.6])  # panelized walls/openings, proud glazing
import math as _math
def _p(s,u,v,h):
    x,y=s.T(u,v); return [x,h,-y]
def _quad(s,mat,pts):
    # pts: 4x (u,v,h); panelize along edge 0->1 in ~1.6 m bays
    n=max(1,int(_math.hypot(pts[1][0]-pts[0][0],pts[1][1]-pts[0][1],pts[1][2]-pts[0][2])/1.6))
    def L(a,b,f): return tuple(a[k]+(b[k]-a[k])*f for k in range(3))
    for i in range(n):
        f0,f1=i/n,(i+1)/n
        q=[L(pts[0],pts[1],f0),L(pts[0],pts[1],f1),L(pts[3],pts[2],f1),L(pts[3],pts[2],f0)]
        s.B.g.quad(mat,*[_p(s,*r) for r in q],u=2,v=1)
def _tri(s,mat,pts):
    s.B.g.triangle(mat,*[_p(s,*r) for r in pts])
def _profile(s,axis,stations,mat="roof",cap="wall",cap_idx=(0,-1)):
    """Loft a roof profile [(cross,h),...] through stations [(along,profile),...].
    axis='u': ridge runs along u, cross=v. axis='v': ridge along v, cross=u.
    A clipped (lowered-ridge) end profile gives a jerkinhead; a shrunk end
    profile gives a mansard end slope. Caps fan-triangulate the profile."""
    def pt(along,cross,h): return (along,cross,h) if axis=="u" else (cross,along,h)
    for (a0,p0),(a1,p1) in zip(stations,stations[1:]):
        for j in range(len(p0)-1):
            _quad(s,mat,[pt(a0,*p0[j]),pt(a1,*p1[j]),pt(a1,*p1[j+1]),pt(a0,*p0[j+1])])
    if cap:
        for idx in cap_idx:
            a,prof=stations[idx]
            for j in range(1,len(prof)-1):
                _tri(s,cap,[pt(a,*prof[0]),pt(a,*prof[j]),pt(a,*prof[j+1])])
def _mansard(s,rect,stages,mat="roof"):
    """Two-pitch mansard lofted through inset rectangles: stages=[(h,inset)],
    inset<0 = eave overhang. Flat cap on top stage."""
    u0,u1,v0,v1=rect
    def R(ins): return (u0+ins,u1-ins,v0+ins,v1-ins)
    for (h0,i0),(h1,i1) in zip(stages,stages[1:]):
        a,b=R(i0),R(i1)
        _quad(s,mat,[(a[0],a[2],h0),(a[1],a[2],h0),(b[1],b[2],h1),(b[0],b[2],h1)])
        _quad(s,mat,[(a[1],a[3],h0),(a[0],a[3],h0),(b[0],b[3],h1),(b[1],b[3],h1)])
        _quad(s,mat,[(a[1],a[2],h0),(a[1],a[3],h0),(b[1],b[3],h1),(b[1],b[2],h1)])
        _quad(s,mat,[(a[0],a[3],h0),(a[0],a[2],h0),(b[0],b[2],h1),(b[0],b[3],h1)])
    ht,it=stages[-1]; r=R(it)
    s.box(r[0],r[1],r[2],r[3],ht-0.09,ht,mat=mat)
def _seg_frame(s,seg,t):
    a,b=s.T(*seg[0]),s.T(*seg[1]); n,L=s.B.outward(a,b)
    # plan normal -> uv normal (rotate by -theta)
    nu=(n[0]*_math.cos(_th)+n[1]*_math.sin(_th),-n[0]*_math.sin(_th)+n[1]*_math.cos(_th))
    c=(seg[0][0]+(seg[1][0]-seg[0][0])*t,seg[0][1]+(seg[1][1]-seg[0][1])*t)
    d=((seg[1][0]-seg[0][0])/(L or 1),(seg[1][1]-seg[0][1])/(L or 1))
    return c,d,nu
def _face_quad(s,mat,c,d,nu,off_along,w,h0,h1,proud):
    cu=c[0]+d[0]*off_along+nu[0]*proud; cv=c[1]+d[1]*off_along+nu[1]*proud
    pts=[(cu-d[0]*w/2,cv-d[1]*w/2,h0),(cu+d[0]*w/2,cv+d[1]*w/2,h0),
         (cu+d[0]*w/2,cv+d[1]*w/2,h1),(cu-d[0]*w/2,cv-d[1]*w/2,h1)]
    _quad(s,mat,pts)
def _win6(s,seg,t,w,h0,h1,mat="glazing"):
    """Proud true 6/6 sash at documented scale: trim casing, mid-tone
    glazing (material split, never merged with shutters/accent), ONE central
    vertical muntin, two thin horizontals per sash and a thicker meeting
    rail -- 2x3 panes per sash, not a 3x3 black grid."""
    c,d,nu=_seg_frame(s,seg,t)
    _face_quad(s,"trim",c,d,nu,0,w+0.18,h0-0.07,h1+0.07,0.07)
    _face_quad(s,mat,c,d,nu,0,w,h0,h1,0.13)
    _face_quad(s,"trim",c,d,nu,0,0.04,h0,h1,0.17)
    for f in (1/6,2/6,4/6,5/6):
        hh=h0+(h1-h0)*f
        _face_quad(s,"trim",c,d,nu,0,w,hh-0.018,hh+0.018,0.17)
    hm=(h0+h1)/2
    _face_quad(s,"trim",c,d,nu,0,w,hm-0.045,hm+0.045,0.175)  # meeting rail
    _face_quad(s,"trim",c,d,nu,0,w+0.24,h0-0.14,h0-0.05,0.15)  # sill
def _door(s,seg,t,w,h0,h1,mat="accent"):
    """Single entrance door (never the double slab s.win makes over 1.3 m):
    trim casing, door leaf, glazed upper panel with small square panes
    between flat muntins in the door material."""
    c,d,nu=_seg_frame(s,seg,t)
    _face_quad(s,"trim",c,d,nu,0,w+0.22,h0-0.04,h1+0.09,0.07)
    _face_quad(s,mat,c,d,nu,0,w,h0,h1,0.13)
    g0,g1=h0+(h1-h0)*0.34,h1-0.16
    _face_quad(s,"glazing",c,d,nu,0,w*0.66,g0,g1,0.155)
    for f in (-0.165,0.165):
        _face_quad(s,mat,c,d,nu,f*w,0.05,g0,g1,0.185)
    for f in (0.25,0.5,0.75):
        hh=g0+(g1-g0)*f
        _face_quad(s,mat,c,d,nu,0,w*0.66,hh-0.025,hh+0.025,0.185)
    _face_quad(s,mat,c,d,nu,0,w*0.72,h0+0.18,h0+0.26,0.12)  # lower panel rail
def _strip(s,p,q,normal,w=0.24,mat="trim",proud=0.07):
    """Proud board/strip from p to q (u,v,h), facing uv-normal (du,dv):
    vergeboards, raking cornices, half-timber diagonals, king posts."""
    d=[q[k]-p[k] for k in range(3)]; L=_math.hypot(*d) or 1; d=[x/L for x in d]
    n=[normal[0],normal[1],0.0]
    perp=[d[1]*n[2]-d[2]*n[1],d[2]*n[0]-d[0]*n[2],d[0]*n[1]-d[1]*n[0]]
    pl=_math.hypot(*perp) or 1; perp=[x/pl*w/2 for x in perp]
    off=[normal[0]*proud,normal[1]*proud,0.0]
    pts=[tuple(p[k]-perp[k]+off[k] for k in range(3)),
         tuple(q[k]-perp[k]+off[k] for k in range(3)),
         tuple(q[k]+perp[k]+off[k] for k in range(3)),
         tuple(p[k]+perp[k]+off[k] for k in range(3))]
    _quad(s,mat,pts)
def _lintel(s,seg,t,w,h,splayed=False):
    c,d,nu=_seg_frame(s,seg,t)
    bw=(w+0.42)/2; tw=bw*(0.8 if splayed else 1.0)
    def pt(along,hh):
        return (c[0]+d[0]*along+nu[0]*0.1,c[1]+d[1]*along+nu[1]*0.1,hh)
    _quad(s,"trim",[pt(-bw,h),pt(bw,h),pt(tw,h+0.24),pt(-tw,h+0.24)])
def _octbay(s,uc,vwall,sgn,w,depth,h0,h1,mat="wall"):
    """Semi-octagonal bay on a v=const flank, projecting sgn in v.
    Returns face segments [(p,q),...] west-to-east for windows."""
    hw=w/2; v1=vwall+sgn*depth; vm=vwall+sgn*depth*0.55
    pts=[(uc-hw,vwall),(uc-hw,vm),(uc-hw*0.52,v1),(uc+hw*0.52,v1),(uc+hw,vm),(uc+hw,vwall)]
    s.prism(pts,h0,h1,mat=mat)
    s.pyramid(uc,(vwall+v1)/2+sgn*0.1,hw+0.16,depth/2+0.22,h1,h1+0.62,mat="roof")
    return [(pts[i],pts[i+1]) for i in range(1,4)]
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: varied Stick gables, jerkinheads, half-timber/board-and-
    # batten, verge/king-post, fenestrated blank walls.
    # Stage-9 (re-judge fix): wall storey raised (eave 4.6->5.5, ridge
    # 10.8->10.6) so walls no longer read squat under an oversized roof;
    # west gable fenestrated + projecting bay; south ell asymmetrical
    # (projecting cross gable, varied sash rhythm, irregular battens);
    # diaper irregular/jittered and subtler; half-timber somber grey.
    # Stage-7 (re-judge fix): diaper at subtle slate scale/tone on a LIGHTER
    # grey slate roof (was overscaled red/white polka on near-black);
    # dormer/all glazing dark slate via material split (was red accent);
    # unexplained red wall stripe removed (trim girt); bays legible with
    # corner boards/bands; taller pilastered chimneys; sash to scale.
    def massing():
        s.walls(-0.5,9.5,-8.0,13.0,0,5.5)
        full=[(-0.5-0.5,5.5),(4.5,10.6),(9.5+0.5,5.5)]
        clip=[(-1.0,5.5),(4.5,9.6),(10.0,5.5)]
        _profile(s,"v",[(-8.5,clip),(-8.0,clip),(-7.0,full),(12.0,full),
                        (13.0,clip),(13.5,clip)],cap_idx=(1,4))
        s.walls(-16.5,-0.5,-6.0,10.0,0,5.5)
        efull=[(-6.5,5.5),(2.0,9.5),(10.5,5.5)]
        eclip=[(-6.5,5.5),(2.0,8.7),(10.5,5.5)]
        _profile(s,"u",[(-17.0,eclip),(-16.5,eclip),(-15.5,efull),(-0.2,efull)],
                 cap_idx=(1,))
        s.band(-0.5,9.5,-8.0,13.0,0,0.55,mat="stone",off=0.1)
        s.band(-16.5,-0.5,-6.0,10.0,0,0.55,mat="stone",off=0.1)
    def cross_gable(axis,centre,width,frm,to,eave,ridge,face_wins):
        """One varied cross gable: jerkinhead outer end, panelled vergeboards,
        king-post + diagonal half-timber on its front. face_wins=[(off,w,h0,h1)]"""
        if axis=="u":  # projects east (sgn+1) or west (sgn-1, stage-9 bay)
            sgn=1 if to>frm else -1
            s.walls(min(frm,to),max(frm,to),centre-width/2,centre+width/2,0,eave)
            full=[(centre-width/2-0.32,eave),(centre,ridge),(centre+width/2+0.32,eave)]
            clip=[(centre-width/2-0.32,eave),(centre,ridge-0.85),(centre+width/2+0.32,eave)]
            _profile(s,"u",[(frm,full),(to-sgn*0.85,full),(to,clip),(to+sgn*0.38,clip)],cap_idx=(2,))
            _strip(s,(to+sgn*0.05,centre-width/2-0.3,eave-0.05),(to+sgn*0.05,centre,ridge-0.82),(sgn,0),w=0.3)
            _strip(s,(to+sgn*0.05,centre+width/2+0.3,eave-0.05),(to+sgn*0.05,centre,ridge-0.82),(sgn,0),w=0.3)
            # king post + braces + half-timber uprights on gable front
            _strip(s,(to+sgn*0.04,centre,eave-0.4),(to+sgn*0.04,centre,ridge-1.0),(sgn,0),w=0.2)
            _strip(s,(to+sgn*0.04,centre,eave+0.9),(to+sgn*0.04,centre-width/2+0.25,eave-0.25),(sgn,0),w=0.16)
            _strip(s,(to+sgn*0.04,centre,eave+0.9),(to+sgn*0.04,centre+width/2-0.25,eave-0.25),(sgn,0),w=0.16)
            seg=((to,centre-width/2),(to,centre+width/2)) if sgn>0 else ((to,centre+width/2),(to,centre-width/2))
            for off,w,h0,h1 in face_wins:
                tt=(off+width/2)/width if sgn>0 else (width/2-off)/width
                _win6(s,seg,tt,w,h0,h1)
            # board-and-batten uprights flanking front windows
            for off in (-width/2+0.28,width/2-0.28):
                s.box(min(to-0.02,to+sgn*0.14),max(to-0.02,to+sgn*0.14),centre+off-0.08,centre+off+0.08,0.55,eave,mat="trim")
        else:  # projects north/south, front plane v=to, cross=u
            s.walls(centre-width/2,centre+width/2,min(frm,to),max(frm,to),0,eave)
            sgn=1 if to>frm else -1
            full=[(centre-width/2-0.32,eave),(centre,ridge),(centre+width/2+0.32,eave)]
            clip=[(centre-width/2-0.32,eave),(centre,ridge-0.85),(centre+width/2+0.32,eave)]
            st=[(frm,full),(to-sgn*0.85,full),(to,clip),(to+sgn*0.38,clip)]
            _profile(s,"v",st,cap_idx=(2,))
            _strip(s,(centre-width/2-0.3,to+sgn*0.05,eave-0.05),(centre,to+sgn*0.05,ridge-0.82),(0,sgn),w=0.3)
            _strip(s,(centre+width/2+0.3,to+sgn*0.05,eave-0.05),(centre,to+sgn*0.05,ridge-0.82),(0,sgn),w=0.3)
            _strip(s,(centre,to+sgn*0.04,eave-0.4),(centre,to+sgn*0.04,ridge-1.0),(0,sgn),w=0.2)
            _strip(s,(centre,to+sgn*0.04,eave+0.9),(centre-width/2+0.25,to+sgn*0.04,eave-0.25),(0,sgn),w=0.16)
            _strip(s,(centre,to+sgn*0.04,eave+0.9),(centre+width/2-0.25,to+sgn*0.04,eave-0.25),(0,sgn),w=0.16)
            seg=((centre-width/2,to),(centre+width/2,to)) if sgn>0 else ((centre+width/2,to),(centre-width/2,to))
            for off,w,h0,h1 in face_wins:
                t=(off+width/2)/width if sgn>0 else (width/2-off)/width
                _win6(s,seg,t,w,h0,h1)
            for off in (-width/2+0.28,width/2-0.28):
                s.box(centre+off-0.08,centre+off+0.08,to-0.02,to+0.14,0.55,eave,mat="trim") \
                    if sgn>0 else s.box(centre+off-0.08,centre+off+0.08,to-0.14,to+0.02,0.55,eave,mat="trim")
    def identity():
        # north entrance gable (tall, narrow) + door; south gable (broad)
        cross_gable("v",4.5,3.2,12.4,14.7,5.5,8.9,[(0,0.85,4.55,6.15)])
        _door(s,((2.9,14.7),(6.1,14.7)),0.5,1.1,0.42,3.05)
        s.steps(((2.9,14.7),(6.1,14.7)),0.5,w=2.4,top=0.42,n=3)
        cross_gable("v",4.9,4.3,-7.4,-9.9,5.5,9.4,
                    [(-0.95,0.9,1.15,3.15),(0.95,0.9,1.15,3.15),(0,0.82,4.8,6.4)])
        # east cross gables: three deliberately varied units (width/ridge/
        # projection/window rhythm all differ, per fragmented elevations)
        cross_gable("u",-4.4,2.9,9.0,10.55,5.5,8.0,[(0,0.88,1.2,3.15),(0,0.72,4.6,5.95)])
        cross_gable("u",2.6,4.5,9.0,11.35,5.5,9.2,
                    [(-1.05,0.9,1.1,3.2),(1.05,0.9,1.1,3.2),(0,0.9,4.85,6.5)])
        cross_gable("u",9.4,2.55,9.0,10.35,5.5,8.4,[(0,1.0,1.2,3.25)])
        # ell north gables varied; west end gable fenestrated
        cross_gable("v",-13.7,3.0,9.4,11.25,5.5,8.2,[(0,0.9,1.2,3.2),(0,0.7,4.65,6.0)])
        cross_gable("v",-7.4,4.1,9.4,11.55,5.5,8.9,
                    [(-0.95,0.88,1.15,3.2),(0.95,0.88,1.15,3.2),(0,0.8,4.75,6.3)])
        # stage-9 WEST gable elevation fenestrated (was near-blank broad
        # gable): off-centre projecting gabled bay on the south half,
        # varied sash north half, paired upper sash + attic light in the
        # gable, board-and-batten uprights and diagonal half-timber
        cross_gable("u",-3.1,3.1,-15.6,-17.55,4.55,7.35,
                    [(0,0.92,1.15,3.35),(0,0.7,4.75,5.95)])
        for v,w,h0,h1 in ((1.4,0.95,1.15,3.4),(5.3,0.82,1.35,3.15),(8.3,0.9,1.15,3.3)):
            _win6(s,((-16.5,10.0),(-16.5,-6.0)),(10.0-v)/16.0,w,h0,h1)
        for v in (0.2,3.8):  # paired upper sash under the gable
            _win6(s,((-16.5,10.0),(-16.5,-6.0)),(10.0-v)/16.0,0.78,4.35,5.95)
        _win6(s,((-16.5,10.0),(-16.5,-6.0)),(10.0-2.0)/16.0,0.66,6.55,7.65)
        for v in (-5.6,6.9,9.5):
            s.box(-16.66,-16.48,v-0.08,v+0.08,0.55,5.5,mat="trim")
        _strip(s,(-16.56,4.6,3.6),(-16.56,7.6,5.35),(-1,0),w=0.16)
        _strip(s,(-16.56,7.6,3.6),(-16.56,4.6,5.35),(-1,0),w=0.16)
        # semi-octagonal bays: parlor east (between cross gables), dining south
        # east bay: prism on u=9.5 flank via rotated octbay coords (manual pts)
        pts=[(9.4,5.15),(10.15,5.15),(10.85,5.85),(10.85,7.15),(10.15,7.85),(9.4,7.85)]
        s.prism(pts,0.5,3.9,mat="wall"); s.pyramid(10.1,6.5,0.95,1.55,3.9,4.65,mat="roof")
        for seg in [(pts[1],pts[2]),(pts[2],pts[3]),(pts[3],pts[4])]:
            _win6(s,seg,0.5,0.72,1.05,3.35)
        for (cu,cv) in pts[1:5]:  # bay corner boards + head/sill bands
            s.box(cu-0.09,cu+0.09,cv-0.09,cv+0.09,0.5,3.9,mat="trim")
        s.box(10.0,10.98,5.7,7.3,3.68,3.92,mat="trim")
        s.box(10.0,10.98,5.7,7.3,0.5,0.74,mat="trim")
        faces=_octbay(s,0.9,-8.0,-1,3.1,1.55,0.5,3.9)
        for seg in faces:
            _win6(s,(seg[1],seg[0]),0.5,0.78,1.05,3.35)
        for (cu,cv) in [(-0.65,-8.85),(0.09,-9.55),(1.71,-9.55),(2.45,-8.85)]:
            s.box(cu-0.09,cu+0.09,cv-0.09,cv+0.09,0.5,3.9,mat="trim")
        s.box(-0.05,1.85,-9.68,-8.9,3.68,3.92,mat="trim")
        s.box(-0.05,1.85,-9.68,-8.9,0.5,0.74,mat="trim")
        # fenestrate formerly blank walls: south ell, north ell between
        # gables, north/south main beside gables, east main between gables
        # stage-9 south ell ASYMMETRICAL Stick rhythm (was regularised row):
        # projecting cross gable off-centre, sash widths/heights/sills all
        # vary, a close pair east, diagonal braces between
        cross_gable("v",-8.7,2.7,-5.2,-7.65,5.5,8.35,
                    [(0,0.95,1.1,3.45),(0,0.68,4.7,6.0)])
        for u,w,h0,h1 in ((-14.9,0.85,1.2,3.35),(-12.3,1.0,1.05,3.45),
                          (-5.1,0.8,1.4,3.1),(-3.55,0.72,1.2,3.3),(-2.35,0.72,1.2,3.3)):
            _win6(s,((-16.5,-6.0),(-0.5,-6.0)),(u+16.5)/16.0,w,h0,h1)
        _strip(s,(-13.9,-6.06,3.65),(-11.3,-6.06,5.3),(0,-1),w=0.16)
        _strip(s,(-6.3,-6.06,5.3),(-4.3,-6.06,3.65),(0,-1),w=0.16)
        for u in (-10.6,-3.4):
            _win6(s,((-0.5,10.0),(-16.5,10.0)),(-0.5-u)/16.0,0.9,1.2,3.25)
        for u in (0.6,8.2):
            _win6(s,((-0.5,13.0),(9.5,13.0)),(u+0.5)/10.0,0.9,1.15,3.3)
            _win6(s,((-0.5,13.0),(9.5,13.0)),(u+0.5)/10.0,0.8,4.5,6.05)
        _win6(s,((9.5,-8.0),(-0.5,-8.0)),(9.5-8.3)/10.0,0.92,1.1,3.35)
        # east wall between units carries the parlor bay; no blank left
        # varied dormers, hand-built so glazing is dark slate (material
        # split), never the red accent s.dormer defaults to
        def dormer7(u,v,face,h_base,w,h,depth):
            if face in "SN":
                sgn=1 if face=="S" else -1; v1=v+sgn*depth
                s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,
                        sides="EW"+("S" if face=="S" else "N"))
                s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,
                             h_base+h+w*0.55,axis="v",over=0.12)
                seg=((u-w/2,v),(u+w/2,v)) if face=="S" else ((u+w/2,v),(u-w/2,v))
            else:
                sgn=1 if face=="W" else -1; u1=u+sgn*depth
                s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,
                        sides="NS"+("W" if face=="W" else "E"))
                s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,
                             h_base+h+w*0.55,axis="u",over=0.12)
                seg=((u,v-w/2),(u,v+w/2)) if face=="E" else ((u,v+w/2),(u,v-w/2))
            _win6(s,seg,0.5,w*0.55,h_base+0.28,h_base+h-0.22)
        dormer7(-5.2,-5.55,"S",5.75,w=1.7,h=1.85,depth=1.9)
        dormer7(-13.6,-5.55,"S",5.75,w=1.15,h=1.45,depth=1.6)
        dormer7(9.15,-7.0,"E",5.95,w=1.05,h=1.4,depth=1.5)
        dormer7(-3.2,9.55,"N",5.75,w=1.3,h=1.6,depth=1.7)
        # tall pilastered chimney stacks (brick accent, trim pilasters/caps)
        for cu,cv,h1,w in ((4.5,9.5,12.65,1.1),(4.5,-4.5,12.65,1.1),(-11.0,2.0,11.6,1.0)):  # tall pilastered stacks
            s.chimney(cu,cv,8.2,h1,w=w,mat="accent")
            for du in (-w/2+0.1,w/2-0.1):
                s.box(cu+du-0.09,cu+du+0.09,cv-w/2-0.06,cv-w/2+0.06,8.6,h1-0.25,mat="trim")
                s.box(cu+du-0.09,cu+du+0.09,cv+w/2-0.06,cv+w/2+0.06,8.6,h1-0.25,mat="trim")
            s.box(cu-w/2-0.16,cu+w/2+0.16,cv-w/2-0.16,cv+w/2+0.16,h1-0.55,h1-0.38,mat="trim")
    def diaper():
        # Red/gray slate diaper at SLATE scale and tone: small diamonds
        # (~0.44 m across, ~0.95 m rhythm) in dull slate-red / light grey,
        # both close to the light grey roof field -- a woven pattern in the
        # slope, not overscaled red/white polka dots.
        def diamond(pts,mat):
            _quad(s,mat,[pts[0],pts[1],pts[2],pts[3]])
        # stage-9: IRREGULAR diaper -- deterministic jitter in position
        # and size, ~1 in 6 diamonds omitted (weathered/replaced slates),
        # tones close to the roof field: woven, not mechanically regular
        def jit(a,b): return (((a*37+b*17)%11)-5)/5.0  # -1..1, stable
        for ri,t in enumerate((0.30,0.47,0.63,0.79,0.92)):
            u=10.0-5.5*t+0.06; h=5.5+5.1*t+0.05
            for ci in range(19):
                if (ci*3+ri*7)%6==4: continue
                v=-6.8+ci*1.02+(0.51 if ri%2 else 0)+0.13*jit(ci,ri)
                if v>11.6: continue
                k=0.82+0.16*abs(jit(ri,ci)); uu=u+0.07*jit(ci+9,ri); hh=h+0.06*jit(ri+4,ci)
                mat="slate-red" if (ci+ri)%2 else "slate-light"
                diamond([(uu,v-0.18*k,hh),(uu-0.12*k,v,hh+0.14*k),(uu,v+0.18*k,hh),(uu+0.12*k,v,hh-0.14*k)],mat)
        for ri,t in enumerate((0.34,0.53,0.71,0.88)):
            v=-6.5+8.5*t-0.05; h=5.5+4.0*t+0.05
            for ci in range(15):
                if (ci*5+ri*3)%6==2: continue
                u=-15.5+ci*1.02+(0.51 if ri%2 else 0)+0.13*jit(ci+3,ri)
                if u>-1.4: continue
                k=0.82+0.16*abs(jit(ci,ri+6)); vv=v+0.07*jit(ri,ci+8); hh=h+0.05*jit(ci+2,ri)
                mat="slate-red" if (ci+ri)%2 else "slate-light"
                diamond([(u-0.19*k,vv,hh),(u,vv+0.17*k,hh+0.12*k),(u+0.19*k,vv,hh),(u,vv-0.17*k,hh-0.12*k)],mat)
            v2=10.5-8.5*t+0.05
            for ci in range(15):
                if (ci*7+ri*5)%6==3: continue
                u=-15.5+ci*1.02+(0.51 if ri%2 else 0)+0.13*jit(ci+6,ri+2)
                if u>-1.4: continue
                k=0.82+0.16*abs(jit(ri+8,ci)); vv=v2+0.07*jit(ci,ri+11); hh=h+0.05*jit(ri+1,ci+5)
                mat="slate-light" if (ci+ri)%2 else "slate-red"
                diamond([(u-0.19*k,vv,hh),(u,vv-0.17*k,hh+0.12*k),(u+0.19*k,vv,hh),(u,vv+0.17*k,hh-0.12*k)],mat)
    def refinement():
        # mock half-timber + board-and-batten: dark/light stick grid proud on
        # upper walls, horizontal girts, corner boards
        s.band(-0.5,9.5,-8.0,13.0,5.18,5.52,mat="trim",off=0.15)
        s.band(-16.5,-0.5,-6.0,10.0,5.18,5.52,mat="trim",off=0.15)
        # horizontal girt in trim (stage-7: unexplained red stripe removed)
        s.band(-0.5,9.5,-8.0,13.0,2.62,2.84,mat="trim",off=0.08)
        s.band(-16.5,-0.5,-6.0,10.0,2.62,2.84,mat="trim",off=0.08)
        for u in (-15.9,-13.8,-11.0,-10.15,-6.9,-4.35,-1.45):  # south: irregular
            s.box(u-0.08,u+0.08,-6.14,-5.98,0.55,5.5,mat="trim")
        for u in range(-16,0,2):
            s.box(u-0.08,u+0.08,9.98,10.14,0.55,5.5,mat="trim")
        for v in range(-7,13,2):
            s.box(9.48,9.64,v-0.08,v+0.08,0.55,5.5,mat="trim")
        for u in (0.2,2.2,6.8,8.8):
            s.box(u-0.08,u+0.08,12.98,13.14,0.55,5.5,mat="trim")
            s.box(u-0.08,u+0.08,-8.14,-7.98,0.55,5.5,mat="trim")
        # diagonal half-timber braces on north + south main fronts
        for u0,u1,v,sgn in ((-0.3,2.6,13.05,1),(6.4,9.3,13.05,1),
                            (-0.3,2.4,-8.05,-1),(7.2,9.3,-8.05,-1)):
            _strip(s,(u0,v,3.1),(u1,v,5.3),(0,sgn),w=0.17)
            _strip(s,(u1,v,3.1),(u0,v,5.3),(0,sgn),w=0.17)
        diaper()
    massing(); identity(); refinement()
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5m/ridge 10.6m (stage-9: taller wall storey, roof rise reduced vs stage-7 4.6/10.8 squat-wall proportion); outsized 1.5-story Stick house, roof brought down low, text+photo; Overture h7.22 mid-slope.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    # Material split: documented materials beyond wall/roof/trim/accent
    # (glazing, brick, stone, slate tones...) are appended as explicit
    # primitives with their own baseColorFactor, so no colour is borrowed
    # from an unrelated element.
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    res=write_model(SPEC,geom,HERE,"candidate",stage=9,
                    texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]][:3]+[1]
    if extra:
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        def add_view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data)
            v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            d["bufferViews"].append(v); return len(d["bufferViews"])-1
        for name,bucket in extra.items():
            pos,norm,uv,idx=(bucket["positions"],bucket["normals"],
                             bucket["uvs"],bucket["indices"])
            pv=add_view(struct.pack(f"<{len(pos)}f",*pos),34962)
            nv=add_view(struct.pack(f"<{len(norm)}f",*norm),34962)
            tv=add_view(struct.pack(f"<{len(uv)}f",*uv),34962)
            iv=add_view(struct.pack(f"<{len(idx)}I",*idx),34963)
            xs,ys,zs=pos[0::3],pos[1::3],pos[2::3]; base=len(d["accessors"])
            d["accessors"].extend([
                {"bufferView":pv,"componentType":5126,"count":len(xs),"type":"VEC3",
                 "min":[min(xs),min(ys),min(zs)],"max":[max(xs),max(ys),max(zs)]},
                {"bufferView":nv,"componentType":5126,"count":len(xs),"type":"VEC3"},
                {"bufferView":tv,"componentType":5126,"count":len(xs),"type":"VEC2"},
                {"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"}])
            d["materials"].append({"name":name,"doubleSided":True,
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name][:3]+[1],
                "roughnessFactor":0.9,"metallicFactor":0}})
            d["meshes"][0]["primitives"].append({
                "attributes":{"POSITION":base,"NORMAL":base+1,"TEXCOORD_0":base+2},
                "indices":base+3,"material":len(d["materials"])-1})
        d["buffers"][0]={"byteLength":len(buf),
            "uri":"data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()}
    p.write_text(json.dumps(d,separators=(",",":")))
    return res
def main():
    print(REF,write_candidate())
if __name__=="__main__":
    main()
