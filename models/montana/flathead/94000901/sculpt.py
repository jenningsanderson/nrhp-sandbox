#!/usr/bin/env python3
"""MANUAL bespoke: Long House (94000901), ca.1911 Craftsman, Kalispell.
Read S7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10).
Evidence: wide bracket-supported eaves, exposed rafter tails, bay window
on south, recessed full-width front porch, battered porch supports, front
gabled dormer/gable, returned eaves, aluminum siding (orig. narrow
clapboard) with wood shingles above first floor, metal roof, full concrete
basement. Photos: p.3 looking W = east principal facade, shingled front
gable w/ 3 upper windows over recessed porch w/ battered piers, metal porch
roof; p.5 looking NW = long south elevation, bay window, small south dormer,
wide eaves; p.1 looking SW = north/east oblique. Garage (p.7) separate
outbuilding, NOT modeled. Footprint 17.7x10.5m rotated ~10deg fits house;
front = east short face (photo/street), ridge E-W. Heights Overture-rooted:
eave 5.4, ridge 8.12 (manifest total). Local u=E along long axis, v=N."""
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
 {'gersId':'59d6139f-91d2-45df-a1af-95cc2456fedc','version':2,
  'outline':[[-114.303762,48.205835],[-114.303527,48.205862],[-114.303551,48.205956],[-114.303785,48.205929],[-114.303762,48.205835]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000901", "59d6139f-91d2-45df-a1af-95cc2456fedc"
EU=(0.985,0.174); EV=(-0.174,0.985)
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
EAVE, RIDGE = 5.4, 8.12
def build():
    pts,b = footprint(GERS); B = Builder(pts); g = B.g
    U0,U1,V0,V1 = -8.8,8.8,-5.25,5.25
    # main walls: north, south, west gable end; east ground recessed for porch
    for seg in [S(U1,V1,U0,V1), S(U0,V0,U1,V0), S(U0,V1,U0,V0)]:
        B.wall(seg[0],seg[1],EAVE,"wall"); B.strip(seg[0],seg[1],0,0.55,"trim",0.05)
        B.strip(seg[0],seg[1],2.95,3.15,"trim",0.06)  # shingle/clapboard break
    # east upper wall (shingled gable storey) + recessed ground wall
    e=S(U1,V0,U1,V1); B.wall(e[0],e[1],EAVE,"wall",3.15,0)
    rec=S(U1-2.0,V0+0.3,U1-2.0,V1-0.3); B.wall(rec[0],rec[1],3.15,"wall")
    for seg in [S(U1,V0,U1-2.0,V0+0.3), S(U1-2.0,V1-0.3,U1,V1)]:
        B.wall(seg[0],seg[1],3.15,"wall")
    # porch floor, battered piers (tapered stacks), porch metal roof
    g.quad("trim",P(T(U1-2.0,V0),0.35),P(T(U1+0.2,V0),0.35),P(T(U1+0.2,V1),0.35),P(T(U1-2.0,V1),0.35),u=3,v=3,normal=[0,1,0])
    for v in (-4.7,-1.6,1.6,4.7):
        for i,(w,h0,h1) in enumerate([(0.62,0.35,1.2),(0.5,1.2,2.2),(0.38,2.2,3.05)]):
            c=T(U1-0.15,v); yaw=math.atan2(-EU[1],EU[0])
            g.box("wall",[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,w],yaw=yaw)
    B.roof_quad("roof",(T(U1+0.55,V0-0.3),3.05),(T(U1+0.55,V1+0.3),3.05),(T(U1-2.0,V1-0.3),3.75),(T(U1-2.0,V0+0.3),3.75))
    # main gable roof, wide eaves, ridge E-W; gable triangles E/W shingled
    B.roof_quad("roof",(T(U0-0.5,V0-0.75),EAVE),(T(U1+0.55,V0-0.75),EAVE),(T(U1+0.55,0),RIDGE),(T(U0-0.5,0),RIDGE))
    B.roof_quad("roof",(T(U1+0.55,V1+0.75),EAVE),(T(U0-0.5,V1+0.75),EAVE),(T(U0-0.5,0),RIDGE),(T(U1+0.55,0),RIDGE))
    for u in (U1,U0):
        g.triangle("wall",P(T(u,V0),EAVE),P(T(u,V1),EAVE),P(T(u,0),RIDGE))
    # returned eaves: short horizontal returns at east gable corners
    for v in (V0-0.4,V1+0.4):
        B.roof_quad("roof",(T(U1+0.35,v),EAVE+0.4),(T(U1-0.9,v),EAVE+0.4),(T(U1-1.1,v*0.82),EAVE+0.95),(T(U1+0.55,v*0.82),EAVE+0.95))
    # exposed rafter tails + eave brackets along south/north
    for v,sgn in [(V0,-1),(V1,1)]:
        seg=S(U0,v,U1,v)
        for i in range(15):
            B.rect(seg[0],seg[1],(i+0.5)/15,0.14,EAVE-0.42,EAVE-0.05,mat="trim",trim=False,mullions=0)
    # front gable windows (3, photo p.3) + porch door/windows on recessed wall
    for t in (0.34,0.5,0.66): B.rect(e[0],e[1],t,0.68,4.3,5.85,mullions=0)
    B.strip(e[0],e[1],2.9,3.18,'trim',0.55)  # porch roof fascia
    B.door(rec[0],rec[1],0.62,w=1.05,h0=0.35,h1=2.55,transom=False)
    B.rect(rec[0],rec[1],0.28,1.7,1.15,2.6,mullions=1)
    B.rect(rec[0],rec[1],0.86,1.0,1.15,2.6,mullions=0)
    # south bay window (text) projecting, with hip cap
    bay_c=2.2
    for seg in [S(bay_c-1.5,V0-1.1,bay_c+1.5,V0-1.1),S(bay_c+1.5,V0-1.1,bay_c+1.9,V0),S(bay_c-1.9,V0,bay_c-1.5,V0-1.1)]:
        B.wall(seg[0],seg[1],2.95,"wall",0.35,0)
    bf=S(bay_c-1.5,V0-1.1,bay_c+1.5,V0-1.1)
    for t in (0.22,0.5,0.78): B.rect(bf[0],bf[1],t,0.75,1.1,2.65,mullions=0)
    B.roof_quad("roof",(T(bay_c-1.9,V0-1.3),3.0),(T(bay_c+1.9,V0-1.3),3.0),(T(bay_c+1.5,V0+0.2),3.55),(T(bay_c-1.5,V0+0.2),3.55))
    # south + north windows, two floors
    south=S(U0,V0,U1,V0); north=S(U1,V1,U0,V1)
    for u in (-6.5,-3.2,5.8):
        B.rect(south[0],south[1],(u-U0)/(U1-U0),1.0,1.15,2.65,mullions=0)
    for u in (-6.5,-2.5,1.5,5.8):
        B.rect(south[0],south[1],(u-U0)/(U1-U0),0.95,3.7,5.0,mullions=0)
        B.rect(north[0],north[1],(U1-u)/(U1-U0),0.95,3.7,5.0,mullions=0)
    for u in (-6.0,-1.0,4.0):
        B.rect(north[0],north[1],(U1-u)/(U1-U0),1.0,1.15,2.65,mullions=0)
    # small south dormer (photo p.5)
    du=5.6
    dface=S(du-0.75,V0+0.55,du+0.75,V0+0.55); B.wall(dface[0],dface[1],6.55,"wall",5.0,0)
    B.rect(dface[0],dface[1],0.5,0.8,5.45,6.35,mullions=0)
    B.roof_quad("roof",(T(du-0.95,V0+0.35),6.55),(T(du,V0+0.35),7.15),(T(du,V0+2.6),7.55),(T(du-0.95,V0+2.6),6.95))
    B.roof_quad("roof",(T(du,V0+0.35),7.15),(T(du+0.95,V0+0.35),6.55),(T(du+0.95,V0+2.6),6.95),(T(du,V0+2.6),7.55))
    g.triangle("wall",P(T(du-0.75,V0+0.55),6.55),P(T(du+0.75,V0+0.55),6.55),P(T(du,V0+0.55),7.15))
    # west rear windows + brick chimney near ridge west
    west=S(U0,V1,U0,V0)
    B.rect(west[0],west[1],0.5,0.9,4.2,5.6,mullions=0)
    B.rect(west[0],west[1],0.35,1.0,1.15,2.65,mullions=0)
    B.door(west[0],west[1],0.68,w=0.95,h0=0.35,h1=2.5,transom=False)
    c=T(-5.5,0); g.box("wall",[c[0],8.15,-c[1]],[0.75,1.9,0.75],yaw=math.atan2(-EU[1],EU[0]))
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Long House",GERS,B,[0.78,0.76,0.68,1],[0.32,0.34,0.36,1],[0.16,0.20,0.24,1],EAVE,RIDGE,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Craftsman: east shingled front gable, recessed full-width porch w/ battered piers, wide bracket eaves/rafter tails, returned eaves, south bay, south dormer, metal roof, clapboard/shingle break. Footprint 17.7x10.5m fits; garage separate not modeled. No generator, no photo textures.",texture="clapboard")
