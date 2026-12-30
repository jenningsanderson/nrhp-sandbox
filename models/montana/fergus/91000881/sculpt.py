#!/usr/bin/env python3
"""MANUAL bespoke: N-Bar Ranch (91000881) - matched building in complex.
Read S7 (Buildings #1-16) + Photos pp.1,3,5,7,9,11,13,15,17,19,21,23,25,27,
29,31,33,35,37 + sketch map (Text PDF p.12).
COMPLEX: 13 contributing + 3 non-contributing buildings; matched Overture
polygon is ONE 13.2x11.8m ML rectangle near complex center. Identity is NOT
certain from match data (confidence medium, district polygon): position/size/
height are consistent with the central T-shaped cookhouse (#2, ca.1885,
square-hewn log, clapboard, single story, moderately-pitched gable, shed
porches NE/SE corners, long porch south side, enclosed porch NE) / office
(#3, same T form) type - NOT the main residence (#11, NE edge by ridge),
barns (west) or quonset (#14). Modeled as that documented T form; identity
uncertainty flagged in footprintMismatch, other buildings not modeled.
Evidence used: white paint + green roofing on major ranch buildings, milled
clapboard + cornerboards, similar scale/massing/fenestration rhythm, 6/6
double-hung sash (handmade), corbelled brick chimney near wing intersection
(office description, same form), porches photos pp.21-29.
Heights: Overture ML 4.26m (roof-mean-like for 1-story gable); eave 3.35m,
ridge 5.45m main / 5.5m stem by photo proportion; manifest total 6.49 generic.
Local: u west->east (long axis), v south->north. T: main bar north, stem SW.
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
 {'gersId':'804780eb-bca1-449c-901a-ae9c043e9e28','version':4,
  'outline':[[-108.9389635,46.8542014],[-108.9391308,46.8541718],[-108.939092,46.8540693],[-108.9389246,46.854099],[-108.9389635,46.8542014]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="91000881","804780eb-bca1-449c-901a-ae9c043e9e28"
EU=(0.97,0.25); EV=(-0.25,0.97)
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def vol(B,u0,u1,v0,v1):
    b=Builder([T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)]); b.g=B.g
    return b,{"N":(T(u0,v1),T(u1,v1)),"S":(T(u1,v0),T(u0,v0)),
              "E":(T(u1,v1),T(u1,v0)),"W":(T(u0,v0),T(u0,v1))}
def gable(B,u0,u1,v0,v1,eave,top,axis="u",over=0.38):
    if axis=="u":  # ridge along u
        vm=(v0+v1)/2
        B.roof_quad("roof",(T(u0-over,v0-over),eave),(T(u1+over,v0-over),eave),(T(u1+over,vm),top),(T(u0-over,vm),top))
        B.roof_quad("roof",(T(u1+over,v1+over),eave),(T(u0-over,v1+over),eave),(T(u0-over,vm),top),(T(u1+over,vm),top))
        for u in (u0,u1): B.g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,vm),top))
    else:
        um=(u0+u1)/2
        B.roof_quad("roof",(T(u1+over,v0-over),eave),(T(u1+over,v1+over),eave),(T(um,v1+over),top),(T(um,v0-over),top))
        B.roof_quad("roof",(T(u0-over,v1+over),eave),(T(u0-over,v0-over),eave),(T(um,v0-over),top),(T(um,v1+over),top))
        for v in (v0,v1): B.g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(um,v),top))
def shed_porch(B,u0,u1,v0,v1,h_wall=3.0,h_edge=2.45,posts=True):
    # shed roof slab sloping from wall (v1) to edge (v0) + posts at edge corners
    B.roof_quad("roof",(T(u0,v0),h_edge),(T(u1,v0),h_edge),(T(u1,v1),h_wall),(T(u0,v1),h_wall))
    B.g.quad("trim",P(T(u0,v0),h_edge-0.14),P(T(u1,v0),h_edge-0.14),P(T(u1,v0),h_edge),P(T(u0,v0),h_edge),u=3,v=1)
    if posts:
        for u in (u0+0.15,(u0+u1)/2,u1-0.15):
            c=T(u,v0+0.12); B.g.box("trim",[c[0],h_edge/2,-c[1]],[0.14,h_edge,0.14],
                                      yaw=math.atan2(-EU[1],EU[0]))
    # porch deck
    B.g.quad("trim",P(T(u0,v0),0.28),P(T(u1,v0),0.28),P(T(u1,v1),0.28),P(T(u0,v1),0.28),
             u=3,v=1,normal=[0,1,0])

def build():
    pts,_=footprint(GERS); B=Builder(pts)
    EAVE=3.35
    # main bar (north): u -6.5..6.5, v 0.6..5.8
    m,mf=vol(B,-6.5,6.5,0.6,5.8)
    for seg in mf.values():
        m.wall(seg[0],seg[1],EAVE,"wall",0,0)
        m.strip(seg[0],seg[1],0,0.42,"trim",0.09)       # stone foundation band
    gable(B,-6.5,6.5,0.6,5.8,EAVE,5.45,axis="u")
    # stem wing (SW): u -6.5..-1.3, v -5.8..0.6, gable ridge along v
    s,sf=vol(B,-6.5,-1.3,-5.8,0.9)
    for seg in sf.values():
        s.wall(seg[0],seg[1],EAVE,"wall",0,0)
        s.strip(seg[0],seg[1],0,0.42,"trim",0.09)
    gable(B,-6.5,-1.3,-5.8,0.9,EAVE,5.15,axis="v")
    # cornerboards (trim strips at main corners)
    for (cu,cv) in ((-6.5,5.8),(6.5,5.8),(6.5,0.6),(-6.5,-5.8),(-1.3,-5.8)):
        c=T(cu,cv); B.g.box("trim",[c[0],EAVE/2,-c[1]],[0.24,EAVE,0.24],
                            yaw=math.atan2(-EU[1],EU[0]))
    # fenestration 6/6: north main, east gable end, south main (behind porch)
    seg=mf["N"]
    for i,u in enumerate((-5.2,-2.6,0.0,2.6,5.2)):
        m.rect(seg[0],seg[1],(u+6.5)/13,0.95,1.05,2.75,mullions=1)
    seg=mf["E"]
    m.rect(seg[0],seg[1],0.5,0.95,1.05,2.75,mullions=1)
    m.rect(seg[0],seg[1],0.5,0.8,3.9,4.9,mullions=1)     # gable window
    seg=mf["S"]
    for u in (0.2,3.0,5.6):
        m.rect(seg[0],seg[1],(6.5-u)/13,0.95,1.05,2.75,mullions=1)
    m.door(seg[0],seg[1],(6.5-1.6)/13,w=1.0,h0=0.3,h1=2.55,transom=False)
    # stem: west + south gable + east (porch side)
    seg=sf["W"]
    for v in (-4.4,-1.8):
        s.rect(seg[0],seg[1],(v+5.8)/6.7,0.95,1.05,2.75,mullions=1)
    seg=sf["S"]
    s.rect(seg[0],seg[1],0.5,0.95,1.05,2.75,mullions=1)
    s.rect(seg[0],seg[1],0.5,0.75,3.85,4.75,mullions=1)
    seg=sf["E"]
    s.door(seg[0],seg[1],0.35,w=1.0,h0=0.3,h1=2.55,transom=False)
    s.rect(seg[0],seg[1],0.75,0.95,1.05,2.75,mullions=1)
    # long south porch (main bar) + SE corner shed porch (stem east)
    shed_porch(B,-1.1,6.5,-1.15,0.6)
    shed_porch(B,-1.3,0.6,-5.8,-2.2,h_wall=2.95,h_edge=2.4)
    # corbelled brick chimney near wing intersection
    c=T(-3.9,1.6); yaw=math.atan2(-EU[1],EU[0])
    B.g.box("accent",[c[0],5.55,-c[1]],[0.72,2.3,0.72],yaw=yaw)
    B.g.box("trim",[c[0],6.72,-c[1]],[0.92,0.18,0.92],yaw=yaw)
    B.g.box("accent",[c[0],6.35,-c[1]],[0.86,0.22,0.86],yaw=yaw)
    return B

if __name__=="__main__":
    B=build()
    write_model(REF,"N-Bar Ranch",GERS,B,
        [0.96,0.94,0.89,1],[0.20,0.32,0.24,1],[0.24,0.17,0.14,1],3.35,6.8,
        "Manual bespoke from S7+Photos+sketch map viewed. Matched 13.2x11.8m ML rectangle in 13-contributing-building complex modeled as documented central T-shaped cookhouse/office form: white clapboard, green gable roofs eave 3.35m ridge 5.45m, south long porch, SE shed porch, enclosed porch, 6/6 sash, corbelled brick chimney. Identity uncertain (medium confidence district match) and other 15 buildings not modeled - flagged. No generator, no photo textures.",
        texture="clapboard")
