#!/usr/bin/env python3
"""MANUAL bespoke: Lewistown Carnegie Library (80002411), 1905-06.
Read S7 + Photos pp.1,3,5,7,9 (front elevation drawing), captions 2,4,6,8,10.
Evidence: rough-face random-ashlar local sandstone, square 1.5 stories over
basement, hip roof (Cortright metal shingles orig.), galvanized wreath/
medallion frieze below eaves, two chimneys, pedimented projecting entrance
bay: paired sandstone columns on piers, oak double door, semicircular
transom, stone arch, 'CARNEGIE LIBRARY 1905' frieze, concrete steps,
quoins, tall windows (front 2+2, NE side 3 narrow, SW side 5 above annex),
basement windows. 1959-60 Busch Memorial brick annex: low flat-roof wing
along SW side, pierced-block NW end wall, canopy entry, wide windows.
Footprint: Overture/OSM w828013499 L-polygon; in building frame (43deg)
main 24.9x27.6m + SW annex wing 5.3x19.8m. Provisional/low-confidence join:
size is large but matches photo door/window proportions; porch projection
exceeds straight OSM front edge (simplified polygon). Flagged in REVIEW.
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
 {'gersId':'7ea82ebb-dd74-425b-b110-0d0f77b98960','version':1,
  'outline':[[-109.430481,47.06222],[-109.4303,47.06209],[-109.430011,47.062278],[-109.430262,47.062457],[-109.430499,47.062302],[-109.43043,47.062253],[-109.430481,47.06222]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002411", "7ea82ebb-dd74-425b-b110-0d0f77b98960"
ANG = math.radians(43)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0,U1,V0,V1 = -10.55,14.4,-13.2,14.25; EAVE, BASE = 6.9, 1.35; C=(U0+U1)/2
    # main walls: rusticated basement + sandstone above
    for a,bb in [S(U0,V1,U1,V1),S(U1,V1,U1,V0),S(U1,V0,U0,V0),S(U0,V0,U0,V1)]:
        B.wall(a,bb,BASE,"wall",0,0.04); B.strip(a,bb,BASE-0.1,BASE+0.12,"trim",0.12)
        B.wall(a,bb,EAVE,"wall",BASE,0)
        B.strip(a,bb,5.92,6.52,"trim",0.10)          # galvanized swag frieze band
        B.strip(a,bb,6.52,EAVE,"trim",0.30)          # cornice
        n=int(math.hypot(bb[0]-a[0],bb[1]-a[1])/1.5)
        for i in range(n): B.disc(a,bb,(i+.5)/n,0.42,6.22,"wall",0.13,seg=8)  # wreath/medallion
    # quoins at main corners (front + NE visible; all four for completeness)
    for (u,v,du,dv) in [(U0,V1,1,0),(U1,V1,-1,0),(U1,V1,0,-1),(U0,V1,0,-1),(U1,V0,-1,0),(U0,V0,1,0)]:
        a,bb=S(u,v,u+du*0.9,v+dv*0.9); B.poly(a,bb,0.5,0.62,[(-.5,BASE),(.5,BASE),(.5,5.92),(-.5,5.92)],"trim",0.07)
    # hip roof, ridge along u
    e=0.45; ry=(V0+V1)/2; RIDGE=10.15
    B.roof_quad("roof",(T(U0-e,V1+e),EAVE),(T(U1+e,V1+e),EAVE),(T(U1-6.5,ry),RIDGE),(T(U0+6.5,ry),RIDGE))
    B.roof_quad("roof",(T(U1+e,V0-e),EAVE),(T(U0-e,V0-e),EAVE),(T(U0+6.5,ry),RIDGE),(T(U1-6.5,ry),RIDGE))
    g.triangle("roof",P(T(U1+e,V1+e),EAVE),P(T(U1+e,V0-e),EAVE),P(T(U1-6.5,ry),RIDGE))
    g.triangle("roof",P(T(U0-e,V0-e),EAVE),P(T(U0-e,V1+e),EAVE),P(T(U0+6.5,ry),RIDGE))
    for u in (U0+4.2,U1-3.8):  # two chimneys near ridge ends (elevation drawing)
        p=T(u,ry); g.box("wall",[p[0],9.55,-p[1]],[1.0,2.1,1.0],yaw=-ANG)
        g.box("trim",[p[0],10.62,-p[1]],[1.2,0.18,1.2],yaw=-ANG)
    # windows helper on a uv segment at given u/v positions
    def wins(seg, ts, w=1.15, h0=2.25, h1=5.3):
        a,bb=seg
        for t in ts:
            B.rect(a,bb,t,w,h0,h1,mullions=1)
            B.poly(a,bb,t,w+0.35,[(-.5,h1+0.08),(.5,h1+0.08),(.5,h1+0.34),(-.5,h1+0.34)],"trim",0.09)  # lintel
            B.rect(a,bb,t,1.05,0.35,1.08,mullions=1)  # basement window below
    front=S(U0,V1,U1,V1)
    wins(front,[(C+d-U0)/(U1-U0) for d in (-9.4,-6.5,6.5,9.4)])
    wins(S(U1,V1,U1,V0),[0.16,0.30,0.44],w=0.85)                 # NE side 3 narrow (p.3)
    wins(S(U1,V1,U1,V0),[0.66,0.86])                             # NE rear tall (inferred)
    wins(S(U0,V0,U0,V1),[0.14,0.32,0.50,0.68,0.86])              # SW side 5 above annex (p.1)
    wins(S(U1,V0,U0,V0),[0.18,0.38,0.62,0.82])                   # rear (inferred)
    # pedimented entrance porch, projecting NW of front face
    PW=4.7; PV=V1+1.55
    a,bb=S(C-PW,PV,C+PW,PV)
    B.strip(a,bb,5.95,6.85,"trim",0.12)                          # inscription frieze
    B.poly(a,bb,0.5,4.6,[(-.5,6.18),(.5,6.18),(.5,6.62),(-.5,6.62)],"accent",0.16)
    g.triangle("trim",P(T(C-PW-0.3,PV),6.85),P(T(C+PW+0.3,PV),6.85),P(T(C,PV),9.35))  # pediment
    B.disc(a,bb,0.5,0.8,7.55,"accent",0.10,seg=12)
    B.roof_quad("roof",(T(C-PW-0.3,PV),6.9),(T(C,PV),9.38),(T(C,V1-2.2),8.6),(T(C-PW-0.3,V1-2.2),6.75))
    B.roof_quad("roof",(T(C,PV),9.38),(T(C+PW+0.3,PV),6.9),(T(C+PW+0.3,V1-2.2),6.75),(T(C,V1-2.2),8.35))
    for du in (-PW+0.55,-PW+1.25,PW-1.25,PW-0.55):              # paired columns each side
        p=T(C+du,PV-0.35); B.column(p[0],p[1],BASE+0.75,5.95,r=0.17)
        q=T(C+du,PV-0.35); g.box("trim",[q[0],(BASE+0.75)/2,-q[1]],[0.55,BASE+0.75,0.55],yaw=-ANG)  # pier
    B.arch(front[0],front[1],0.5,2.15,BASE,4.85,keystone=True)   # arched transom + stone arch
    B.rect(front[0],front[1],0.5,1.85,BASE,3.65,mullions=1)      # oak double door
    B.steps(front[0],front[1],0.5,w=3.4,top=BASE,n=5)
    # Busch Memorial annex wing SW: low flat roof, pierced NW end, canopy
    AU0,AV1=-15.75,6.55; AH=3.25
    for a,bb in [S(AU0,AV1,U0,AV1),S(AU0,V0,AU0,AV1),S(AU0,V0,U0,V0)]:
        B.wall(a,bb,AH,"wall",0,0); B.strip(a,bb,AH-0.28,AH,"trim",0.14)
    B.roof_quad("roof",(T(AU0-0.2,V0),AH),(T(U0,V0),AH),(T(U0,AV1+0.2),AH),(T(AU0-0.2,AV1+0.2),AH))
    a,bb=S(AU0,AV1,U0,AV1)                                       # pierced-block end wall
    for i in range(4):
        for j in range(5):
            B.poly(a,bb,0.48+i*0.15,0.34,[(-.5,0.55+j*0.5),(.5,0.55+j*0.5),(.5,0.88+j*0.5),(-.5,0.88+j*0.5)],"accent",0.08)
    B.roof_quad("trim",(T(AU0-0.5,AV1+1.5),3.05),(T(U0+0.2,AV1+1.5),3.05),(T(U0+0.2,AV1),3.2),(T(AU0-0.5,AV1),3.2))  # canopy
    B.rect(a,bb,0.18,1.4,0.1,2.5,mullions=1)
    a,bb=S(AU0,V0,AU0,AV1)
    for t in (0.30,0.52): B.rect(a,bb,t,1.7,1.35,2.35,mullions=1)  # wide annex windows (p.1)
    B.poly(a,bb,0.82,4.2,[(-.5,2.55),(.5,2.55),(.5,3.0),(-.5,3.0)],"trim",0.08)  # sign band
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Lewistown Carnegie Library",GERS,B,
      [0.72,0.62,0.50,1],[0.34,0.30,0.27,1],[0.20,0.22,0.24,1],6.9,10.7,
      "Manual bespoke from S7+Photos pp.1,3,9 viewed. Sandstone main eave 6.9m hip ridge 10.15m chimneys 10.7m (photo/elevation proportion; Overture height absent, area-default 11.3m overridden); Busch annex 3.25m. Provisional footprint join flagged in REVIEW. No generator, no photo textures.",
      texture="ashlar")
