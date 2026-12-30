#!/usr/bin/env python3
"""MANUAL bespoke: Yegen, Christian, House (79003779), Billings, c.1904 Queen Anne.
Read nomination S7 + Photos pp.1,13,15,17 (captions 2,14,16,18: original winter,
NE elevation, SE elevation, East elevation).
Evidence: 2.5-story soft red brick, ~35x50 ft (10.7x15.2m), sandstone foundation/
keystones/lintels/sills, wood-shingle roof 'variety of gables', porch roof on cast
stone pairs of Ionic columns later enclosed with fixed beveled glass, full basement,
1950s rear bedroom addition. Photos: raised stone basement, enclosed glass porch
across NE front with centre steps and porch-roof balcony rail, steep front gable
with shingled gable field + attic window, gabled dormer on side slope, SE side
bay window over stone basement, tall brick chimneys, lower rear addition.
FOOTPRINT: Overture rectangle 24.2x11.2m rotated; short NE edge (11.2m) is the
35-ft front (photo captions NE/East elevations), long axis is depth incl. porch
+ 1950s rear addition (original depth 15.2m) - fits as porch+main+addition.
Heights by photo proportion (raised basement + 2 floors + steep roof): eave 7.4m,
ridge 11.2m; Overture ML 5.59/8.56m rejected as too low, flagged.
Local: u along NE front SE->NW (0..11.2), v inward SW (porch 0..2.2, main
2.2..17.4, rear addition 17.4..24.2)."""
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
from manual_lib import Builder, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'6d95e207-707a-4b59-8b3d-2f874a02b0ed','version':2,
  'outline':[[-108.510932,45.7740267],[-108.5111907,45.7739048],[-108.5111086,45.7738201],[-108.51085,45.773942],[-108.510932,45.7740267]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79003779", "6d95e207-707a-4b59-8b3d-2f874a02b0ed"
ORIGIN=(13.2,2.1); EU=(-0.563,0.826); EV=(-0.826,-0.563)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
EAVE, RIDGE = 7.4, 11.2
def build():
    corners=[T(0,0),T(11.2,0),T(11.2,24.2),T(0,24.2)]
    B=Builder(corners); g=B.g
    def box_uv(u,v,w,d,h0,h1,mat="wall"):
        c=T(u,v); yaw=math.atan2(-EU[1],EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,d],yaw=yaw)
    # ---- main block walls v2.2..17.4, u0..11.2
    faces={"front":S(0,2.2,11.2,2.2),"nw":S(11.2,2.2,11.2,17.4),
           "rear":S(11.2,17.4,0,17.4),"se":S(0,17.4,0,2.2)}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],EAVE,"wall",0,0)
        B.strip(seg[0],seg[1],0,1.15,"trim",0.07)       # sandstone foundation
        B.strip(seg[0],seg[1],1.15,1.32,"trim",0.12)   # water table
        B.strip(seg[0],seg[1],EAVE-0.35,EAVE,"trim",0.14)  # eave cornice
    # ---- rear addition v17.4..24.2, lower
    af={"nw":S(11.2,17.4,11.2,24.2),"rear":S(11.2,24.2,0,24.2),"se":S(0,24.2,0,17.4)}
    for seg in af.values():
        B.wall(seg[0],seg[1],5.6,"wall",0,0)
        B.strip(seg[0],seg[1],0,1.0,"trim",0.06)
    # addition gable roof, ridge along v
    B.roof_quad("roof",(T(-0.25,17.2),5.6),(T(-0.25,24.45),5.6),(T(5.6,24.45),7.6),(T(5.6,17.2),7.6))
    B.roof_quad("roof",(T(11.45,24.45),5.6),(T(11.45,17.2),5.6),(T(5.6,17.2),7.6),(T(5.6,24.45),7.6))
    g.triangle("wall",P(T(0,24.2),5.6),P(T(11.2,24.2),5.6),P(T(5.6,24.2),7.6))
    # ---- main roof: steep gable ridge along v at u5.6, front gable field shingled
    B.roof_quad("roof",(T(-0.35,1.9),EAVE),(T(-0.35,17.7),EAVE),(T(5.6,17.7),RIDGE),(T(5.6,1.9),RIDGE))
    B.roof_quad("roof",(T(11.55,17.7),EAVE),(T(11.55,1.9),EAVE),(T(5.6,1.9),RIDGE),(T(5.6,17.7),RIDGE))
    g.triangle("roof",P(T(0,2.2),EAVE),P(T(11.2,2.2),EAVE),P(T(5.6,2.2),RIDGE))   # shingled front gable
    g.triangle("wall",P(T(11.2,17.4),EAVE),P(T(0,17.4),EAVE),P(T(5.6,17.4),RIDGE))
    # attic window in front gable + trim barge strips approximated by small rect
    f=faces["front"]; B.rect(f[0],f[1],0.5,0.85,8.3,9.7,mullions=0)
    # cross-gable on SE slope over bay (v5..9.5): ridge along u
    B.roof_quad("roof",(T(-0.4,5.0),7.0),(T(5.6,5.0),9.6),(T(5.6,9.5),9.6),(T(-0.4,9.5),7.0))
    # (single visible slope pair:)
    B.roof_quad("roof",(T(-0.4,9.5),7.0),(T(5.6,9.5),9.6),(T(5.6,7.25),10.15),(T(-0.4,7.25),8.15))
    g.triangle("roof",P(T(0,5.0),7.0),P(T(0,9.5),7.0),P(T(0,7.25),8.15))
    # dormers on NW slope (photo p.17 left dormer) + SE slope rear
    def dormer(u_face,v,side):
        # small gabled dormer projecting from slope; side=+1 NW face u=11.2, -1 SE u=0
        box_uv(u_face,v,1.25,1.3,7.3,8.75,"wall")
        seg=S(u_face,v-0.75,u_face,v+0.75) if side>0 else S(u_face,v+0.75,u_face,v-0.75)
        B.rect(seg[0],seg[1],0.5,0.8,7.55,8.65,mullions=0)
        # cap: two slopes
        uc=u_face
        B.roof_quad("roof",(T(uc-0.95,v-0.9),8.9),(T(uc+0.95,v-0.9),8.9),(T(uc,v-0.9),9.65),(T(uc,v-0.9),9.65))
        B.roof_quad("roof",(T(uc-0.95,v-0.9),8.9),(T(uc,v-0.9),9.65),(T(uc,v+0.9),9.65),(T(uc-0.95,v+0.9),8.9))
        B.roof_quad("roof",(T(uc+0.95,v+0.9),8.9),(T(uc,v+0.9),9.65),(T(uc,v-0.9),9.65),(T(uc+0.95,v-0.9),8.9))
    dormer(10.35,6.0,+1); dormer(10.35,12.5,+1); dormer(0.85,13.5,-1)
    # ---- enclosed porch across front v0..2.2
    pf=S(0,0,11.2,0)
    B.wall(pf[0],pf[1],1.15,"trim",0,0)                       # stone porch base
    for side in (S(0,2.2,0,0),S(11.2,0,11.2,2.2)):
        B.wall(side[0],side[1],1.15,"trim",0,0)
        B.rect(side[0],side[1],0.5,1.7,1.35,3.9,mullions=1)  # enclosed glass sides
    # glass panels between Ionic column pairs
    for i in range(5):
        B.rect(pf[0],pf[1],(i+0.5)/5,1.55,1.35,3.9,mullions=1)
    for u in (0.35,2.55,4.75,6.95,9.15,10.85):
        for du in (-0.22,0.22):
            c=T(u+du,0.12); B.column(c[0],c[1],1.15,4.15,r=0.10)
    box_uv(5.6,1.05,11.7,2.7,4.15,4.42,"roof")               # porch roof slab
    # balcony rail on porch roof (photo p.13/17)
    for i in range(15):
        c=T(0.6+i*0.72,0.25); B.column(c[0],c[1],4.42,5.05,r=0.035,square=True)
    seg=S(0.4,0.25,10.8,0.25); B.strip(seg[0],seg[1],5.0,5.12,"trim",0.03)
    B.door(pf[0],pf[1],0.5,w=1.25,h0=1.15,h1=3.55,double=True,transom=False)
    B.steps(pf[0],pf[1],0.5,w=2.2,top=1.15,n=5)
    # front wall behind porch: door + windows; upper 3 windows
    B.door(f[0],f[1],0.5,w=1.2,h0=1.15,h1=3.6,double=True)
    for t in (0.18,0.82): B.rect(f[0],f[1],t,1.25,1.7,3.9)
    for t in (0.2,0.5,0.8): B.rect(f[0],f[1],t,1.2,4.9,6.9)
    # ---- SE side: bay window v5..9.5 + regular windows
    se=faces["se"]
    def atv(v): return 1-(v-2.2)/15.2   # se segment runs v17.4 -> 2.2
    box_uv(-0.45,7.25,0.95,3.6,0,4.55,"wall")
    box_uv(-0.5,7.25,1.15,3.9,4.55,4.85,"roof")
    bseg=S(-0.95,9.0,-0.95,5.5)
    for t in (0.22,0.5,0.78): B.rect(bseg[0],bseg[1],t,0.95,1.7,4.1,mullions=0)
    B.strip(bseg[0],bseg[1],0,1.15,"trim",0.05)
    for v in (3.6,11.5,14.5):
        B.rect(se[0],se[1],atv(v),1.15,1.8,4.0); B.rect(se[0],se[1],atv(v),1.15,4.9,6.9)
    B.rect(se[0],se[1],atv(7.25),1.3,4.9,6.9)
    for v in (5.5,12.5): B.rect(se[0],se[1],atv(v),0.85,0.35,0.95,mullions=0)  # basement
    # ---- NW side windows
    nw=faces["nw"]
    def atv2(v): return (v-2.2)/15.2
    for v in (4.2,7.4,10.6,13.8,16.2):
        B.rect(nw[0],nw[1],atv2(v),1.15,1.8,4.0); B.rect(nw[0],nw[1],atv2(v),1.15,4.9,6.9)
    for v in (6,12): B.rect(nw[0],nw[1],atv2(v),0.85,0.35,0.95,mullions=0)
    # addition windows
    for name,seg in af.items():
        for t in (0.3,0.7):
            B.rect(seg[0],seg[1],t,1.1,1.7,3.6); B.rect(seg[0],seg[1],t,1.1,3.95,5.25)
    B.door(af["rear"][0],af["rear"][1],0.5,w=1.1,h0=0.4,h1=2.7,transom=False)
    # chimneys (photos: tall stacks at ridge + rear)
    for u,v,h in [(5.6,6.5,12.3),(5.6,14.5,12.1),(5.6,21.0,8.6)]:
        c=T(u,v); yaw=math.atan2(-EU[1],EU[0])
        g.box("wall",[c[0],(h-2.2+h)/2,-c[1]],[0.85,2.2,0.85],yaw=yaw)
        g.box("trim",[c[0],h-0.08,-c[1]],[1.02,0.16,1.02],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Yegen, Christian, House",GERS,B,
      [0.58,0.30,0.24,1],[0.34,0.30,0.28,1],[0.16,0.20,0.24,1],EAVE,RIDGE,
      "Manual bespoke from S7+Photos pp.1,13,15,17 viewed. 2.5-story soft red brick Queen Anne 35x50ft, sandstone foundation/trim, steep cross-gabled shingle roof w/ dormers, enclosed glass porch on paired Ionic columns, SE bay, 1950s rear addition. Eave 7.4/ridge 11.2m by photo proportion (Overture ML 5.59/8.56 rejected, flagged). Footprint 24.2x11.2m = porch+main+addition along depth. No generator, no photo textures.",
      texture="brick")
