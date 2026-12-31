#!/usr/bin/env python3
"""Bird's Nest, The (82000130), Newport, Newport County, RI.
Evidence: Birds Nest mid-18th-century frame clapboard house: main body 2.5-story flank-gable three-by-two-bay about 27 feet square, two-story gable rear ell about 18 feet square with small back chimney, large stone/brick chimney behind main ridge; additions: vestibule, south kitchen/bath addition, two two-story semi-octagonal bay windows south and north, front porch with panelled Greek Revival piers, Gothic trefoil fret cornice, clapboard end walls with glazed lancet windows; Greek Revival raking cornices, recessed-panel corner pilasters, plain plank casings, 6/6 sash (south bay floor-length triple-hung), sidelighted Federal/Greek entrance, fieldstone foundation. Photo1 front: white clapboard, dark flank-gable roof, porch with fretwork.
Match: Chosen e108bffe v2 score30.4 dist29.6m name Birds Nest area118.3m2; documented main 27ft sq + ell 18ft sq + additions ~=118m2. Rejected nearer unnamed b37aee7b/21c412da (no name, wrong plan). Name+size convergence, flagged provisional (score<34).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -60 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge
fixes; stage-7 re-judge fixes (candidate): modest 6/6 sash everywhere, legible
pilasters/raking cornices, mortared fieldstone foundation tone, material split."""
import base64, json, struct, sys
from pathlib import Path
REF="82000130"; NAME="Bird's Nest, The"; GERS="e108bffe-b591-4b3e-8a9d-f15ce55f43e6"
ANG=-60; EAVE=5.6; TOTAL=8.1
WALL=[0.90, 0.88, 0.82]; ROOF=[0.32, 0.30, 0.27]; ACCENT=[0.14, 0.18, 0.16]; TRIM=[0.97, 0.95, 0.90]; TEXTURE="clapboard"
EXTRA={"glazing":[0.34,0.41,0.45], "fieldstone":[0.52,0.48,0.42], "stone-dark":[0.41,0.39,0.35], "stone-light":[0.63,0.59,0.51], "brick":[0.50,0.32,0.26], "panel":[0.72,0.70,0.64]}
ANCHOR=(-71.30191620, 41.50570270)
FOOTPRINTS=[
 {'gersId': 'e108bffe-b591-4b3e-8a9d-f15ce55f43e6', 'version': 2, 'outline': [[-71.3019049, 41.5057735], [-71.3020034, 41.5057313], [-71.3019275, 41.5056319], [-71.301829, 41.5056741], [-71.3019049, 41.5057735]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000050000002300ee6852d351c07bd7a02fbdc04440f991110654d351c02308a1cdbbc04440d690b8c752d351c03c28cd8bb8c0444000ff942a51d351c095f7ccedb9c044402300ee6852d351c07bd7a02fbdc04440",-71.30191620,41.50570270)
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
    # Stage-5: two-storey semi-octagonal bays on documented south/north
    # flanks; panelled piers + trefoil fret + lancet porch ends.
    # Stage-7 (re-judge fix): modest 6/6 sash at documented scale on EVERY
    # elevation (was tall black slabs; floor-length south-bay triple-hung
    # retained as the documented exception); single sidelighted door;
    # pilasters/raking cornices made legible (wider, prouder, panel tone,
    # double raking strip); mortared fieldstone foundation in varied stone
    # tones with mortar gaps (was dark brown band / checker blocks).
    def massing():
        s.walls(0.0,6.4,-4.2,4.2,0,5.6); s.roof_gable(0.0,6.4,-4.2,4.2,5.6,8.1,axis="u",over=0.4)
        s.walls(-6.4,0.2,-3.0,3.0,0,5.0); s.roof_gable(-6.4,0.2,-3.0,3.0,5.0,7.3,axis="u",over=0.35)
        # mortared FIELDSTONE foundation: mid-grey stone band (mortar tone)
        # with varied fieldstone blocks proud of it, mortar gaps between
        s.band(0.0,6.4,-4.2,4.2,0,0.62,mat="stone-light",off=0.1)
        s.band(-6.4,0.2,-3.0,3.0,0,0.55,mat="stone-light",off=0.09)
        tones=["fieldstone","stone-dark","stone-light","fieldstone","stone-dark","fieldstone"]
        for i,u in enumerate([0.5,1.55,2.6,3.65,4.7,5.75]):
            s.box(u-0.44,u+0.44,4.26,4.4,0.07,0.55,mat=tones[i])
            s.box(u-0.44,u+0.44,-4.4,-4.26,0.07,0.55,mat=tones[(i+2)%6])
        for i,v in enumerate([-3.4,-2.3,-1.2,-0.1,1.0,2.1,3.2]):  # east end
            s.box(6.46,6.6,v-0.44,v+0.44,0.07,0.55,mat=tones[i%6])
        for i,u in enumerate([-5.7,-4.65,-3.6,-2.55,-1.5,-0.45]):  # ell flanks
            s.box(u-0.42,u+0.42,3.05,3.18,0.06,0.48,mat=tones[(i+1)%6])
            s.box(u-0.42,u+0.42,-3.18,-3.05,0.06,0.48,mat=tones[(i+3)%6])
    def lancet(u,vc,sgn):
        # glazed traceried lancet in a porch end wall (u=const plane)
        def outline(w,h0,h1,off):
            pts=[(vc-w/2,h0),(vc+w/2,h0),(vc+w/2,h1-w*0.62),(vc,h1),(vc-w/2,h1-w*0.62)]
            cen=(u+sgn*off,vc,(h0+h1)/2)
            for i in range(len(pts)):
                a,b=pts[i],pts[(i+1)%len(pts)]
                _tri(s,"trim" if off<0.05 else "glazing",
                     [cen,(u+sgn*off,a[0],a[1]),(u+sgn*off,b[0],b[1])])
        outline(0.92,0.85,2.72,0.03); outline(0.72,0.95,2.62,0.07)
        _strip(s,(u+sgn*0.09,vc,0.95),(u+sgn*0.09,vc,2.35),(sgn,0),w=0.07)
        _strip(s,(u+sgn*0.09,vc-0.3,1.75),(u+sgn*0.09,vc+0.3,1.75),(sgn,0),w=0.06)
    def identity():
        # north flank bay (beside porch) + south flank bay, two-storey
        # semi-octagonal, windows on front + angled faces both floors
        faces=_octbay(s,5.15,4.2,1,2.5,1.5,0.5,5.05)
        for seg in faces:
            _win6(s,seg,0.5,0.66,1.2,2.7); _win6(s,seg,0.5,0.66,3.55,4.95)
        faces=_octbay(s,3.2,-4.2,-1,2.6,1.55,0.45,5.05)
        for seg in faces:
            # floor-length triple-hung sash, ground story south bay (documented)
            _win6(s,(seg[1],seg[0]),0.5,0.7,0.65,2.95)
            _win6(s,(seg[1],seg[0]),0.5,0.66,3.55,4.95)
        # entrance front (north flank): upper sash, door+sidelights under porch
        for u in (1.15,2.55):
            _win6(s,((0.0,4.2),(6.4,4.2)),u/6.4,0.82,3.8,5.3)
        _win6(s,((0.0,4.2),(6.4,4.2)),1.15/6.4,0.82,1.2,2.7)
        _door(s,((0.0,4.2),(6.4,4.2)),2.55/6.4,0.98,0.62,2.95)
        for u in (1.78,3.32):  # narrow sidelights
            _win6(s,((0.0,4.2),(6.4,4.2)),u/6.4,0.32,0.95,2.8)
        # front porch: panelled Greek Revival piers, trefoil fret cornice,
        # clapboard end walls with lancets
        s.box(0.3,4.0,4.2,5.9,3.3,3.52,mat="roof")
        s.box(0.3,4.0,5.72,5.9,2.92,3.32,mat="trim")          # fret band, front
        s.box(0.3,0.48,4.2,5.9,2.92,3.32,mat="trim")          # fret band, ends
        s.box(3.82,4.0,4.2,5.9,2.92,3.32,mat="trim")
        for i in range(9):  # pierced trefoils: dark discs + hanging teeth
            u=0.62+i*0.385
            s.win(((0.3,5.9),(4.0,5.9)),(u-0.3)/3.7,0.19,3.02,3.22,kind="disc")
            s.box(u-0.07,u+0.07,5.78,5.92,2.62,2.94,mat="trim")
            _tri(s,"trim",[(u-0.11,5.9,2.66),(u+0.11,5.9,2.66),(u,5.9,2.42)])
        for v in (4.65,5.15,5.6):
            s.win(((0.3,4.2),(0.3,5.9)),(v-4.2)/1.7,0.2,3.02,3.22,kind="disc")
            s.win(((4.0,5.9),(4.0,4.2)),(5.9-v)/1.7,0.2,3.02,3.22,kind="disc")
        for u in (0.62,2.15,3.68):  # panelled piers (square, recessed panel)
            s.box(u-0.19,u+0.19,5.42,5.8,0.4,2.92,mat="trim")
            s.box(u-0.11,u+0.11,5.78,5.86,0.75,2.55,mat="wall")
            s.box(u-0.26,u+0.26,5.36,5.86,2.68,2.94,mat="trim")
            s.box(u-0.26,u+0.26,5.36,5.86,0.4,0.68,mat="trim")
        s.walls(0.3,0.48,4.2,5.9,0.4,2.92,sides="W")
        s.walls(3.82,4.0,4.2,5.9,0.4,2.92,sides="E")
        lancet(0.3,5.05,-1); lancet(4.0,5.05,1)
        s.steps(((0.0,4.2),(6.4,4.2)),2.55/6.4,w=1.9,top=0.6,n=3)
        # south flank sash beside bay; ell flanks; gable ends fenestrated
        for u in (0.95,5.65):
            _win6(s,((6.4,-4.2),(0.0,-4.2)),(6.4-u)/6.4,0.82,1.2,2.7)
            _win6(s,((6.4,-4.2),(0.0,-4.2)),(6.4-u)/6.4,0.82,3.8,5.3)
        for u in (-5.2,-3.2,-1.2):
            _win6(s,((-6.4,3.0),(0.2,3.0)),(u+6.4)/6.6,0.8,1.2,2.65)
            _win6(s,((-6.4,3.0),(0.2,3.0)),(u+6.4)/6.6,0.8,3.5,4.9)
            _win6(s,((0.2,-3.0),(-6.4,-3.0)),(0.2-u)/6.6,0.8,1.2,2.65)
            _win6(s,((0.2,-3.0),(-6.4,-3.0)),(0.2-u)/6.6,0.8,3.5,4.9)
        for v in (-2.1,2.1):  # main east gable end, two bays
            _win6(s,((6.4,-4.2),(6.4,4.2)),(v+4.2)/8.4,0.82,1.2,2.7)
            _win6(s,((6.4,-4.2),(6.4,4.2)),(v+4.2)/8.4,0.82,3.8,5.3)
        _win6(s,((6.4,-4.2),(6.4,4.2)),0.5,0.62,6.25,7.3)
        for v in (-1.5,1.5):  # ell west gable end
            _win6(s,((-6.4,3.0),(-6.4,-3.0)),(3.0-v)/6.0,0.8,1.2,2.65)
            _win6(s,((-6.4,3.0),(-6.4,-3.0)),(3.0-v)/6.0,0.8,3.5,4.85)
        _win6(s,((-6.4,3.0),(-6.4,-3.0)),0.5,0.6,5.7,6.65)
        s.chimney(2.2,-0.8,6.6,8.75,w=0.95,mat="brick")  # large stone/brick stack
        s.chimney(-4.8,0,6.0,7.9,w=0.75,mat="brick")
    def refinement():
        # Greek Revival cornice, recessed-panel corner PILASTERS and RAKING
        # cornices made legible: wider/prouder trim against the clapboard,
        # panel tone in the recess, capital/base blocks, double raking strip
        s.band(0.0,6.4,-4.2,4.2,5.3,5.64,mat="trim",off=0.17)
        s.band(-6.4,0.2,-3.0,3.0,4.74,5.04,mat="trim",off=0.15)
        for u in (0.0,6.4):
            for v in (-4.2,4.2):
                s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.62,5.6,mat="trim")
                s.box(u-0.28,u+0.28,v-0.28,v+0.28,5.18,5.6,mat="trim")   # capital
                s.box(u-0.28,u+0.28,v-0.28,v+0.28,0.62,1.02,mat="trim")  # base
                # recessed panel on both exposed faces, in panel tone
                s.box(u-0.11,u+0.11,v+(0.2 if v>0 else -0.27),v+(0.27 if v>0 else -0.2),
                      1.25,4.95,mat="panel")
                s.box(u+(0.2 if u>3 else -0.27),u+(0.27 if u>3 else -0.2),
                      v-0.11,v+0.11,1.25,4.95,mat="panel")
        for ue,sgn,vm,hh in ((6.46,1,4.4,8.14),(-6.46,-1,3.2,7.34)):
            eave=5.52 if sgn>0 else 4.92
            _strip(s,(ue,-vm,eave),(ue,0.0,hh),(sgn,0),w=0.44,proud=0.17)
            _strip(s,(ue,vm,eave),(ue,0.0,hh),(sgn,0),w=0.44,proud=0.17)
            _strip(s,(ue,-vm+0.32,eave-0.3),(ue,0.0,hh-0.42),(sgn,0),w=0.2,proud=0.15)
            _strip(s,(ue,vm-0.32,eave-0.3),(ue,0.0,hh-0.42),(sgn,0),w=0.2,proud=0.15)
    massing(); identity(); refinement()
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 5.6m/ridge 8.1m from 2.5-story main block text+photo; Overture h6.13 between.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    # Material split: documented materials beyond wall/roof/trim/accent
    # (glazing, brick, stone, slate tones...) are appended as explicit
    # primitives with their own baseColorFactor, so no colour is borrowed
    # from an unrelated element.
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    res=write_model(SPEC,geom,HERE,"candidate",stage=7,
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
