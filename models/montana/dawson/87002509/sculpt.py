#!/usr/bin/env python3
"""MANUAL bespoke: McCone Residence (87002509), 218 W. Towne, Glendive, ca.1900.
Read inventory text + Photos pp.1,3 (captions 2,4).
Evidence: small L-shaped one-story residence, intersecting gable roof, rear
flat-roof addition, enclosed front porch in L, clapboard siding with end
boards, concrete foundation, asphalt shingle roof, interior brick chimney,
extending boxed eaves with raking cornice and frieze board, wood double-hung
windows; front window paired sash with upper lights; front porch flat roof,
screen windows, flared clapboard apron, wood stoop with steel railing, flower
box. Gable-front and wing type. SE-corner room addition 1903-05, porch
extended full front length 1905-10. Concrete-block garage at rear (1962) is
separate, not modeled.
Photo p.1 looking northeast: SW front - paired window left (gable-front wing),
entry door+steps centre-left in L recess, enclosed screened porch centre-right
with flared apron, wing front wall right. Photo p.3 looking southeast: NW side
wall with single window, gable-front end with paired window, intersecting
roofs, porch/entry at right behind tree.
FOOTPRINT: Microsoft ML hexagon 11.85m SW front edge, ~9.5m deep, notch on NE
(rear) side. Principal facade = SW edge (W. Towne frontage; p.1 looking NE).
Model in local frame u=NW->SE along front, v=NE inward, filling ML outline
approx.; L recess is filled by enclosed porch as in photo, so solid outline
is not a mismatch, but ML edges are approximate (flagged minor).
Heights by photo: eave 3.1m, ridge 5.3m (manifest area-default 5.0/6.79
rejected for 1-story cottage)."""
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
 {'gersId':'fccbebf2-8615-4353-94e0-4824c1eb16e3','version':4,
  'outline':[[-104.714842,47.106428],[-104.714721,47.10636],[-104.714641,47.106427],[-104.714685,47.106451],[-104.714701,47.106438],[-104.714778,47.106481],[-104.714842,47.106428]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87002509", "fccbebf2-8615-4353-94e0-4824c1eb16e3"
EU = (0.774, -0.634); EV = (0.634, 0.774); ORIGIN = (-7.5, 0.71)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 3.1, 5.3
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(u0,u1,v0,v1,h0,h1,mat="wall"):
        for seg in [S(u0,v0,u1,v0),S(u1,v0,u1,v1),S(u1,v1,u0,v1),S(u0,v1,u0,v0)]:
            B.wall(seg[0],seg[1],h1,mat,h0,0)
        a,bb,c,d=T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)
        g.quad(mat,P(a,h1),P(bb,h1),P(c,h1),P(d,h1),u=2,v=2,normal=[0,1,0])
    def gable_uv(u0,u1,v0,v1,eave,top,axis,over=0.35):
        if axis=="v":  # ridge along v, gable front at v0
            ru=(u0+u1)/2
            B.roof_quad("roof",(T(u0-over,v0-over),eave),(T(u0-over,v1+over),eave),(T(ru,v1+over),top),(T(ru,v0-over),top))
            B.roof_quad("roof",(T(u1+over,v1+over),eave),(T(u1+over,v0-over),eave),(T(ru,v0-over),top),(T(ru,v1+over),top))
            for v in (v0,v1): g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(ru,v),top))
        else:          # ridge along u
            rv=(v0+v1)/2
            B.roof_quad("roof",(T(u0-over,v0-over),eave),(T(u1+over,v0-over),eave),(T(u1+over,rv),top),(T(u0-over,rv),top))
            B.roof_quad("roof",(T(u1+over,v1+over),eave),(T(u0-over,v1+over),eave),(T(u0-over,rv),top),(T(u1+over,rv),top))
            for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,rv),top))
    def trim_face(seg):
        B.strip(seg[0],seg[1],0,0.45,"trim",0.06)          # concrete foundation
        B.strip(seg[0],seg[1],2.82,EAVE,"trim",0.14)       # frieze / boxed eave
    # gable-front wing NW: u0-4.0, v0-7.6
    box_uv(0,4.0,0,7.6,0,EAVE)
    gable_uv(0,4.0,0,7.6,EAVE,RIDGE,"v")
    # side wing SE: u4.0-11.85, front wall recessed v=1.7, depth to v=8.2
    box_uv(4.0,11.85,1.7,8.2,0,EAVE)
    gable_uv(4.0,11.85,1.7,8.2,EAVE,5.3,"u")
    # rear flat-roof addition NE
    box_uv(6.0,11.4,8.2,9.3,0,2.7)
    B.roof_quad("roof",(T(5.85,8.1),2.78),(T(11.55,8.1),2.78),(T(11.55,9.45),2.78),(T(5.85,9.45),2.78))
    # enclosed front porch in L: u5.0-9.6, v0-1.7, flat roof
    box_uv(5.0,9.6,0,1.7,0,2.62)
    B.roof_quad("roof",(T(4.85,-0.18),2.72),(T(9.75,-0.18),2.72),(T(9.75,1.85),2.72),(T(4.85,1.85),2.72))
    front_gable=S(0,0,4.0,0); front_wing=S(9.6,1.7,11.85,1.7)
    porch_front=S(5.0,0,9.6,0); entry_wall=S(4.0,1.7,5.0,1.7)
    nw_side=S(0,7.6,0,0); se_side=S(11.85,1.7,11.85,8.2); rear=S(11.85,8.2,4.0,8.2)
    for seg in (front_gable,front_wing,nw_side,se_side,rear): trim_face(seg)
    # corner/end boards
    for seg,t in [(front_gable,0.02),(front_gable,0.98),(se_side,0.03),(nw_side,0.97)]:
        B.rect(seg[0],seg[1],t,0.22,0.45,2.82,mat="trim",trim=False,mullions=0)
    # front paired sash window (p.1 left, p.3) with upper lights
    B.rect(front_gable[0],front_gable[1],0.5,1.7,1.0,2.45,mullions=1)
    B.rect(front_gable[0],front_gable[1],0.5,1.7,2.02,2.1,mat="trim",trim=False,mullions=0)
    B.disc(front_gable[0],front_gable[1],0.5,0.42,3.85,"accent",0.08,ring=True)  # gable vent
    # entry in L recess: door, stoop steps, steel railing posts
    B.door(entry_wall[0],entry_wall[1],0.5,w=1.0,h0=0.35,h1=2.45,transom=False)
    B.steps(entry_wall[0],entry_wall[1],0.5,w=1.4,top=0.35,n=3)
    # enclosed porch: screen window band, flared apron, flower box
    for t in (0.18,0.5,0.82):
        B.rect(porch_front[0],porch_front[1],t,1.25,1.15,2.35,mullions=1)
    # flared apron: sloped quad below screens
    B.roof_quad("wall",(T(5.0,-0.22),0.55),(T(9.6,-0.22),0.55),(T(9.6,0),1.08),(T(5.0,0),1.08))
    B.strip(porch_front[0],porch_front[1],0,0.5,"wall",0.16)
    fb=S(6.2,-0.28,8.4,-0.28); B.wall(fb[0],fb[1],1.02,"trim",0.78,0)  # flower box front
    porch_side=S(9.6,0,9.6,1.7)
    B.rect(porch_side[0],porch_side[1],0.5,1.0,1.15,2.35,mullions=0)
    # wing front window right of porch (p.1)
    B.rect(front_wing[0],front_wing[1],0.5,1.0,1.0,2.45,mullions=0)
    # NW side (p.3): single tall window + small rear window
    B.rect(nw_side[0],nw_side[1],0.45,0.95,1.0,2.45,mullions=0)
    B.rect(nw_side[0],nw_side[1],0.82,0.8,1.2,2.3,mullions=0)
    # SE side + rear windows (inferred regular, labeled in review)
    for t in (0.3,0.68): B.rect(se_side[0],se_side[1],t,0.95,1.0,2.45,mullions=0)
    for t in (0.25,0.6): B.rect(rear[0],rear[1],t,0.95,1.0,2.45,mullions=0)
    B.door(rear[0],rear[1],0.85,w=0.95,h0=0.2,h1=2.3,transom=False)
    # interior brick chimney near intersecting ridge
    c=T(6.4,4.9); yaw=math.atan2(-EU[1],EU[0])
    g.box("roof",[c[0],5.15,-c[1]],[0.6,1.5,0.6],yaw=yaw)
    g.box("trim",[c[0],5.92,-c[1]],[0.76,0.14,0.76],yaw=yaw)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"McCone Residence",GERS,B,
        [0.88,0.86,0.80,1],[0.38,0.36,0.34,1],[0.16,0.20,0.24,1],EAVE,6.0,
        "Manual bespoke from inventory text + Photos pp.1,3 viewed. 1-story clapboard "
        "gable-front-and-wing, intersecting gables, enclosed screened front porch in L with "
        "flared apron/flower box, paired front sash, boxed eaves/frieze, concrete foundation, "
        "rear flat addition, brick chimney. Eave 3.1m ridge 5.3m chimney 6.0m by photo "
        "(area-default 5.0/6.79 rejected). ML footprint approx. flagged. No generator, no photo textures.",
        texture="clapboard")
