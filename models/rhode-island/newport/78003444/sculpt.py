#!/usr/bin/env python3
"""Oak Glen (78003444), Portsmouth, Newport County, RI.
Evidence: Oak Glen c.1870s white-painted wood frame, clapboard front section, shingled older rear ell, T-shape, high brick basement; south two-story front high gambrel almost mansard with jerkinhead ends, three-bay main front, two large peak-roofed cross gables flanking small hip dormer, single first-story windows flanking central entrance with peak-roofed portico, stick-style plank corner/horizontal boards, louvered blinds, 6/6 sash, tall glazed oak door with sidelights; older 1.5-story gabled ell with dormers and one-story sitting porches both sides with chamfered piers/brackets and sawn railings. Photo1 from southwest shows steep cross gables, dark shutters, brick chimney.
Match: Chosen 7cad1dc1 v4 score21.1 dist18.9m area225.7m2 nearest footprint, T-plan (south front block + north ell) matches text; assumptive nearest<=25m convergence, flagged provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge
fixes; stage-7 re-judge fixes; stage-9 re-judge fixes (candidate): tall narrow
louvered 6/6 front sash (not checkerboard), continuous solid blinds,
continuous high brick basement across the front with glazed lights."""
import base64, json, struct, sys
from pathlib import Path
REF="78003444"; NAME="Oak Glen"; GERS="7cad1dc1-51a9-4e5d-be8e-e0e664cfa0d8"
ANG=0; EAVE=6.0; TOTAL=9.8
WALL=[0.94, 0.92, 0.87]; ROOF=[0.30, 0.27, 0.24]; ACCENT=[0.10, 0.14, 0.12]; TRIM=[0.96, 0.94, 0.89]; TEXTURE="clapboard"
EXTRA={"glazing":[0.32,0.40,0.45], "brick":[0.50,0.32,0.26], "oak":[0.45,0.32,0.20], "shingle":[0.66,0.60,0.50]}  # accent=louvered blinds only
ANCHOR=(-71.28128224, 41.55928219)
FOOTPRINTS=[
 {'gersId': '7cad1dc1-51a9-4e5d-be8e-e0e664cfa0d8', 'version': 4, 'outline': [[-71.2811946, 41.5592676], [-71.2812349, 41.5592669], [-71.2812375, 41.5593572], [-71.281334, 41.5593556], [-71.281333, 41.5593215], [-71.2813679, 41.5593209], [-71.2813638, 41.5591825], [-71.2811922, 41.5591853], [-71.2811946, 41.5592676]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000009000000f5b3a217ffd151c030dba91496c744409b7faac0ffd151c01e9eca0e96c744402a3a92cbffd151c01d64480499c744402f50526001d251c0d06adcf698c744404792205c01d251c08f39cfd897c744403b2982ee01d251c012bcc6d397c74440cfd14fdd01d251c06dffca4a93c74440fbb8910dffd151c0b5f3476293c74440f5b3a217ffd151c030dba91496c74440",-71.28128224,41.55928219)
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
    _face_quad(s,"trim",c,d,nu,0,w+0.12,h0-0.05,h1+0.05,0.07)
    _face_quad(s,mat,c,d,nu,0,w,h0,h1,0.13)
    _face_quad(s,"trim",c,d,nu,0,0.028,h0,h1,0.17)
    for f in (1/6,2/6,4/6,5/6):
        hh=h0+(h1-h0)*f
        _face_quad(s,"trim",c,d,nu,0,w,hh-0.011,hh+0.011,0.17)
    hm=(h0+h1)/2
    _face_quad(s,"trim",c,d,nu,0,w,hm-0.032,hm+0.032,0.175)  # meeting rail
    _face_quad(s,"trim",c,d,nu,0,w+0.18,h0-0.12,h0-0.04,0.15)  # sill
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
    # Stage-5: two-pitch gambrel-almost-mansard + jerkinheads, fenestrated
    # end/ell-end walls (inference in README), stick plank boards.
    # Stage-9 (re-judge fix): tall narrow louvered 6/6 front sash, continuous
    # solid blinds, continuous front brick basement with lights (see massing).
    # Stage-7 (re-judge fix): front sash/entrance at documented scale (single
    # shuttered 6/6 sash, single glazed oak door + narrow sidelights, not
    # black grids/double door); ell-porch chamfered piers + angular brackets
    # + beam/fascia; high brick basement (brick material, coursing, glazed
    # basement sash); taller brick chimneys; shingled ell in shingle tone.
    def massing():
        s.walls(-6.8,7.5,-11.0,-1.6,0,6.0)
        # gambrel/mansard profile (v,h): steep lower pitch, shallow upper,
        # clipped end profile = jerkinhead gable ends
        full=[(-11.45,6.0),(-9.75,8.55),(-6.3,9.8),(-2.85,8.55),(-1.15,6.0)]
        clip=[(-11.45,6.0),(-9.95,8.25),(-6.3,8.95),(-2.65,8.25),(-1.15,6.0)]
        _profile(s,"u",[(-7.25,clip),(-6.8,clip),(-5.85,full),(6.55,full),
                        (7.5,clip),(7.95,clip)],cap_idx=(1,4))
        # older shingled ell (trim tone) + gable roof with jerkinhead north end
        s.walls(-4.3,3.7,-1.6,8.3,0,4.4,mat="shingle")
        efull=[(-4.65,4.4),(-0.3,7.4),(4.05,4.4)]
        eclip=[(-4.65,4.4),(-0.3,6.55),(4.05,4.4)]
        _profile(s,"v",[(-1.9,efull),(7.45,efull),(8.3,eclip),(8.68,eclip)],
                 cap_idx=(2,))
        # HIGH brick basement (documented, well lighted at rear on sloping
        # grade): brick material proud of the clapboard, mortar coursing
        # lines, small glazed basement sash with trim casing
        s.band(-6.8,7.5,-11.0,-1.6,0,1.12,mat="brick",off=0.14)
        s.band(-4.3,3.7,-1.6,8.3,0,0.98,mat="brick",off=0.12)
        # stage-9: basement CONTINUOUS across the front -- plinth bands on
        # the projecting cross gables too (same 1.12 m height/water table as
        # the recessed centre front), so the brick reads as one high
        # basement stepped in plan, not corner/centre patches
        for u in (-4.0,4.7):
            s.band(u-1.7,u+1.7,-11.7,-8.6,0,1.12,mat="brick",off=0.14)
            s.band(u-1.7,u+1.7,-11.7,-8.6,1.12,1.24,mat="trim",off=0.16)
        for hh in (0.37,0.74):  # subtle mortar coursing, not bold stripes
            s.band(-6.8,7.5,-11.0,-1.6,hh,hh+0.025,mat="shingle",off=0.148)
            s.band(-4.3,3.7,-1.6,8.3,hh,hh+0.025,mat="shingle",off=0.128)
            for u in (-4.0,4.7):
                s.band(u-1.7,u+1.7,-11.7,-8.6,hh,hh+0.025,mat="shingle",off=0.148)
        s.band(-6.8,7.5,-11.0,-1.6,1.12,1.24,mat="trim",off=0.16)  # water table
        # glazed basement lights across the front: cross-gable faces +
        # recessed centre front either side of the entrance steps
        # (segments offset out to the brick band face so glazing sits proud
        # of the plinth, not buried behind it)
        for u in (-4.0,4.7):
            _win6(s,((u-1.7,-11.86),(u+1.7,-11.86)),0.5,0.58,0.32,0.94)
        for u in (-1.9,2.6):
            _win6(s,((-6.8,-11.16),(7.5,-11.16)),(u+6.8)/14.3,0.58,0.32,0.94)
        for v in (1.6,4.6,7.2):  # rear/side basement lights (sloping grade)
            _win6(s,((3.84,-1.6),(3.84,8.3)),(v+1.6)/9.9,0.62,0.26,0.86)
            _win6(s,((-4.44,8.3),(-4.44,-1.6)),(8.3-v)/9.9,0.62,0.26,0.86)
    def identity():
        # south front: two peak cross gables flanking hip dormer, 3 bays
        for u in (-4.0,4.7):
            s.walls(u-1.7,u+1.7,-11.7,-8.6,0,6.0)
            s.roof_gable(u-1.7,u+1.7,-11.7,-8.6,6.0,9.3,axis="v",over=0.3)
            # plank vergeboards with triangular-cutout rhythm (proud strips
            # + small accent teeth) on the cross-gable front
            _strip(s,(u-1.85,-11.72,5.95),(u,-11.72,9.32),(0,-1),w=0.3)
            _strip(s,(u+1.85,-11.72,5.95),(u,-11.72,9.32),(0,-1),w=0.3)
            for f in (0.22,0.45,0.68):
                for sgn in (-1,1):
                    uu=u+sgn*1.85*(1-f); hh=5.95+3.37*f
                    s.box(uu-0.09,uu+0.09,-11.86,-11.7,hh-0.3,hh,mat="trim")
            # stage-9: single TALL NARROW shuttered 6/6 sash per floor
            # (photo: ~0.68 m wide x 1.75 m tall, height >> width) with
            # CONTINUOUS solid louvered blinds -- one dark panel each side
            # with a single mid-rail, no segmented/checkerboard slat lines
            for h0,h1 in ((1.35,3.10),(4.05,5.80)):
                _win6(s,((u-1.7,-11.7),(u+1.7,-11.7)),0.5,0.68,h0,h1)
                for du in (-0.50,0.50):  # continuous louvered blinds
                    s.box(u+du-0.13,u+du+0.13,-11.86,-11.72,h0,h1,mat="accent")
                    s.box(u+du-0.13,u+du+0.13,-11.89,-11.86,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat="accent")
        # small hip-roofed centre dormer on the steep lower pitch
        s.walls(-0.35,1.05,-11.15,-9.55,6.35,7.8,sides="EWS")
        s.pyramid(0.35,-10.35,0.88,0.98,7.8,8.55,mat="roof")
        _win6(s,((-0.35,-11.15),(1.05,-11.15)),0.5,0.62,6.62,7.58)
        # tall SINGLE fully-glazed oak door (small square panes, flat
        # muntins) + narrow sidelights; peak portico echoing cross gables
        _door(s,((-6.8,-11.0),(7.5,-11.0)),(0.35+6.8)/14.3,1.05,1.0,3.35,mat="oak")
        for u in (-0.48,1.18):
            _win6(s,((-6.8,-11.0),(7.5,-11.0)),(u+6.8)/14.3,0.34,1.15,3.2)
        for u in (-1.15,1.85):
            s.column(u,-12.35,0.55,3.45,r=0.13)
            s.box(u-0.2,u+0.2,-12.55,-12.15,3.05,3.45,mat="trim")  # bracket block
        s.roof_gable(-1.55,2.25,-12.6,-10.9,3.45,4.65,axis="v",over=0.15)
        _strip(s,(-1.62,-12.62,3.42),(0.35,-12.62,4.68),(0,-1),w=0.24)
        _strip(s,(2.32,-12.62,3.42),(0.35,-12.62,4.68),(0,-1),w=0.24)
        s.steps(((-6.8,-11.0),(7.5,-11.0)),(0.35+6.8)/14.3,w=2.4,top=0.95,n=4)
        # end walls of front block (inferred rhythm, labelled): two bays,
        # both floors, blinds; small gable window in jerkinhead end
        for ue,sgn in ((-6.8,-1),(7.5,1)):
            seg=((ue,-1.6),(ue,-11.0)) if sgn<0 else ((ue,-11.0),(ue,-1.6))
            for v in (-8.9,-3.9):
                t=(v+11.0)/9.4 if sgn>0 else (-1.6-v)/9.4
                for h0,h1 in ((1.35,3.10),(4.05,5.80)):
                    _win6(s,seg,t,0.68,h0,h1)
                    for dv in (-0.50,0.50):  # continuous blinds, as front
                        s.box(ue+sgn*0.08-0.06,ue+sgn*0.08+0.06,v+dv-0.13,v+dv+0.13,h0,h1,mat="accent")
            _win6(s,seg,0.5,0.62,6.6,7.75)
        # ell: side windows, dormers, north gable end fenestrated
        for v in (1.2,4.2,7.0):
            _win6(s,((3.7,-1.6),(3.7,8.3)),(v+1.6)/9.9,0.82,1.45,2.95)
            _win6(s,((-4.3,8.3),(-4.3,-1.6)),(8.3-v)/9.9,0.82,1.45,2.95)
        def dormer7(u,v,face,h_base,w,h,depth):
            # hand-built dormer: glazing material, not blinds-accent default
            sgn=1 if face=="W" else -1; u1=u+sgn*depth
            s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,
                    sides="NS"+("W" if face=="W" else "E"),mat="shingle")
            s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,
                         h_base+h+w*0.55,axis="u",over=0.12)
            seg=((u,v-w/2),(u,v+w/2)) if face=="E" else ((u,v+w/2),(u,v-w/2))
            _win6(s,seg,0.5,w*0.55,h_base+0.24,h_base+h-0.18)
        dormer7(3.55,3.2,"E",4.55,w=1.1,h=1.3,depth=1.3)
        dormer7(-4.15,3.2,"W",4.55,w=1.1,h=1.3,depth=1.3)
        dormer7(3.55,6.4,"E",4.55,w=1.0,h=1.2,depth=1.2)
        for u in (-2.2,1.6):
            _win6(s,((-4.3,8.3),(3.7,8.3)),(u+4.3)/8.0,0.82,1.45,2.95)
        _win6(s,((-4.3,8.3),(3.7,8.3)),0.4625,0.68,4.85,6.0)
        # sitting porches both sides (photo 3): CHAMFERED piers (octagonal
        # prism, cut corners read in render) with angular ornamental
        # brackets splaying to a porch beam, fascia-edged roof (not a slab),
        # sawn/pierced railing of vertical boarding
        for u0,u1 in ((-7.0,-4.3),(3.7,6.5)):
            s.box(u0,u1,0.2,6.2,3.08,3.28,mat="roof")
            s.box(u0-0.04,u1+0.04,0.14,6.26,2.88,3.1,mat="trim")  # fascia/beam
            ue=u0+0.28 if u0<0 else u1-0.28  # outer pier line
            for v in (0.5,3.2,5.9):
                r=0.2; ch=0.09
                pts=[(ue-r,v-ch),(ue-r+ch,v-r),(ue+r-ch,v-r),(ue+r,v-ch),
                     (ue+r,v+ch),(ue+r-ch,v+r),(ue-r+ch,v+r),(ue-r,v+ch)]
                s.prism(pts,0.2,2.88,mat="trim")
                s.box(ue-0.27,ue+0.27,v-0.27,v+0.27,0.2,0.48,mat="trim")   # base
                s.box(ue-0.27,ue+0.27,v-0.27,v+0.27,2.55,2.88,mat="trim")  # capital
                # angular brackets: diagonal struts pier-head -> beam, both
                # along the porch (v) and inward (u), proud trim strips
                sgn=-1 if u0<0 else 1
                for dv in (-0.85,0.85):
                    _strip(s,(ue,v,2.15),(ue,v+dv,2.92),(sgn,0),w=0.17,proud=0.16)
                _strip(s,(ue,v,2.15),(ue-sgn*0.85,v,2.92),(0,1),w=0.17,proud=0.16)
            # sawn railing: top/bottom rails + vertical boarding balusters
            s.box(ue-0.07,ue+0.07,0.35,6.05,1.18,1.32,mat="trim")
            s.box(ue-0.07,ue+0.07,0.35,6.05,0.42,0.56,mat="trim")
            for i in range(17):
                v=0.55+i*0.33
                s.box(ue-0.045,ue+0.045,v-0.07,v+0.07,0.5,1.24,mat="trim")
        s.chimney(-5.6,-6.2,7.6,11.05,w=0.95,mat="brick")  # tall stack, photo 1
        s.chimney(-0.3,6.8,6.2,8.55,w=0.8,mat="brick")
        s.chimney(1.8,3.4,6.4,8.7,w=0.7,mat="brick")
    def refinement():
        # stick style: plank corner boards + horizontal member at 2nd floor,
        # vertical plank boards between south bays (all proud trim)
        s.band(-6.8,7.5,-11.0,-1.6,3.22,3.52,mat="trim",off=0.13)
        s.band(-6.8,7.5,-11.0,-1.6,5.72,6.02,mat="trim",off=0.15)
        s.band(-4.3,3.7,-1.6,8.3,3.22,3.44,mat="trim",off=0.1)
        for u in (-6.8,7.5):
            for v in (-11.0,-1.6):
                s.box(u-0.17,u+0.17,v-0.17,v+0.17,0.95,6.0,mat="trim")
        for u in (-6.15,-2.15,2.85,6.85):
            s.box(u-0.14,u+0.14,-11.16,-10.98,0.95,6.0,mat="trim")
        for v in (-10.2,-6.4,-2.6):
            s.box(-6.96,-6.78,v-0.14,v+0.14,0.95,6.0,mat="trim")
            s.box(7.48,7.66,v-0.14,v+0.14,0.95,6.0,mat="trim")
    massing(); identity(); refinement()
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front eave 6.0m/ridge 9.8m from two-story gambrel/mansard text+photo (Overture h7.44 between); ell lower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
