#!/usr/bin/env python3
"""MANUAL bespoke: Mount Brown Fire Lookout (86003693), 1928, Glacier NP.
Read S7 (incl. addendum interior) + Photo p.1 (caption p.2, 1982).
Evidence: two-story frame, clapboard siding, 196 sq ft each floor, standard
14x14-ft house set on 10-ft tower with catwalk; second floor surrounded by
frame catwalk; large multi-light awning windows dominate all four elevations
(walls of windows); paneled/vertical-plank door with storm shutter; basement
storage created by elevated construction, exposed frame walls; cedar shingles
originally. Photo p.1: glazed cab (4 large panes/face over awning row), white
window framing + white catwalk railing, diagonal brackets under catwalk,
dark horizontal siding on lower story, low hipped roof wide overhang, one
corner on X-braced legs over rock.
FOOTPRINT: Overture/OSM 4.8x4.6m square ~ cab (4.27m) + catwalk edge;
catwalk modeled 5.7m square per photo proportion (extends ~0.45m beyond
polygon each side, flagged minor). Heights: 10ft tower=3.05m to cab floor,
cab eave 5.75m, hip top 6.7m; Overture floors-derived 6.4m total close,
NRHP dimensions govern (flagged).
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
 {'gersId':'c82beaa9-d4c8-4ba6-b75b-d22085221cd2','version':1,
  'outline':[[-113.8337227,48.6288303],[-113.8337835,48.6288287],[-113.8337813,48.6287884],[-113.8337181,48.62879],[-113.8337204,48.6288303],[-113.8337227,48.6288303]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="86003693","c82beaa9-d4c8-4ba6-b75b-d22085221cd2"
# footprint nearly axis-aligned; slight rotation from polygon long edge
EU=(0.995,0.10); EV=(-0.10,0.995)
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def vol(B,u0,u1,v0,v1):
    b=Builder([T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)]); b.g=B.g
    return b,{"N":(T(u0,v1),T(u1,v1)),"S":(T(u1,v0),T(u0,v0)),
              "E":(T(u1,v1),T(u1,v0)),"W":(T(u0,v0),T(u0,v1))}
def hip(B,u0,u1,v0,v1,eave,top,over=0.42):
    u0-=over;u1+=over;v0-=over;v1+=over; um,vm=(u0+u1)/2,(v0+v1)/2
    B.roof_quad("roof",(T(u0,v0),eave),(T(u1,v0),eave),(T(um,vm),top),(T(um,vm),top))
    B.roof_quad("roof",(T(u1,v1),eave),(T(u0,v1),eave),(T(um,vm),top),(T(um,vm),top))
    B.g.triangle("roof",P(T(u1,v0),eave),P(T(u1,v1),eave),P(T(um,vm),top))
    B.g.triangle("roof",P(T(u0,v1),eave),P(T(u0,v0),eave),P(T(um,vm),top))

def build():
    pts,_=footprint(GERS); B=Builder(pts)
    H=2.14  # 14ft/2 = 2.13m half-width cab & lower story
    # lower story / tower base: dark clapboard, slightly battered plinth
    lo,lf=vol(B,-H,H,-H,H)
    for seg in lf.values():
        lo.wall(seg[0],seg[1],3.05,"wall",0,0)
        lo.strip(seg[0],seg[1],0,0.35,"accent",0.08)
    # basement door S + small window E (addendum: vertical-board door)
    lo.door(lf["S"][0],lf["S"][1],0.5,w=0.85,h0=0.1,h1=2.15,transom=False)
    lo.rect(lf["E"][0],lf["E"][1],0.5,0.8,1.5,2.35,mullions=1)
    lo.rect(lf["W"][0],lf["W"][1],0.5,0.8,1.5,2.35,mullions=1)
    # catwalk deck 5.7m square + diagonal brackets + white railing
    CW=2.85
    cw,cwf=vol(B,-CW,CW,-CW,CW)
    for seg in cwf.values():
        cw.strip(seg[0],seg[1],2.92,3.10,"accent",0)          # deck edge
        cw.strip(seg[0],seg[1],3.98,4.08,"trim",-0.03)       # top rail (white)
        cw.strip(seg[0],seg[1],3.52,3.59,"trim",-0.03)       # mid rail
        for i in range(7):                                     # balusters/posts
            cw.rect(seg[0],seg[1],(i+0.5)/7,0.055,3.10,4.08,mat="trim",trim=False,mullions=0)
    B.g.quad("accent",P(T(-CW,-CW),3.10),P(T(CW,-CW),3.10),P(T(CW,CW),3.10),P(T(-CW,CW),3.10),
             u=3,v=3,normal=[0,1,0])
    # diagonal brackets under catwalk, 5 per face
    for f in ("N","S","E","W"):
        seg=cwf[f]
        for i in range(5):
            t=(i+0.5)/5
            # bracket as sloped quad from wall (h2.0) to deck edge (h2.95)
            a=[seg[0][0]+(seg[1][0]-seg[0][0])*t, seg[0][1]+(seg[1][1]-seg[0][1])*t]
            # inward point toward center
            inn=[a[0]*0.55,a[1]*0.55]
            B.g.quad("accent",P(inn,1.95),P(a,2.95),P(a,3.08),P(inn,2.10),u=1,v=1)
    # cab: white-framed walls of windows all four elevations
    cab,cf=vol(B,-H,H,-H,H)
    for seg in cf.values():
        cab.wall(seg[0],seg[1],5.75,"trim",3.05,0)            # white framing field
        cab.strip(seg[0],seg[1],5.38,5.75,"trim",0.06)       # frieze under eave
        cab.strip(seg[0],seg[1],3.05,3.32,"trim",0.06)       # sill band
        for i in range(4):                                     # 4 large panes + awning row
            t=(i+0.5)/4
            cab.rect(seg[0],seg[1],t,0.88,4.18,5.32,mullions=0)
            cab.rect(seg[0],seg[1],t,0.88,3.38,4.08,mullions=1)
    # cab door on south face replaces one pane pair visually (plank door+storm)
    cab.door(cf["S"][0],cf["S"][1],0.875,w=0.82,h0=3.10,h1=5.30,transom=False)
    hip(B,-H,H,-H,H,5.75,6.70)                                 # low hip, wide overhang
    # lightning rod / finial stub (lookout typical, photo roof peak)
    c=T(0,0); B.g.cylinder("accent",[c[0],6.55,-c[1]],0.035,0.55,segments=6)
    return B

if __name__=="__main__":
    B=build()
    write_model(REF,"Mount Brown Fire Lookout",GERS,B,
        [0.42,0.36,0.30,1],[0.30,0.27,0.24,1],[0.16,0.20,0.24,1],5.75,6.7,
        "Manual bespoke from S7+addendum+Photo p.1 viewed. 14x14ft cab on 10ft tower (NRHP dims), dark clapboard lower story, white-framed walls of windows all elevations, catwalk 5.7m w/ white railing+diagonal brackets, low hip roof eave 5.75m top 6.7m (Overture floors 6.4m close, flagged). Catwalk extends beyond 4.8m footprint (flagged). No generator, no photo textures.",
        texture="clapboard")
