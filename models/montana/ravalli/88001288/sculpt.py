#!/usr/bin/env python3
"""MANUAL bespoke: Daniel V. Bean House (88001288), Hamilton, c.1900.
Read PHYSICAL DESCRIPTION (S7 equivalent) + Photos p.1 (only photo; p.2 caption).
Evidence: stately 2-story wood frame, rubble-stone foundation w/ cement plaster,
5in steel clapboard, modified cross-axial plan, 12/12 pitched gable roof,
front porch wraps completely around front mimicking angle bay, horizontal
soffit + hip porch roof, solid clapboard porch railing, straight columns,
concrete steps, narrow tall 1/1 double-hung / fixed w/ colored transom,
1-story angle bay projecting south (photo: angle bay on side face w/ paired
windows + small hip cap), gable ends full eave returns, clapboard gables,
louvered shutters N+S, asphalt shingles, square corbelled central chimney,
hip-roof sunroom added south side.
FOOTPRINT FLAG: Overture polygon 20.3x11.9m is far larger than a house block
and includes the SE low wing/sunroom (and possibly outbuilding) extents with
a NE notch; main 2-story block sculpted in NW portion, low sunroom wing fills
SE protrusion, porch on east front facing notch. Orientation ~5deg from axes.
Heights: eave 6.1m, main ridge 9.7m (12/12 over ~7.2m half-span would be
higher; photo ridge/eave ratio used), chimney 10.7m. Overture ML height
6.99m treated as eave-ish, not ridge.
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
 {'gersId':'fd31f68c-7663-4960-b48e-d816c4f6dbd5','version':2,
  'outline':[[-114.1582585,46.2531332],[-114.1584353,46.2531225],[-114.158423,46.253026],[-114.1581714,46.2530413],[-114.158177,46.2530859],[-114.1582144,46.2530837],[-114.1582175,46.2531084],[-114.158255,46.2531061],[-114.1582585,46.2531332]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001288", "fd31f68c-7663-4960-b48e-d816c4f6dbd5"
ANG = math.radians(5)
def T(u,v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
EAVE, RIDGE = 6.1, 9.7
def build():
    pts,b = footprint(GERS); B=Builder(pts); g=B.g
    # main block u -8.6..3.8 (W-E), v -4.7..4.6 (S-N); front = east (+u)
    U0,U1,V0,V1 = -8.6,3.8,-4.7,4.6
    for seg in [S(U0,V1,U1,V1),S(U1,V1,U1,V0),S(U1,V0,U0,V0),S(U0,V0,U0,V1)]:
        B.wall(seg[0],seg[1],0.65,"trim",0,0.05)          # plastered stone foundation
        B.wall(seg[0],seg[1],EAVE,"wall",0.65,0)          # clapboard
        B.strip(seg[0],seg[1],EAVE-0.28,EAVE,"trim",0.14) # eave/soffit band
    # roofs: main gable ridge E-W + cross gable over north angle-bay bay
    # (manual_lib gable is axis-aligned; build rotated roofs manually)
    def gable_uv(u0,u1,v0,v1,eave,ridge,axis):
        e=0.42
        if axis=="u":
            vm=(v0+v1)/2
            B.roof_quad("roof",(T(u0-e,v1+e),eave),(T(u1+e,v1+e),eave),(T(u1+e,vm),ridge),(T(u0-e,vm),ridge))
            B.roof_quad("roof",(T(u1+e,v0-e),eave),(T(u0-e,v0-e),eave),(T(u0-e,vm),ridge),(T(u1+e,vm),ridge))
            for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,vm),ridge))
        else:
            um=(u0+u1)/2
            B.roof_quad("roof",(T(u1+e,v0-e),eave),(T(u1+e,v1+e),eave),(T(um,v1+e),ridge),(T(um,v0-e),ridge))
            B.roof_quad("roof",(T(u0-e,v1+e),eave),(T(u0-e,v0-e),eave),(T(um,v0-e),ridge),(T(um,v1+e),ridge))
            for v in (v0,v1): g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(um,v),ridge))
    gable_uv(U0,U1,V0,V1,EAVE,RIDGE,"u")
    gable_uv(-4.9,-1.7,V0-0.1,V1+0.05,EAVE,9.0,"v")      # cross gable (photo left gable)
    # eave returns on front gable: trim strips
    B.strip(*S(U1,V1,U1,V0),EAVE-0.05,EAVE+0.22,"trim",0.30)
    def win(seg,t,w=0.75,h0=1.35,h1=3.05,shut=True):
        B.rect(seg[0],seg[1],t,w,h0,h1,mullions=0)
        B.rect(seg[0],seg[1],t,w, h1-0.42,h1,mat="accent",trim=False,mullions=1)  # colored transom band
        if shut:
            L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
            for s in (-1,1):
                B.rect(seg[0],seg[1],t+s*(w/2+0.22)/L,0.30,h0,h1,mat="roof",trim=False,mullions=0)
    north=S(U0,V1,U1,V1); south=S(U1,V0,U0,V0); east=S(U1,V1,U1,V0); west=S(U0,V0,U0,V1)
    def at(seg,coord,lo,hi): return (coord-lo)/(hi-lo)
    # north side: paired upper under cross gable, angle bay below, windows E/W
    for u in (-4.15,-2.45):
        win(north,at(north,u,U0,U1),h0=4.05,h1=5.75)
    for u in (-7.3,0.6,2.6):
        win(north,at(north,u,U0,U1),h0=4.05,h1=5.75)
        win(north,at(north,u,U0,U1))
    # angle bay on north face (photo): angled sides, paired tall windows, hip cap
    bay=[(-4.9,V1),(-4.35,V1+0.95),(-2.25,V1+0.95),(-1.7,V1)]
    for i in range(3):
        a,bb=T(*bay[i]),T(*bay[i+1]); B.wall(a,bb,3.45,"wall",0.65,0); B.wall(a,bb,0.65,"trim",0,0.04)
    # bay cap: sloped quads to inset top
    top=[(-4.55,V1+0.15),(-4.1,V1+0.8),(-2.5,V1+0.8),(-2.05,V1+0.15)]
    for i in range(3):
        B.roof_quad("roof",(T(*bay[i]),3.45),(T(*bay[i+1]),3.45),(T(*top[i+1]),3.95),(T(*top[i]),3.95))
    bf=S(-4.35,V1+0.95,-2.25,V1+0.95)
    win(bf,0.28,w=0.72,shut=False); win(bf,0.72,w=0.72,shut=False)
    for seg in [S(-4.9,V1,-4.35,V1+0.95),S(-2.25,V1+0.95,-1.7,V1)]:
        win(seg,0.5,w=0.55,shut=False)
    # south side: angle bay (text) + windows
    for u in (-7.0,-4.6,0.8,2.7):
        win(south,at(south,u,U1,U0),h0=4.05,h1=5.75)
    for u in (-7.0,-1.2,1.8):
        win(south,at(south,u,U1,U0))
    sbay=[(-4.3,V0),(-3.8,V0-0.9),(-1.9,V0-0.9),(-1.4,V0)]
    for i in range(3):
        a,bb=T(*sbay[i]),T(*sbay[i+1]); B.wall(a,bb,3.4,"wall",0.65,0)
    stop=[(-3.95,V0-0.15),(-3.55,V0-0.75),(-2.15,V0-0.75),(-1.75,V0-0.15)]
    for i in range(3):
        B.roof_quad("roof",(T(*sbay[i]),3.4),(T(*sbay[i+1]),3.4),(T(*stop[i+1]),3.9),(T(*stop[i]),3.9))
    sbf=S(-3.8,V0-0.9,-1.9,V0-0.9); win(sbf,0.3,w=0.7,shut=False); win(sbf,0.7,w=0.7,shut=False)
    # east front behind porch: door + windows; upper paired in gable
    B.door(east[0],east[1],at(east,2.1,V1,V0),w=1.15,h0=0.75,h1=3.0,double=False)
    for v in (3.7,-1.9,-3.6): win(east,at(east,v,V1,V0))
    for v in (1.6,-0.4,-2.6): win(east,at(east,v,V1,V0),h0=4.05,h1=5.75)
    B.rect(east[0],east[1],0.5,0.8,6.7,8.0,mullions=0)   # gable window
    # west rear: windows + door
    for v in (2.8,0.2,-2.6):
        win(west,at(west,v,V0,V1),h0=4.05,h1=5.75); win(west,at(west,v,V0,V1))
    # wrap porch: east front + north-east return, hip roof, columns, solid railing
    # porch deck/railing outline (u,v): east strip + north strip east portion
    # outer railing edges only: east face + north return + south end
    for seg in [S(6.15,0.9,6.15,5.75),S(6.15,5.75,0.2,5.75),S(U1,0.9,6.15,0.9)]:
        B.wall(seg[0],seg[1],0.75,"trim",0,0.03)
        B.wall(seg[0],seg[1],1.55,"wall",0.75,0)
        B.strip(seg[0],seg[1],1.55,1.68,"trim",0.06)
    cols=[(6.0,1.1),(6.0,2.6),(6.0,4.0),(6.0,5.55),(4.2,5.55),(2.2,5.55),(0.45,5.55)]
    for u,v in cols:
        p=T(u,v); B.column(p[0],p[1],0.75,3.72,r=0.11,mat="trim")
    # porch hip roof: single slopes outer eave -> wall, hip corner
    B.roof_quad("roof",(T(6.4,0.65),3.78),(T(6.4,6.0),3.78),(T(U1-0.05,4.55),4.42),(T(U1-0.05,0.65),4.42))
    B.roof_quad("roof",(T(6.4,6.0),3.78),(T(0.0,6.0),3.78),(T(0.0,4.55),4.42),(T(U1-0.05,4.55),4.42))
    g.triangle("roof",P(T(6.4,0.65),3.78),P(T(U1-0.05,0.65),4.42),P(T(U1-0.05,0.65),3.78))
    B.steps(east[0],east[1],at(east,2.1,V1,V0),w=1.8,top=0.75,n=3)
    # low sunroom wing filling SE footprint protrusion (hip roof, many windows)
    W0,W1,WV0,WV1 = 3.8,10.55,-4.55,0.75
    for seg in [S(W0,WV1,W1,WV1),S(W1,WV1,W1,WV0),S(W1,WV0,W0,WV0)]:
        B.wall(seg[0],seg[1],0.5,"trim",0,0.04)
        B.wall(seg[0],seg[1],2.95,"wall",0.5,0)
    # hip roof rotated: manual quads
    e=0.35; ru0,ru1,rv=(W0+2.2,W1-2.2,(WV0+WV1)/2)
    B.roof_quad("roof",(T(W0-e,WV1+e),2.95),(T(W1+e,WV1+e),2.95),(T(ru1,rv),4.15),(T(ru0,rv),4.15))
    B.roof_quad("roof",(T(W1+e,WV0-e),2.95),(T(W0-e,WV0-e),2.95),(T(ru0,rv),4.15),(T(ru1,rv),4.15))
    g.triangle("roof",P(T(W1+e,WV0-e),2.95),P(T(W1+e,WV1+e),2.95),P(T(ru1,rv),4.15))
    g.triangle("roof",P(T(W0-e,WV1+e),2.95),P(T(W0-e,WV0-e),2.95),P(T(ru0,rv),4.15))
    wsouth=S(W1,WV0,W0,WV0); weast=S(W1,WV1,W1,WV0); wnorth=S(W0,WV1,W1,WV1)
    for u in (5.2,7.0,8.8): win(wsouth,at(wsouth,u,W1,W0),w=1.25,h0=0.95,h1=2.6,shut=False)
    for v in (-3.2,-1.4,0.1): win(weast,at(weast,v,WV1,WV0),w=1.1,h0=0.95,h1=2.6,shut=False)
    for u in (8.6,9.9): win(wnorth,at(wnorth,u,W0,W1),w=1.0,h0=0.95,h1=2.6,shut=False)
    # square corbelled central chimney
    p=T(-1.6,0.1); g.box("wall",[p[0],8.6,-p[1]],[0.85,4.2,0.85],yaw=-ANG)
    g.box("trim",[p[0],10.62,-p[1]],[1.08,0.22,1.08],yaw=-ANG)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Bean, Daniel V., House",GERS,B,
      [0.87,0.85,0.79,1],[0.34,0.33,0.32,1],[0.20,0.30,0.34,1],EAVE,10.73,
      "Manual bespoke from physical description+Photos p.1 viewed. Clapboard 2-story cross-gable, eave 6.1m ridge 9.7m chimney 10.73m by photo proportion (Overture ML 6.99m eave-ish); wrap porch w/ hip roof+solid railing, angle bays, SE sunroom wing. Footprint includes wing extents (flagged). No generator, no photo textures.",
      texture="clapboard")
