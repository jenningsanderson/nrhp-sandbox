#!/usr/bin/env python3
"""MANUAL bespoke: Flaming Arrow Ranch House and Office (98000229), 1934 Rustic log.
Read S7 + Photos pp.1,3,5,7,9,11 viewed (captions even pp.: west elevation,
west end of north, turret NW detail, main entry door, north, south).
Evidence: inverted-L plan, social wing base (N-S, downhill, slightly
dominant) + sleeping wing uphill; both low-pitched gable volumes, wood
shingles, generous open overhang, exposed log rafter/purlin ends; eave
dormer at re-entrant corner announcing main entrance, modest eave dormers
midway each side of uphill wing; 3-story octagonal log turret NW corner
(toe of L), open wood deck SW corner w/ hand-crafted log balustrade;
1-story above grade uphill, social wing daylights to 2-story downhill
facade, stone-faced foundation, all upper walls log (9-10in, cementitious
chinking, Swedish-notched exaggerated V-flared corner extensions, gable
ends log); narrow plumb fascia around turret octagonal roof facets;
downhill meadow (west) elevation: turret left, deck right, fieldstone
fiddleback chimney center flanked by large fixed windows main floor,
French door right of stone lower level; north: spaced pair rectangular
double-hung near uphill corner, square double-hung midway, projecting
offset pair 2/2 near entry + pair high near turret; east uphill: rect,
square, rear entry door, rect; south: multiple tall narrow divided lites
to deck (kitchen/dining), kitchen door left, bay window adjacent (recent),
spaced pair rectangular casements right, below south eave dormer; turret
all facades large fixed panes, lowest floor concrete w/ imbricated shingles
(recent); half-round log frames west wing, flat moldings east wing.
Photos confirm: dark horizontal logs, white-trim divided lites, turret
large panes 2 upper levels + shingled base, stone chimney, deck on posts.
FOOTPRINT MISMATCH (flagged): Overture Microsoft ML polygon is a plain
14.9x11.5m rectangle (rot 29deg) -- L-plan notch, octagonal turret and deck
are simplified away. Model restores L massing + turret + deck INSIDE the
ML bbox; SE quadrant is deck/notch, not enclosed volume. Overture height
7.38m used as wing ridge. Local u=ENE (east/uphill), v=NNW; west/social
wing u-7.44..-1.2, sleeping wing u-1.2..7.44 v0.2..5.74, deck in notch.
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
 {'gersId':'54dd1bfa-8bf2-4e0c-8478-8c474f37f0c7','version':4,
  'outline':[[-110.8840051,45.8084806],[-110.8841713,45.8084154],[-110.8840987,45.8083254],[-110.8839325,45.8083905],[-110.8840051,45.8084806]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "98000229", "54dd1bfa-8bf2-4e0c-8478-8c474f37f0c7"
ANG = math.radians(29)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def prism(u0,u1,v0,v1,h0,h1,mat,cap=True):
        B.c = T((u0+u1)/2,(v0+v1)/2)
        for a,bb in [S(u0,v0,u1,v0),S(u1,v0,u1,v1),S(u1,v1,u0,v1),S(u0,v1,u0,v0)]:
            B.wall(a,bb,h1,mat,h0,0)
        if cap: B.roof_quad(mat,(T(u0,v0),h1),(T(u1,v0),h1),(T(u1,v1),h1),(T(u0,v1),h1))
        B.c=(0,0)
    def gable(u0,u1,v0,v1,eave,ridge,axis):
        e=0.55  # generous overhang
        if axis=="v":
            um=(u0+u1)/2
            B.roof_quad("roof",(T(u1+e,v0-e),eave),(T(u1+e,v1+e),eave),(T(um,v1+e),ridge),(T(um,v0-e),ridge))
            B.roof_quad("roof",(T(u0-e,v1+e),eave),(T(u0-e,v0-e),eave),(T(um,v0-e),ridge),(T(um,v1+e),ridge))
            for v in (v0,v1): g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(um,v),ridge))
        else:
            vm=(v0+v1)/2
            B.roof_quad("roof",(T(u0-e,v1+e),eave),(T(u1+e,v1+e),eave),(T(u1+e,vm),ridge),(T(u0-e,vm),ridge))
            B.roof_quad("roof",(T(u1+e,v0-e),eave),(T(u0-e,v0-e),eave),(T(u0-e,vm),ridge),(T(u1+e,vm),ridge))
            for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,vm),ridge))
    def log_corners(corners, h0, h1):
        # exaggerated Swedish-notch corner extensions: stacked protruding log ends
        for (u,v) in corners:
            hh=h0+0.28
            k=0
            while hh<h1-0.1:
                if k%2==0: prism(u-0.42,u+0.42,v-0.16,v+0.16,hh-0.14,hh+0.14,"roof")
                else: prism(u-0.16,u+0.16,v-0.42,v+0.42,hh-0.14,hh+0.14,"roof")
                hh+=0.56; k+=1
    EAVE=5.7
    # social (west/downhill) wing: stone foundation to 2.7, log above
    prism(-7.44,-1.2,-5.74,5.74,0,2.7,"roof",cap=False)
    prism(-7.44,-1.2,-5.74,5.74,2.7,EAVE,"wall",cap=False)
    gable(-7.44,-1.2,-5.74,5.74,EAVE,7.45,"v")
    # sleeping (east/uphill) wing
    prism(-1.2,7.44,0.2,5.74,0,0.65,"roof",cap=False)
    prism(-1.2,7.44,0.2,5.74,0.65,EAVE,"wall",cap=False)
    gable(-1.2,7.44,0.2,5.74,EAVE,7.3,"u")
    log_corners([(-7.44,-5.74),(-7.44,5.74),(-1.2,-5.74),(7.44,5.74),(7.44,0.2)],0.7,EAVE)
    # exposed rafter/purlin ends under eaves (small roof-mat blocks)
    for uu in [x*0.9-7.0 for x in range(16)]:
        prism(uu,uu+0.16,5.74,6.25,EAVE-0.32,EAVE-0.12,"roof")
    for vv in [x*0.9-5.3 for x in range(13)]:
        prism(-7.95,-7.44,vv,vv+0.16,EAVE-0.32,EAVE-0.12,"roof")
    # ---- octagonal turret NW corner
    cu,cv,R= -6.0,4.15,2.05
    octpts=[(cu+R*math.cos(math.radians(22.5+45*k)), cv+R*math.sin(math.radians(22.5+45*k))) for k in range(8)]
    B.c=T(cu,cv)
    for k in range(8):
        a,b2=S(*octpts[k],*octpts[(k+1)%8])
        B.wall(a,b2,2.7,"roof",0,0)       # shingled/concrete base
        B.wall(a,b2,8.35,"wall",2.7,0)    # log upper levels
        # large fixed panes, 2 levels, on outward facets
        B.rect(a,b2,0.5,1.05,3.25,5.35,mullions=1)
        B.rect(a,b2,0.5,1.05,6.05,7.95,mullions=1)
        B.rect(a,b2,0.5,0.7,0.9,1.9,mullions=0)
    B.c=(0,0)
    # turret fascia ring + low octagonal roof
    for k in range(8):
        a,b2=S(*octpts[k],*octpts[(k+1)%8]); B.c=T(cu,cv)
        B.strip(a,b2,8.35,8.62,"trim",0.16)
    B.c=(0,0)
    apex=[T(cu,cv)[0],9.45,-T(cu,cv)[1]]
    for k in range(8):
        p1=octpts[k]; p2=octpts[(k+1)%8]
        q1=(cu+(p1[0]-cu)*1.14, cv+(p1[1]-cv)*1.14); q2=(cu+(p2[0]-cu)*1.14, cv+(p2[1]-cv)*1.14)
        g.triangle("roof",P(T(*q1),8.62),P(T(*q2),8.62),apex)
    # south gable end of social wing (deck side)
    sg=S(-7.44,-5.74,-1.2,-5.74); B.c=T(-4.3,0)
    B.rect(sg[0],sg[1],0.32,1.0,3.4,5.2,mullions=1)
    B.rect(sg[0],sg[1],0.68,1.0,3.4,5.2,mullions=1)
    B.rect(sg[0],sg[1],0.5,0.8,0.9,2.1,mullions=1); B.c=(0,0)
    # ---- fieldstone fiddleback chimney, west face center
    prism(-8.25,-7.35,-1.15,1.15,0,3.4,"roof")
    prism(-8.1,-7.35,-0.78,0.78,3.4,6.4,"roof")
    prism(-7.95,-7.35,-0.55,0.55,6.4,8.15,"roof")
    prism(-8.05,-7.3,-0.68,0.68,8.15,8.35,"trim")
    # ---- west elevation windows/doors
    west=S(-7.44,5.74,-7.44,-5.74); B.c=T(-4.3,0)
    B.rect(west[0],west[1],0.30,1.35,3.35,5.3,mullions=1)   # large fixed N of chimney (turret side)
    B.rect(west[0],west[1],0.70,1.35,3.35,5.3,mullions=1)   # large fixed S of chimney
    B.rect(west[0],west[1],0.72,1.15,0.25,2.45,mullions=1)  # French door lower right
    B.rect(west[0],west[1],0.28,0.95,0.8,1.9,mullions=1)
    # north sleeping elevation
    north=S(-1.2,5.74,7.44,5.74); B.c=T(3,3)
    for t,w,hh in [(0.30,0.95,(3.3,5.1)),(0.43,0.95,(3.3,5.1)),(0.72,0.95,(3.7,5.1))]:
        B.rect(north[0],north[1],t,w,hh[0],hh[1],mullions=1)
    # east uphill elevation: rect, square, rear door, rect
    east=S(7.44,5.74,7.44,0.2)
    B.rect(east[0],east[1],0.16,0.95,3.3,5.1,mullions=1)
    B.rect(east[0],east[1],0.40,0.9,3.8,5.0,mullions=1)
    B.rect(east[0],east[1],0.64,1.0,2.75,4.95,mullions=0)
    B.rect(east[0],east[1],0.88,0.95,3.3,5.1,mullions=1)
    # south sleeping/deck elevation: tall narrow lites, kitchen door, bay, casement pair
    south=S(7.44,0.2,-1.2,0.2); B.c=T(3,3)
    for t in (0.62,0.72,0.82):
        B.rect(south[0],south[1],t,0.62,3.0,5.35,mullions=0)
    B.rect(south[0],south[1],0.48,1.0,2.75,4.95,mullions=0)  # kitchen door to deck
    for t in (0.14,0.26):
        B.rect(south[0],south[1],t,0.9,3.4,5.15,mullions=1)   # casement pair
    B.c=(0,0)
    prism(4.15,5.35,-0.55,0.2,2.9,5.0,"wall",cap=False)       # bay window (recent)
    bay=S(4.15,-0.55,5.35,-0.55); B.c=T(4.75,1.5)
    B.rect(bay[0],bay[1],0.5,0.95,3.3,4.85,mullions=1); B.c=(0,0)
    prism(4.0,5.5,-0.7,0.25,5.0,5.22,"roof")
    # main entry at re-entrant corner (decorative door, dormer above)
    entry=S(-0.4,0.2,-1.2,0.2)
    # dormers: entrance + midway N/S uphill wing
    def dormer(u,v,sgn):
        # sgn +1 faces north (v+), -1 faces south
        prism(u-0.65,u+0.65, v if sgn>0 else v-0.85, v+0.85 if sgn>0 else v, EAVE-0.55,EAVE+0.75,"wall",cap=False)
        seg=S(u-0.65, v+ (0.85 if sgn>0 else -0.85), u+0.65, v+(0.85 if sgn>0 else -0.85))
        B.c=T(u, v-sgn*2)
        B.rect(seg[0],seg[1],0.5,0.72,EAVE-0.25,EAVE+0.55,mullions=1); B.c=(0,0)
        B.roof_quad("roof",(T(u-0.85,v+sgn*1.0),EAVE+0.8),(T(u,v+sgn*1.0),EAVE+1.35),(T(u,v-sgn*0.9),EAVE+1.35),(T(u-0.85,v-sgn*0.9),EAVE+0.8))
        B.roof_quad("roof",(T(u,v+sgn*1.0),EAVE+1.35),(T(u+0.85,v+sgn*1.0),EAVE+0.8),(T(u+0.85,v-sgn*0.9),EAVE+0.8),(T(u,v-sgn*0.9),EAVE+1.35))
    dormer(3.1,5.74,1); dormer(3.1,0.2,-1); dormer(-0.55,0.2,-1)
    # entry door under entrance dormer, on south face near corner
    B.c=T(3,3); B.rect(south[0],south[1],0.955,1.05,2.75,5.0,mullions=0); B.c=(0,0)
    # ---- deck in SE notch: platform, posts, log balustrade, stairs
    prism(-1.2,5.6,-5.74,0.2,2.5,2.72,"roof")
    for (u,v) in [(-0.8,-5.3),(1.5,-5.3),(3.8,-5.3),(5.2,-5.3),(5.2,-2.5),(5.2,-0.2)]:
        p=T(u,v); g.cylinder("roof",[p[0],0,-p[1]],0.14,2.55,segments=8)
    # balustrade top rails + balusters S and E edges
    prism(-1.2,5.6,-5.82,-5.62,3.62,3.8,"roof"); prism(5.42,5.62,-5.74,0.2,3.62,3.8,"roof")
    for k in range(14):
        u=-0.9+k*0.48; prism(u,u+0.11,-5.78,-5.66,2.72,3.66,"wall")
    for k in range(12):
        v=-5.4+k*0.48; prism(5.46,5.58,v,v+0.11,2.72,3.66,"wall")
    for i in range(5):  # stairs down at SE
        prism(5.6+i*0.34,5.95+i*0.34,-3.4,-2.2,0,2.5-i*0.5,"roof")
    return B

if __name__=="__main__":
    B=build()
    write_model(REF,"Flaming Arrow Ranch House and Office",GERS,B,
        [0.38,0.27,0.19,1],[0.30,0.25,0.21,1],[0.14,0.17,0.20,1],5.7,9.45,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Log L-plan, eave 5.7m wing ridges 7.45/7.3m (Overture 7.38m), 3-story octagonal turret to 9.45m, stone fiddleback chimney 8.35m, deck w/ log balustrade in SE notch. ML footprint rectangle simplifies L/turret/deck; massing restored inside bbox, flagged. No generator, no photo textures.",
        texture="clapboard")
