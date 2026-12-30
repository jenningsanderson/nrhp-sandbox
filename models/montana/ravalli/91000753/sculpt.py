#!/usr/bin/env python3
"""MANUAL bespoke: May, Charles, House (91000753), 1909 gabled-ell, Stevensville.
Read S7 + Photos p.1 (caption p.2, east elevation).
Evidence: 1.5-story wood-frame, L-shaped plan, main gabled upright + side
wing projecting south, clapboard, simple cornerboards, boxed cornice,
double-hung 1/1, rubble stone foundation, facade faces east to Church St,
main entrance offset to south end of side wing, open hipped-roof porch spans
wing, two turned columns, stick balustrade + decorative stick frieze, front
(east) gable two centered windows stacked (upper double-hung, lower cottage
window single sheet), wing double-hung, south gable same stacked arrangement,
south porch partially enclosed w/ door+windows, 1927 west rear rectangular
addition w/ screened porch + hip roof, west gable asymmetric windows, north
two symmetric + one addition window. Photo p.1 confirms: upright right
(north), wing+porch left (south), steep roofs.
Footprint polygon 16.8x13.9m rotated ~10deg, east edge 10.7m = facade;
upright/wing/addition split inside polygon is interpretation (flagged).
Heights Overture-rooted eave 5.21 total 7.59. Local a=north along facade,
b=west (depth)."""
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
 {'gersId':'292b763e-3326-46ca-9afa-8bf7d899aed8','version':2,
  'outline':[[-114.0918329,46.511963],[-114.0920227,46.5119861],[-114.0920517,46.511873],[-114.0919458,46.5118601],[-114.0919413,46.5118777],[-114.0918574,46.5118675],[-114.0918329,46.511963]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000753", "292b763e-3326-46ca-9afa-8bf7d899aed8"
# origin SE corner approx (6.7,-6.0); EA north along east edge, EB west
EA=(0.174,0.985); EB=(-0.985,0.174); ORG=(6.7,-6.0)
def T(a,b): return [ORG[0]+a*EA[0]+b*EB[0], ORG[1]+a*EA[1]+b*EB[1]]
def S(a0,b0,a1,b1): return T(a0,b0),T(a1,b1)
EAVE, RIDGE = 5.21, 7.59
def build():
    pts,b = footprint(GERS); B = Builder(pts); g = B.g
    # upright: a 5.0..10.7, b 0..7.2, gable ridge along b (E-W), east gable
    # wing: a 0..5.4, b 1.9..8.6 (porch b 0..1.9), ridge along b, south gable? wing roof slopes N/S
    # rear addition: a 2.2..8.8, b 8.6..13.6 hip roof lower
    def walls(a0,a1,b0,b1,h,mat="wall"):
        for seg in [S(a0,b0,a1,b0),S(a1,b0,a1,b1),S(a1,b1,a0,b1),S(a0,b1,a0,b0)]:
            B.wall(seg[0],seg[1],h,mat); B.strip(seg[0],seg[1],0,0.5,"trim",0.05)
            B.strip(seg[0],seg[1],h-0.28,h-0.05,"trim",0.07)  # boxed cornice
    walls(5.0,10.7,0,7.2,EAVE)
    walls(0,5.4,1.9,8.6,4.55)
    walls(2.2,8.8,8.6,13.4,3.9)
    # upright gable roof ridge b, slopes a; east/west gable triangles
    am=7.85
    B.roof_quad("roof",(T(4.65,-0.45),EAVE),(T(am,-0.45),RIDGE),(T(am,7.65),RIDGE),(T(4.65,7.65),EAVE))
    B.roof_quad("roof",(T(11.05,-0.45),EAVE),(T(11.05,7.65),EAVE),(T(am,7.65),RIDGE),(T(am,-0.45),RIDGE))
    for bb in (0,7.2):
        g.triangle("wall",P(T(5.0,bb),EAVE),P(T(10.7,bb),EAVE),P(T(am,bb),RIDGE))
    # wing gable roof ridge along a (N-S), east slope to street, south gable
    B.roof_quad("roof",(T(-0.35,1.55),4.55),(T(5.75,1.55),4.55),(T(5.75,5.25),6.55),(T(-0.35,5.25),6.55))
    B.roof_quad("roof",(T(5.75,8.95),4.55),(T(-0.35,8.95),4.55),(T(-0.35,5.25),6.55),(T(5.75,5.25),6.55))
    for aa in (0,5.4):
        g.triangle("wall",P(T(aa,1.9),4.55),P(T(aa,8.6),4.55),P(T(aa,5.25),6.55))
    # addition hip roof
    B.roof_quad("roof",(T(1.9,8.3),3.9),(T(9.1,8.3),3.9),(T(7.6,11.0),5.3),(T(3.7,11.0),5.3))
    B.roof_quad("roof",(T(9.1,13.7),3.9),(T(1.9,13.7),3.9),(T(3.7,11.0),5.3),(T(7.6,11.0),5.3))
    g.triangle("roof",P(T(1.9,8.3),3.9),P(T(1.9,13.7),3.9),P(T(3.7,11.0),5.3))
    g.triangle("roof",P(T(9.1,13.7),3.9),P(T(9.1,8.3),3.9),P(T(7.6,11.0),5.3))
    g.quad("roof",P(T(3.7,11.0),5.3),P(T(7.6,11.0),5.3),P(T(7.6,11.0),5.3),P(T(3.7,11.0),5.3),u=1,v=1,normal=[0,1,0])
    # east facade: upright stacked windows centered a=7.85 on b=0 face
    east_up=S(5.0,0,10.7,0)
    B.rect(east_up[0],east_up[1],0.5,1.05,1.05,2.75,mullions=0)   # cottage window
    B.rect(east_up[0],east_up[1],0.5,0.9,4.35,6.05,mullions=0)    # gable window
    # wing east wall behind porch: door at south end (a small), window
    wing_e=S(0,1.9,5.4,1.9)
    B.door(wing_e[0],wing_e[1],0.16,w=1.0,h0=0.35,h1=2.5,transom=False)
    B.rect(wing_e[0],wing_e[1],0.58,1.0,1.0,2.45,mullions=0)
    B.rect(wing_e[0],wing_e[1],0.86,0.9,1.0,2.45,mullions=0)
    # open porch: hipped roof b -0.2..2.1, turned columns, stick balustrade/frieze
    B.roof_quad("roof",(T(-0.25,-0.25),3.15),(T(5.65,-0.25),3.15),(T(4.9,2.15),3.85),(T(0.5,2.15),3.85))
    g.triangle("roof",P(T(-0.25,-0.25),3.15),P(T(0.5,2.15),3.85),P(T(-0.25,2.15),3.15))
    g.triangle("roof",P(T(5.65,-0.25),3.15),P(T(5.65,2.15),3.15),P(T(4.9,2.15),3.85))
    g.quad("trim",P(T(0,0),0.32),P(T(5.4,0),0.32),P(T(5.4,1.9),0.32),P(T(0,1.9),0.32),u=3,v=1,normal=[0,1,0])
    for a in (0.35,2.7,5.05):
        c=T(a,0.18); B.column(c[0],c[1],0.32,3.12,r=0.09)
    # stick balustrade + frieze along porch front (a axis at b=0.18)
    front=S(0.35,0.18,5.05,0.18)
    B.strip(front[0],front[1],0.95,1.05,"trim",0.02)
    B.strip(front[0],front[1],2.72,2.88,"trim",0.02)
    for i in range(22):
        B.rect(front[0],front[1],(i+0.5)/22,0.05,0.4,0.95,mat="trim",trim=False,mullions=0)
        B.rect(front[0],front[1],(i+0.5)/22,0.05,2.88,3.12,mat="trim",trim=False,mullions=0)
    B.steps(S(0,0,5.4,0)[0],S(0,0,5.4,0)[1],0.16,w=1.6,top=0.32,n=2)
    # south gable (a=0 wing face): stacked windows; enclosed south porch westward
    south=S(0,8.6,0,1.9)
    B.rect(south[0],south[1],0.5,0.95,1.05,2.7,mullions=0)
    B.rect(south[0],south[1],0.5,0.85,3.9,5.35,mullions=0)
    # north elevation: two symmetric upright windows + addition window
    north=S(10.7,7.2,10.7,0)
    for t in (0.3,0.68): B.rect(north[0],north[1],t,0.95,1.1,2.7,mullions=0)
    B.rect(north[0],north[1],0.5,0.85,3.8,5.0,mullions=0)
    add_n=S(8.8,13.4,8.8,8.6); B.rect(add_n[0],add_n[1],0.5,0.95,1.1,2.6,mullions=0)
    # west rear: asymmetric single+paired + gable window, screened porch hint
    west=S(2.2,13.4,8.8,13.4)
    for t in (0.22,0.55,0.68): B.rect(west[0],west[1],t,0.9,1.05,2.6,mullions=0)
    B.door(west[0],west[1],0.86,w=0.95,h0=0.3,h1=2.4,transom=False)
    # chimney on upright ridge
    c=T(am,4.6); g.box("wall",[c[0],7.75,-c[1]],[0.65,1.7,0.65],yaw=math.atan2(-EB[1],EB[0]))
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"May, Charles, House",GERS,B,[0.82,0.80,0.72,1],[0.38,0.36,0.34,1],[0.16,0.20,0.24,1],EAVE,RIDGE,
      "Manual bespoke from S7+Photo p.1 east elevation viewed. Gabled-ell: north upright east gable stacked windows, south wing, open hipped porch w/ turned columns + stick balustrade/frieze, south stacked gable windows, 1927 west hip-roof addition, clapboard, stone foundation strip. Footprint split interpretation flagged. No generator, no photo textures.",texture="clapboard")
