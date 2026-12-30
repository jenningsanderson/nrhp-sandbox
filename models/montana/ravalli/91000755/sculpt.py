#!/usr/bin/env python3
"""MANUAL bespoke: McFarlane House (91000755), 200 College St, Stevensville, 1895.
Read S7 + Photos pp.1,3 (captions 2,4).
Evidence: two-story ell-shaped vernacular Gabled-Ell, intersecting gabled
roofs, clapboard, diamond-cut (fish-scale) shingles in gable ends, wide
projecting water table, corner boards with suggestive capitals, wide frieze
beneath enclosed eaves, low stone foundation, asphalt shingles. West windows
1-over-1, elsewhere 2-over-2, singly or paired, molded entablatures. Main
entrance faces College St west in recessed ell, small porch on turned posts,
wooden deck. Hip-roofed addition rear SE, shed-roofed addition rear NE (both
historic-period, same siding/windows), recent enclosed vestibule on east of
hip addition. Two interior brick chimneys (centre; north end of south wing).
Modern 2-bay garage east near alley noncontributing, not modeled.
Photo p.1 west elevation: north gable-front wing left (upper single window,
ground paired), recessed entry+porch centre, north wing right with upper
window, chimney at ridge centre. Photo p.3 east+north: north gable end two
upper windows, east side windows, lower shed/hip additions, ladder.
FOOTPRINT: OSM outline, west front edge 9.97m, depth ~8.2m main + SE
protrusion to ~11.2m (hip addition) + NE shed step. Principal facade west
(College St, S7). Local u=S->N along west front, v=east inward.
Heights: eave 5.6m ridge 7.7m by 2-story photo proportion (Overture ML
height 5.09m treated as eave-ish/underestimate, manifest total 6.88 too low
for roof pitch in photos; flagged)."""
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
 {'gersId':'8615ab23-7b97-4b57-b3f9-f232f6babed3','version':2,
  'outline':[[-114.0900969,46.510766],[-114.0902016,46.510782],[-114.0902301,46.510694],[-114.0901079,46.5106753],[-114.090106,46.5106811],[-114.0900851,46.5106779],[-114.0900749,46.5107095],[-114.0900981,46.510713],[-114.0900856,46.5107515],[-114.0901008,46.5107538],[-114.0900969,46.510766]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000755", "8615ab23-7b97-4b57-b3f9-f232f6babed3"
EU = (0.219, 0.976); EV = (0.976, -0.219); ORIGIN = (-5.93, -3.55)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 5.6, 7.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(u0,u1,v0,v1,h0,h1,mat="wall"):
        for seg in [S(u0,v0,u1,v0),S(u1,v0,u1,v1),S(u1,v1,u0,v1),S(u0,v1,u0,v0)]:
            B.wall(seg[0],seg[1],h1,mat,h0,0)
        a,bb,c,d=T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)
        g.quad(mat,P(a,h1),P(bb,h1),P(c,h1),P(d,h1),u=2,v=2,normal=[0,1,0])
    def gable_uv(u0,u1,v0,v1,eave,top,axis,over=0.32):
        if axis=="v":
            ru=(u0+u1)/2
            B.roof_quad("roof",(T(u0-over,v0-over),eave),(T(u0-over,v1+over),eave),(T(ru,v1+over),top),(T(ru,v0-over),top))
            B.roof_quad("roof",(T(u1+over,v1+over),eave),(T(u1+over,v0-over),eave),(T(ru,v0-over),top),(T(ru,v1+over),top))
            for v in (v0,v1): g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(ru,v),top))
        else:
            rv=(v0+v1)/2
            B.roof_quad("roof",(T(u0-over,v0-over),eave),(T(u1+over,v0-over),eave),(T(u1+over,rv),top),(T(u0-over,rv),top))
            B.roof_quad("roof",(T(u1+over,v1+over),eave),(T(u0-over,v1+over),eave),(T(u0-over,rv),top),(T(u1+over,rv),top))
            for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,rv),top))
    def diamonds(seg, t0, t1, hbase):
        # diamond-cut shingle pattern in gable: rows of small diamonds
        for row, h in enumerate([hbase, hbase+0.42, hbase+0.84, hbase+1.26]):
            n = 7 - row
            for i in range(n):
                t = t0 + (t1-t0)*(i+0.5)/n
                # shrink row width toward peak
                tt = 0.5 + (t-0.5)*(1-row*0.16)
                B.poly(seg[0], seg[1], tt, 0.30,
                       [(0,h-0.16),(0.5,h),(0,h+0.16),(-0.5,h)], "trim", 0.06)
    # north gable-front wing (p.1 left, camera SW looking NE) + south wing
    # with recessed west wall / ell porch south of it
    box_uv(5.6,10.0,0,8.2,0,EAVE); gable_uv(5.6,10.0,0,8.2,EAVE,RIDGE,"v")
    box_uv(0,5.6,1.9,8.2,0,EAVE); gable_uv(0,5.6,1.9,8.2,EAVE,RIDGE,"u")
    # SE hip-roofed addition (1 story) + east vestibule
    box_uv(0.4,4.3,8.2,11.2,0,2.9)
    # hip roof: ridge along u at v=9.7
    B.roof_quad("roof",(T(0.15,8.0),2.9),(T(4.55,8.0),2.9),(T(3.7,9.7),3.9),(T(1.0,9.7),3.9))
    B.roof_quad("roof",(T(4.55,11.4),2.9),(T(0.15,11.4),2.9),(T(1.0,9.7),3.9),(T(3.7,9.7),3.9))
    g.triangle("roof",P(T(4.55,8.0),2.9),P(T(4.55,11.4),2.9),P(T(3.7,9.7),3.9))
    g.triangle("roof",P(T(0.15,11.4),2.9),P(T(0.15,8.0),2.9),P(T(1.0,9.7),3.9))
    box_uv(1.6,3.1,11.2,11.9,0,2.4,"trim")  # recent vestibule, vertical boards
    # NE shed-roofed addition
    box_uv(7.4,10.0,8.2,9.4,0,2.8)
    B.roof_quad("roof",(T(7.25,8.05),3.25),(T(10.15,8.05),3.25),(T(10.15,9.6),2.75),(T(7.25,9.6),2.75))
    west_n=S(5.6,0,10.0,0); west_s=S(0,1.9,5.6,1.9); south=S(4.4,0,0,0)
    # south face is v=0? south wing south wall is u=0 face:
    south_face=S(0,8.2,0,1.9); north_face=S(10.0,0,10.0,8.2)
    east_face=S(0,8.2,10.0,8.2); ell_side=S(5.6,1.9,5.6,0)
    for seg in (west_s,west_n,south_face,north_face,east_face):
        B.strip(seg[0],seg[1],0,0.5,"trim",0.07)        # stone foundation
        B.strip(seg[0],seg[1],0.62,0.92,"trim",0.16)    # projecting water table
        B.strip(seg[0],seg[1],5.22,EAVE,"trim",0.15)    # wide frieze, enclosed eaves
    # corner boards with capitals on west corners
    for seg,t in [(west_n,0.015),(west_n,0.985),(west_s,0.015)]:
        B.rect(seg[0],seg[1],t,0.24,0.92,5.22,mat="trim",trim=False,mullions=0)
        B.rect(seg[0],seg[1],t,0.36,4.85,5.22,mat="trim",trim=False,mullions=0)
    # west elevation (p.1): north gable wing upper single, ground paired
    B.rect(west_n[0],west_n[1],0.5,1.0,3.6,5.05,mullions=0)
    B.rect(west_n[0],west_n[1],0.42,1.7,1.25,2.75,mullions=1)
    diamonds(west_n,0.08,0.92,EAVE+0.28)
    # recessed ell entry porch: deck, turned posts (slim cylinders+capitals), hip-ish roof
    box_uv(3.9,5.85,0.35,1.9,0,0.32,"trim")
    for (u,v) in [(4.05,0.5),(5.7,0.5)]:
        p=T(u,v); B.column(p[0],p[1],0.32,2.95,r=0.075,mat="trim")
    B.roof_quad("roof",(T(3.75,0.2),3.05),(T(6.0,0.2),3.05),(T(6.0,2.05),3.35),(T(3.75,2.05),3.35))
    B.door(west_s[0],west_s[1],0.87,w=1.05,h0=0.32,h1=2.55,transom=False)
    B.steps(west_s[0],west_s[1],0.87,w=1.5,top=0.32,n=2)
    # south wing west windows (p.1 right of porch)
    B.rect(west_s[0],west_s[1],0.55,1.0,1.25,2.75,mullions=0)
    B.rect(west_s[0],west_s[1],0.55,1.0,3.6,5.05,mullions=0)
    B.rect(west_s[0],west_s[1],0.18,1.0,3.6,5.05,mullions=0)
    # south face windows
    for t in (0.3,0.68):
        B.rect(south_face[0],south_face[1],t,0.95,1.25,2.75,mullions=0)
        B.rect(south_face[0],south_face[1],t,0.95,3.6,5.05,mullions=0)
    # north gable (p.3): two upper, one ground; diamond shingles
    for t in (0.32,0.68): B.rect(north_face[0],north_face[1],t,0.9,3.6,5.05,mullions=0)
    B.rect(north_face[0],north_face[1],0.5,0.95,1.25,2.75,mullions=0)
    # east gable of north wing (p.3 centre): diamond shingles
    east_gable=S(5.6,8.2,10.0,8.2); diamonds(east_gable,0.1,0.9,EAVE+0.28)
    # east face (p.3) + additions
    for t in (0.25,0.62):
        B.rect(east_face[0],east_face[1],t,0.95,3.6,5.05,mullions=0)
        B.rect(east_face[0],east_face[1],t,0.95,1.25,2.75,mullions=0)
    hip_east=S(4.3,8.2,4.3,11.2); hip_south=S(0.4,11.2,4.3,11.2)
    B.rect(hip_east[0],hip_east[1],0.5,0.95,1.1,2.45,mullions=0)
    for t in (0.3,0.7): B.rect(hip_south[0],hip_south[1],t,0.95,1.1,2.45,mullions=0)
    shed_east=S(7.4,9.4,10.0,9.4)
    B.rect(shed_east[0],shed_east[1],0.5,0.9,1.1,2.4,mullions=0)
    # two brick chimneys
    yaw=math.atan2(-EU[1],EU[0])
    for (u,v) in [(5.3,4.6),(6.8,6.5)]:
        c=T(u,v); g.box("roof",[c[0],7.55,-c[1]],[0.62,1.9,0.62],yaw=yaw)
        g.box("trim",[c[0],8.52,-c[1]],[0.78,0.14,0.78],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"McFarlane House",GERS,B,
        [0.86,0.83,0.76,1],[0.40,0.38,0.36,1],[0.16,0.20,0.24,1],EAVE,8.6,
        "Manual bespoke from S7 + Photos pp.1,3 viewed. 2-story clapboard Gabled-Ell, "
        "intersecting gables, diamond-shingle gable ends, water table/corner boards/frieze, "
        "stone foundation, recessed west entry porch on turned posts, SE hip + NE shed rear "
        "additions, two brick chimneys. Eave 5.6m ridge 7.7m chimney 8.6m by photo (ML 5.09m "
        "underestimate flagged). No generator, no photo textures.",
        texture="clapboard")
