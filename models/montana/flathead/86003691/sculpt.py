#!/usr/bin/env python3
"""MANUAL bespoke: McCarthy Homestead Cabin (86003691), 1908, Glacier NP.
Read architectural description + Photos: p.1 is the WATER TOWER (not the
cabin -- photo-synthesis 'tower mismatch' resolved), pp.9/11/13 are the
'Summer House' = main cabin + 1953 addition. Other homestead buildings
(guest cottage, sleeping cabins, tack shed) are noncontributing, excluded.
Evidence: one-room hand-hewn square-notched log cabin 16x20ft, fireplace
centered on back wall, shake roof orig. covered rolled asphalt 1951;
1953 bedroom/bath/screened-porch addition, overall 35x27ft, vertical
pine siding, rolled composition roof, covered front porch wraps addition;
concrete deck. Photos: low gable ridge along long axis, screened porch
one end of front, addition windows+door center front, covered porch with
posts+deck in front of log portion, log gable end with window+door (p.13),
rear log wall one wide window (p.11), stone chimney + metal flue.
Footprint Overture/OSM w83326011 rectangle 8.5x12.6m vs text 35x27ft
(10.7x8.2m): long axis 18% over, likely includes porch deck; model keeps
footprint plan, porch strip inside it. Flagged in REVIEW. Front=east
assigned (orientation not stated in text; labeled inference).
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
 {'gersId':'8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663','version':1,
  'outline':[[-114.3235453,48.8074868],[-114.323538,48.8073763],[-114.3234287,48.8073794],[-114.323436,48.80749],[-114.3235453,48.8074868]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86003691", "8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663"
ANG=math.radians(-3)
def T(u,v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # main volume u[-4.0,2.7], porch strip u[2.7,4.25]; log cabin N v[1.2,6.2],
    # 1953 addition S v[-6.2,1.2]; eave 2.65 ridge 4.05
    U0,U1,V0,V1=-4.0,2.7,-6.2,6.2; EAVE,RIDGE=2.65,4.05; UM=(U0+U1)/2
    for a,bb in [S(U0,V1,U1,V1),S(U1,V1,U1,V0),S(U1,V0,U0,V0),S(U0,V0,U0,V1)]:
        B.wall(a,bb,EAVE,"wall",0,0)
    # vertical battens on addition (S end + W rear south part) over log texture
    for i in range(9):
        u=U0+0.4+i*0.75; B.poly(*S(U1,V0,U0,V0),(u-U0)/(U1-U0),0.09,[(-.5,0),(.5,0),(.5,EAVE),(-.5,EAVE)],"trim",0.06)
    for i in range(10):
        v=V0+0.4+i*0.75; B.poly(*S(U0,V0,U0,V1),(v-V0)/(V1-V0),0.09,[(-.5,0),(.5,0),(.5,EAVE),(-.5,EAVE)],"trim",0.06)
    # gable roof ridge along v, overhangs; gable triangles log N / addition S
    e=0.45
    B.roof_quad("roof",(T(U1+e,V0-e),EAVE),(T(U1+e,V1+e),EAVE),(T(UM,V1+e),RIDGE),(T(UM,V0-e),RIDGE))
    B.roof_quad("roof",(T(U0-e,V1+e),EAVE),(T(U0-e,V0-e),EAVE),(T(UM,V0-e),RIDGE),(T(UM,V1+e),RIDGE))
    for v in (V0,V1): g.triangle("wall",P(T(U0,v),EAVE),P(T(U1,v),EAVE),P(T(UM,v),RIDGE))
    # east porch: deck, posts, shed roof extension, screened S / open N
    B.roof_quad("roof",(T(U1,V0),0.22),(T(4.35,V0),0.22),(T(4.35,V1),0.22),(T(U1,V1),0.22))
    B.roof_quad("roof",(T(U1-0.2,V0-e),EAVE+0.12),(T(4.55,V0-e),2.32),(T(4.55,V1+e),2.32),(T(U1-0.2,V1+e),EAVE+0.12))
    for v in (-6.0,-3.6,-1.2,1.2,3.7,6.0):
        p=T(4.15,v); B.column(p[0],p[1],0.22,2.36,r=0.07,mat="wall",square=True)
    a,bb=S(4.15,-6.2,4.15,-2.4)   # screened porch panels (p.9 left)
    B.wall(a,bb,2.3,"accent",0.25,0)
    for t in (0.2,0.42,0.64,0.86): B.poly(a,bb,t,0.1,[(-.5,0.25),(.5,0.25),(.5,2.3),(-.5,2.3)],"trim",0.06)
    B.poly(a,bb,0.5,3.6,[(-.5,1.25),(.5,1.25),(.5,1.36),(-.5,1.36)],"trim",0.06)
    B.door(a,bb,0.55,w=0.9,h0=0.25,h1=2.15,transom=False)
    a,bb=S(2.7,-6.2,4.15,-6.2); B.wall(a,bb,2.3,"accent",0.25,0)  # screen return S
    # front (east wall of main): addition 3 windows + door center, log window N
    a,bb=S(U1,V0,U1,V1)
    for v in (-1.7,-0.55,0.6): B.rect(a,bb,(v-V0)/(V1-V0),1.05,0.85,2.2,mullions=1)
    B.door(a,bb,(1.55-V0)/(V1-V0),w=0.92,h0=0.22,h1=2.2,transom=False)
    B.rect(a,bb,(4.4-V0)/(V1-V0),1.25,0.9,2.15,mullions=1)
    # log gable end N: window + door (p.13); S end addition window
    a,bb=S(U0,V1,U1,V1)
    B.rect(a,bb,0.38,1.25,0.95,2.1,mullions=1); B.door(a,bb,0.74,w=0.92,h0=0.15,h1=2.2,transom=False)
    a,bb=S(U1,V0,U0,V0); B.rect(a,bb,0.5,1.1,1.0,2.1,mullions=1)
    # rear W: wide log window (p.11) + addition windows
    a,bb=S(U0,V0,U0,V1)
    B.rect(a,bb,(3.9-V0)/(V1-V0),1.5,1.05,2.0,mullions=2)
    for v in (-4.2,-1.6): B.rect(a,bb,(v-V0)/(V1-V0),0.95,1.05,2.05,mullions=1)
    # fireplace chimney (back wall, log portion) + addition flue
    p=T(-2.9,3.6); g.box("roof",[p[0],3.75,-p[1]],[0.72,1.9,0.72],yaw=-ANG)
    g.box("accent",[p[0],4.74,-p[1]],[0.88,0.14,0.88],yaw=-ANG)
    p=T(-0.4,-1.2); g.cylinder("accent",[p[0],3.7,-p[1]],0.1,1.15,segments=8)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"McCarthy Homestead Cabin",GERS,B,
      [0.42,0.32,0.23,1],[0.30,0.28,0.26,1],[0.16,0.18,0.19,1],2.65,4.81,
      "Manual bespoke from description+Photos pp.9,11,13 (Summer House; p.1 water tower excluded). Log cabin + 1953 vertical-siding addition, screened/covered east porch, eave 2.65m ridge 4.05m chimney 4.81m by photo; footprint 12.6m long vs text 35ft flagged. No generator, no photo textures.",
      texture="clapboard")
