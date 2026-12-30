#!/usr/bin/env python3
"""MANUAL bespoke: Hogeland House (07000465), Lewistown, 1900 Folk Victorian.
TEXT ONLY: Photos PDF p.1 is NPS not-digitized placeholder (viewed, labelled).
Read nomination S7 + continuation pp.1-2. Evidence: L-shaped, intersecting
gable asphalt roof, boxed eaves/full gable returns, gable-front wing west +
side-gable wing east facing SE onto W Montana St, shed-roof porch in ell on
east bay, bracketed gabled entry hood west bay, rectangular hipped bay window
west with paired 1/1 front + single sides, 2 upper 2/1 in front gable, gabled
dormer centre of side gable + small diamond stained-glass west of it, SW side
symmetrical centred brick chimney flanked by 2/1s with gabled dormers either
side above, NE gable-end 2 windows/story, rear gable-end centred chimney +
windows either side both stories, narrow hipped 1-story kitchen extension in
rear ell connecting garage, c.1945/1960 non-contributing 1.5-story front-gable
garage at north corner facing SE with paired X-brace doors + pent roof.
Footprint (uv: u NE along facade, v NW rear): main house u-7.43..3.96,
v-8.01..3.81; narrow kitchen u0.7..3.93 v3.81..9.18; garage u3.93..8.09
v1.25..9.18. Footprint merges house+kitchen+garage; garage modelled+flagged
non-contributing, otherwise NE footprint unexplained. Heights: 2 stories,
10-ft ceilings (interior acct) -> eave 6.3, ridge 9.1; Overture ML 3.98m
rejected as 1-story height, flagged. Colour unknown (no photo): pale clapboard
inferred, labelled.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'81b74d7e-cea0-4df5-8bd1-d0e531c031e2','version':2,
  'outline':[[-109.433342,47.065413],[-109.433415,47.06537],[-109.433369,47.065333],[-109.433451,47.065285],[-109.433349,47.065204],[-109.433235,47.065271],[-109.433314,47.065334],[-109.433273,47.065359],[-109.433342,47.065413]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "07000465", "81b74d7e-cea0-4df5-8bd1-d0e531c031e2"
_a = math.radians(40.6); EU = (math.cos(_a), math.sin(_a)); EV = (-math.sin(_a), math.cos(_a))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
EAVE, TOP = 6.3, 9.1
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def C(u, v): B.c = T(u, v)
    def wall(u0,v0,u1,v1,h,mat="wall",h0=0.0,off=0.0): B.wall(T(u0,v0),T(u1,v1),h,mat,h0,off)
    def seg(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
    def win(u0,v0,u1,v1,along,w,h0,h1,**kw):
        a,bb = seg(u0,v0,u1,v1); L = math.hypot(u1-u0, v1-v0); B.rect(a,bb,along/L,w,h0,h1,**kw)
    def door(u0,v0,u1,v1,along,**kw):
        a,bb = seg(u0,v0,u1,v1); L = math.hypot(u1-u0, v1-v0); B.door(a,bb,along/L,**kw)
    def box(u0,u1,v0,v1,h0,h1,mat="wall"):
        c = T((u0+u1)/2,(v0+v1)/2); yaw = math.atan2(-EU[1], EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[abs(u1-u0),h1-h0,abs(v1-v0)],yaw=yaw)
    def rq(mat,p1,p2,p3,p4):  # (u,v,h) quads
        B.roof_quad(mat,(T(p1[0],p1[1]),p1[2]),(T(p2[0],p2[1]),p2[2]),(T(p3[0],p3[1]),p3[2]),(T(p4[0],p4[1]),p4[2]))
    def tri(mat,p1,p2,p3):
        g.triangle(mat,P(T(p1[0],p1[1]),p1[2]),P(T(p2[0],p2[1]),p2[2]),P(T(p3[0],p3[1]),p3[2]))
    def gable_v(u0,u1,v0,v1,eave,top,over=0.35,mat="roof",gm="wall"):
        # ridge along v, gable faces SE/NW
        uc=(u0+u1)/2
        rq(mat,(u0-over,v0-over,eave),(u0-over,v1+over,eave),(uc,v1+over,top),(uc,v0-over,top))
        rq(mat,(u1+over,v1+over,eave),(u1+over,v0-over,eave),(uc,v0-over,top),(uc,v1+over,top))
        tri(gm,(u0,v0,eave),(u1,v0,eave),(uc,v0,top)); tri(gm,(u1,v1,eave),(u0,v1,eave),(uc,v1,top))
    def gable_u(u0,u1,v0,v1,eave,top,over=0.35,mat="roof",gm="wall"):
        vc=(v0+v1)/2
        rq(mat,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vc,top),(u0-over,vc,top))
        rq(mat,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vc,top),(u1+over,vc,top))
        tri(gm,(u1,v0,eave),(u1,v1,eave),(u1,vc,top)); tri(gm,(u0,v1,eave),(u0,v0,eave),(u0,vc,top))
    def hip(u0,u1,v0,v1,eave,top,inset,mat="roof"):
        rq(mat,(u0,v0,eave),(u1,v0,eave),(u1-inset,v0+inset,top),(u0+inset,v0+inset,top))
        rq(mat,(u1,v1,eave),(u0,v1,eave),(u0+inset,v1-inset,top),(u1-inset,v1-inset,top))
        rq(mat,(u1,v0,eave),(u1,v1,eave),(u1-inset,v1-inset,top),(u1-inset,v0+inset,top))
        rq(mat,(u0,v1,eave),(u0,v0,eave),(u0+inset,v0+inset,top),(u0+inset,v1-inset,top))
        box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.07,top,mat)
    def dormer_front(uc):  # on SE slope, facing SE (v-)
        C(uc,-7.4); box(uc-0.68,uc+0.68,-8.05,-6.55,4.85,7.05,"wall")
        gable_v(uc-0.68,uc+0.68,-8.05,-6.55,7.05,7.85,over=0.18)
        win(uc-0.68,-8.05,uc+0.68,-8.05,0.68,0.85,5.2,6.85,mullions=0)
    def dormer_sw(vc):  # on SW slope, facing SW (u-)
        C(-6.8,vc); box(-7.5,-6.0,vc-0.68,vc+0.68,4.85,7.05,"wall")
        gable_u(-7.5,-6.0,vc-0.68,vc+0.68,7.05,7.85,over=0.18)
        win(-7.5,vc-0.68,-7.5,vc+0.68,0.68,0.85,5.2,6.85,mullions=0)

    # ---- main house block ----
    U0,U1,V0,V1 = -7.43,3.96,-8.01,3.81; C((U0+U1)/2,(V0+V1)/2)
    for s in [(U0,V0,U1,V0),(U1,V0,U1,V1),(U1,V1,U0,V1),(U0,V1,U0,V0)]:
        wall(*s,EAVE); wall(*s,0.55,"trim",0,0.06); wall(*s,EAVE,"trim",EAVE-0.28,0.14)  # boxed eave band
    # intersecting gables: west ridge-v, east ridge-u (valley overlap)
    gable_v(U0,-0.8,V0,V1,EAVE,TOP)
    gable_u(-0.8,U1,V0,V1,EAVE,8.9)
    # corner boards front
    for u in (U0+0.12,U1-0.12): win(U0,V0,U1,V0,u-U0,0.24,0.55,EAVE-0.3,mat="trim",trim=False,mullions=0)
    # front SE: bay window west (hipped, paired front + single sides)
    C(-5.5,-8.4); box(-6.6,-4.4,-8.9,-8.0,0.45,3.35,"wall"); hip(-6.75,-4.25,-9.05,-7.95,3.35,4.05,0.55)
    win(-6.6,-8.9,-4.4,-8.9,0.65,0.85,1.05,3.05,mullions=0); win(-6.6,-8.9,-4.4,-8.9,1.55,0.85,1.05,3.05,mullions=0)
    win(-6.6,-8.0,-6.6,-8.9,0.45,0.62,1.05,3.05,mullions=0); win(-4.4,-8.9,-4.4,-8.0,0.45,0.62,1.05,3.05,mullions=0)
    # entry west bay off-centre east + bracketed gabled hood
    C(-1.7,-2.1); door(U0,V0,U1,V0,-2.2-U0,w=1.05,h0=0.45,h1=2.95,transom=True)
    gable_v(-3.05,-1.35,-8.95,-7.95,3.45,4.15,over=0.12)
    for u in (-2.85,-1.55): box(u-0.07,u+0.07,-8.75,-8.05,2.95,3.45,"trim")
    box(-2.95,-1.45,-9.15,-8.0,0.0,0.45,"trim")  # stoop
    # upper front gable windows (2) + ground window east of entry under porch handled below
    for u in (-5.7,-3.1): win(U0,V0,U1,V0,u-U0,0.95,4.15,5.95,mullions=0)
    # diamond stained-glass west of front dormer (on front wall, 2nd story)
    a,bb = seg(U0,V0,U1,V0)
    B.poly(a,bb,(-0.35-U0)/(U1-U0),0.62,[(0,5.15),(0.5,5.62),(0,6.09),(-0.5,5.62)],"accent",0.09)
    dormer_front(1.55)
    # porch in ell, east bay: shed roof, posts, entry + window
    rq("roof",(-0.65,-9.05,3.18),(3.96,-9.05,3.18),(3.96,-7.95,3.72),(-0.65,-7.95,3.72))
    box(-0.65,3.96,-9.05,-8.0,0.0,0.42,"trim")
    for u in (-0.45,1.55,3.75):
        p=T(u,-8.9); B.column(p[0],p[1],0.42,3.18,r=0.09)
    door(U0,V0,U1,V0,0.55-U0,w=1.0,h0=0.42,h1=2.9,transom=True)
    win(U0,V0,U1,V0,2.65-U0,0.95,1.15,3.0,mullions=0)
    # SW side: centred chimney, ground windows, dormers above
    C(-1.7,-2.1); box(-7.92,-7.4,-2.52,-1.68,0,8.95,"roof"); box(-8.0,-7.32,-2.6,-1.6,8.72,8.95,"trim")
    for v in (-5.3,1.1):
        win(U0,V0,U0,V1,v-V0,0.95,1.15,3.05,mullions=0); dormer_sw(v)
    win(U0,V0,U0,V1,-2.1-V0,0.8,4.3,5.9,mullions=0)  # upper beside chimney axis (inferred stair light)
    # NE gable-end: 2 windows both stories (exposed v-8..1.17)
    for v in (-6.0,-2.4):
        win(U1,V0,U1,V1,v-V0,0.95,1.15,3.05,mullions=0); win(U1,V0,U1,V1,v-V0,0.95,4.15,5.95,mullions=0)
    # rear NW gable-end west: centred chimney + windows either side both stories
    box(-3.82,-2.98,3.78,4.28,0,8.95,"roof"); box(-3.9,-2.9,3.72,4.36,8.72,8.95,"trim")
    for u in (-5.9,-0.9):
        win(U1,V1,U0,V1,U1-u,0.95,1.15,3.05,mullions=0); win(U1,V1,U0,V1,U1-u,0.95,4.15,5.95,mullions=0)
    win(U1,V1,U0,V1,U1-2.2,0.9,4.15,5.95,mullions=0)  # rear east-wing upper (inferred)
    # ---- narrow hipped kitchen extension (rear ell) ----
    C(2.3,6.5)
    for s in [(0.7,3.81,3.93,3.81),(3.93,3.81,3.93,9.18),(3.93,9.18,0.7,9.18),(0.7,9.18,0.7,3.81)]:
        wall(*s,2.9)
    hip(0.55,4.08,3.66,9.33,2.9,3.75,0.85)
    win(3.93,9.18,0.7,9.18,1.6,0.95,1.1,2.55,mullions=0)      # rear centred window
    win(0.7,9.18,0.7,3.81,2.7,0.9,1.1,2.55,mullions=0)       # SW side
    # ---- non-contributing garage at north corner (footprint-merged, flagged) ----
    C(6.0,5.2)
    for s in [(3.93,1.25,8.09,1.25),(8.09,1.25,8.09,9.18),(8.09,9.18,3.93,9.18),(3.93,9.18,3.93,1.25)]:
        wall(*s,3.3)
    gable_v(3.93,8.09,1.25,9.18,3.3,5.05,over=0.4)  # shallow front gable, wide eaves
    rq("roof",(4.05,0.72,2.92),(7.97,0.72,2.92),(7.97,1.3,3.18),(4.05,1.3,3.18))  # pent roof
    for u in (5.05,6.95):  # paired side-hinged doors
        box(u-0.86,u+0.86,0.98,1.24,0.08,2.75,"trim"); box(u-0.06,u+0.06,0.94,1.0,0.08,2.75,"accent")
    win(3.93,1.25,8.09,1.25,6.0-3.93,0.8,3.55,4.35,mullions=0)  # gable window
    for v in (4.2,7.2): win(8.09,1.25,8.09,9.18,v-1.25,0.9,1.2,2.6,mullions=0)
    win(8.09,9.18,3.93,9.18,2.1,0.9,1.2,2.6,mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF,"Hogeland, Abraham and Mary Walton, House",GERS,B,
      [0.88,0.84,0.74,1],[0.42,0.40,0.38,1],[0.20,0.26,0.30,1],EAVE,TOP,
      "Manual bespoke TEXT-ONLY (Photos PDF not digitized). Intersecting gables, gable-front west + side-gable east, ell porch, hipped bay, diamond window, SW+rear chimneys, dormers, narrow hipped kitchen, non-contributing garage (footprint-merged, flagged). Eave 6.3/ridge 9.1 from 2 stories+10ft ceilings; Overture ML 3.98 rejected. Colour inferred. No generator, no photo textures.",
      texture="clapboard")
