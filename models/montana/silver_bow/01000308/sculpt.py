#!/usr/bin/env python3
"""MANUAL bespoke: Matt's Place Drive-In (01000308), Butte, 1930-50.
Read S7 + Photos pp.1,3,5,7,9,11,13,15,17,23 (captions 2,4,6,8,10,12,14).
Evidence: 2-story vernacular/Craftsman, irregular plan, intersecting gable
roofs (steep E-W main gable, N+S wings), asphalt shingles, exposed rafters/
knee brackets at gable ends, 1st story stucco, 2nd shingle/synthetic siding,
concrete foundation+water table east, east facade 3 bays (central large
fixed window w/ ribbon lights, menu board, picture window in east gable,
south bay flush via 1-story shed extension, north bay recessed w/ large
window + three 4/1 ribbon windows), north main entrance in recessed wall
beside north wing + menu + SANDWICHES sign (board only, no lettering),
south two doors + gabled overdoor + menu, west enclosed stair, utility box,
glass-block window; six-pointed star sign on board above east ridge.
Footprint: Overture cross plan rotated 44deg fits text: main block
u -5.87..5.98/v -5.53..1.75 + north wing u -2.96..2.66/v 1.75..7.78
(u=NE 'east', v=NW 'north'). Garage south is non-contributing, not in
footprint, not modeled. Heights: eave 5.4m, main ridge 8.0m, star 10.3m
(photo proportion; manifest total 6.97 area-default too low for sign/ridge).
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
 {'gersId':'3b83f317-b691-433e-996b-201cbf5e5225','version':1,
  'outline':[[-112.5384421,45.9898353],[-112.5384695,45.9898168],[-112.5384039,45.9897698],[-112.538294,45.989844],[-112.5383597,45.9898909],[-112.5383897,45.9898707],[-112.5384443,45.9899097],[-112.5384967,45.9898744],[-112.5384421,45.9898353]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "01000308", "3b83f317-b691-433e-996b-201cbf5e5225"
EU = (0.719, 0.695); EV = (-0.695, 0.719)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
EAVE = 5.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # wall blocks: main (upper part v -2.9..1.75 full height; SE shed ground),
    # south-west block, north wing. Faces listed as (a,b) in uv.
    def face(u0,v0,u1,v1,h,mat="wall",h0=0.0):
        B.wall(T(u0,v0), T(u1,v1), h, mat, h0)
        return (T(u0,v0), T(u1,v1))
    # main block perimeter (full footprint outline, eave height)
    outline = [(-5.87,-5.53),(5.98,-5.53),(5.98,1.75),(2.66,1.75),(2.66,7.78),
               (-2.96,7.78),(-2.96,1.75),(-5.87,1.75)]
    segs = []
    for i in range(len(outline)):
        a, c = outline[i], outline[(i+1)%len(outline)]
        segs.append(face(a[0],a[1],c[0],c[1],EAVE))
        # stucco first story overlay + concrete base
        B.strip(T(a[0],a[1]), T(c[0],c[1]), 0.35, 2.95, "trim", 0.05)
        B.strip(T(a[0],a[1]), T(c[0],c[1]), 0, 0.2, "accent", 0.07)
    # SE shed extension: lower roof over u 0.6..5.98, v -5.53..-2.9, upper wall set back
    B.roof_quad("roof", (T(0.6,-5.85),3.15), (T(6.3,-5.85),3.15), (T(6.3,-2.9),3.75), (T(0.6,-2.9),3.75))
    face(0.6,-2.9,5.98,-2.9,EAVE,"wall",2.95)  # upper south wall of main block (inset)
    # roofs: main E-W gable (ridge v=-0.57), north wing N-S gable (ridge u=-0.15),
    # south-west N-S gable (ridge u=-2.7). Overhangs, exposed rafter tails implied.
    def gable_uv(u0,u1,v0,v1,ridge_axis,ridge_pos,top):
        if ridge_axis == "u":  # ridge along u at v=ridge_pos
            B.roof_quad("roof",(T(u0-0.35,v0-0.35),EAVE),(T(u1+0.35,v0-0.35),EAVE),
                        (T(u1+0.35,ridge_pos),top),(T(u0-0.35,ridge_pos),top))
            B.roof_quad("roof",(T(u1+0.35,v1+0.35),EAVE),(T(u0-0.35,v1+0.35),EAVE),
                        (T(u0-0.35,ridge_pos),top),(T(u1+0.35,ridge_pos),top))
            for u in (u0, u1):
                g.triangle("wall", P(T(u,v0),EAVE), P(T(u,v1),EAVE), P(T(u,ridge_pos),top))
        else:
            B.roof_quad("roof",(T(u1+0.35,v0-0.35),EAVE),(T(u1+0.35,v1+0.35),EAVE),
                        (T(ridge_pos,v1+0.35),top),(T(ridge_pos,v0-0.35),top))
            B.roof_quad("roof",(T(u0-0.35,v1+0.35),EAVE),(T(u0-0.35,v0-0.35),EAVE),
                        (T(ridge_pos,v0-0.35),top),(T(ridge_pos,v1+0.35),top))
            for v in (v0, v1):
                g.triangle("wall", P(T(u0,v),EAVE), P(T(u1,v),EAVE), P(T(ridge_pos,v),top))
    gable_uv(-5.87,5.98,-2.9,1.75,"u",-0.57,8.0)      # main, steep east end
    gable_uv(-2.96,2.66,1.75,7.78,"v",-0.15,7.4)      # north wing
    gable_uv(-5.87,0.6,-5.53,1.75,"v",-2.7,7.2)       # south-west wing
    # knee brackets under east + north gable eaves
    for v in (-2.7, 1.55):
        c = T(6.05, v); g.box("trim",[c[0],5.05,-c[1]],[0.5,0.7,0.14],yaw=math.atan2(-EU[1],EU[0]))
    for u in (-2.75, 2.45):
        c = T(u, 7.85); g.box("trim",[c[0],5.05,-c[1]],[0.14,0.7,0.5],yaw=math.atan2(-EU[1],EU[0]))
    east = segs[1]    # u=5.98, v -5.53..1.75
    def te(v): return (v+5.53)/7.28
    # east central: large fixed window, menu board, smaller window, gable picture window
    B.rect(east[0],east[1],te(0.35),2.7,1.0,2.55,mullions=2)
    B.rect(east[0],east[1],te(-1.75),1.5,1.15,2.3,mat="trim",trim=False,mullions=1)  # menu board
    B.rect(east[0],east[1],te(-4.15),1.7,1.0,2.4,mullions=0)                        # south shed bay
    B.rect(east[0],east[1],te(-0.57),2.5,5.75,7.05,mullions=1)                      # picture window
    # perpendicular sign board south of picture window (no lettering)
    c = T(6.55,-2.95); g.box("trim",[c[0],4.35,-c[1]],[1.15,0.95,0.1],yaw=math.atan2(-EU[1],EU[0]))
    # north bay recessed: east face of north wing
    nb = segs[3]      # u=2.66, v 1.75..7.78
    def tnb(v): return (v-1.75)/6.03
    B.rect(nb[0],nb[1],tnb(4.8),2.6,1.0,2.55,mullions=1)
    for v in (3.9,4.8,5.7):
        B.rect(nb[0],nb[1],tnb(v),0.75,3.55,5.0,mullions=0)   # 4/1 ribbon windows
    # north recessed wall beside wing: main entrance + menu + sign board
    nr = segs[2]      # v=1.75, u 5.98..2.66
    def tnr(u): return (5.98-u)/3.32
    B.door(nr[0],nr[1],tnr(4.1),w=1.05,h0=0.1,h1=2.35,transom=True)
    B.rect(nr[0],nr[1],tnr(3.15),0.95,1.1,2.25,mat="trim",trim=False,mullions=0)
    B.rect(nr[0],nr[1],tnr(3.6),1.9,2.75,3.15,mat="accent",trim=False,mullions=0)  # curved sign board
    # north end: triple windows both floors
    ne = segs[4]      # v=7.78, u 2.66..-2.96
    def tne(u): return (2.66-u)/5.62
    for u in (-1.15,-0.15,0.85):
        B.rect(ne[0],ne[1],tne(u),0.8,3.55,5.0,mullions=0)
        B.rect(ne[0],ne[1],tne(u),0.85,1.0,2.5,mullions=0)
    # south elevation: shed window east, two doors west, overdoor, menu, picture window
    south = segs[0]   # v=-5.53, u -5.87..5.98
    def ts(u): return (u+5.87)/11.85
    B.rect(south[0],south[1],ts(3.4),1.6,1.05,2.45,mullions=0)
    B.door(south[0],south[1],ts(-0.6),w=1.0,h0=0.1,h1=2.3,transom=False)
    B.door(south[0],south[1],ts(-3.6),w=1.0,h0=0.1,h1=2.3,transom=False)
    B.rect(south[0],south[1],ts(-1.9),1.1,1.05,2.2,mat="trim",trim=False,mullions=0)  # menu
    B.rect(south[0],south[1],ts(-2.7),1.9,3.7,5.05,mullions=1)                       # picture, gable
    # gabled overdoor over west south door
    B.roof_quad("roof",(T(-4.45,-6.25),2.75),(T(-3.6,-6.25),3.3),(T(-3.6,-5.5),3.3),(T(-4.45,-5.5),2.75))
    B.roof_quad("roof",(T(-3.6,-6.25),3.3),(T(-2.75,-6.25),2.75),(T(-2.75,-5.5),2.75),(T(-3.6,-5.5),3.3))
    for u in (-4.3,-2.9):
        c=T(u,-5.95); g.box("trim",[c[0],2.45,-c[1]],[0.12,0.6,0.12])
    # west: enclosed stair protrusion, door, windows, utility box, glass block
    west = segs[7]    # u=-5.87, v 1.75..-5.53
    def tw(v): return (1.75-v)/7.28
    B.rect(west[0],west[1],tw(0.4),1.15,3.5,5.0,mullions=0)
    B.rect(west[0],west[1],tw(-1.6),1.3,1.0,2.45,mullions=0)
    B.door(west[0],west[1],tw(-3.4),w=1.0,h0=0.1,h1=2.3,transom=False)
    c=T(-6.35,-2.6); g.box("wall",[c[0],1.7,-c[1]],[0.95,3.4,1.7],yaw=math.atan2(-EU[1],EU[0]))  # stair box
    c=T(-6.2,0.9); g.box("trim",[c[0],0.85,-c[1]],[0.65,1.7,1.5],yaw=math.atan2(-EU[1],EU[0]))   # utility box
    nww = segs[6]     # u=-2.96, v 7.78..1.75
    def tnw(v): return (7.78-v)/6.03
    B.rect(nww[0],nww[1],tnw(5.6),1.15,3.6,4.95,mullions=2)   # glass-block window
    B.rect(nww[0],nww[1],tnw(5.6),1.7,0.95,2.5,mullions=1)
    B.rect(nww[0],nww[1],tnw(2.9),1.1,3.6,5.0,mullions=0)
    # roof vents (six pipes in text; three modeled + large round vent east ridge)
    for u,v,h in [(5.2,-0.57,8.55),(0.5,0.9,7.3),(-2.7,-3.5,7.0)]:
        c=T(u,v); g.cylinder("accent",[c[0],h-0.4,-c[1]],0.13,0.6,segments=8)
    # star sign: board + six-pointed star above east ridge, no lettering
    c=T(4.55,-0.57); yaw=math.atan2(-EU[1],EU[0])
    g.box("trim",[c[0],8.55,-c[1]],[2.3,0.62,0.14],yaw=-2.34)
    for du in (-0.55,0.55):
        cc=T(4.55+du,-0.57); g.box("accent",[cc[0],7.95,-cc[1]],[0.1,0.85,0.1],yaw=yaw)
    star=[]
    for i in range(12):
        r=0.62 if i%2==0 else 0.29; a=math.pi/2+i*math.pi/6
        star.append((r*math.cos(a),9.72+r*math.sin(a)))
    cen=T(4.55,-0.57)
    pts3=[]
    for dv,h in star:
        p=T(4.62,-0.57+dv); pts3.append([p[0],h,-p[1]])
    cc=[sum(p[i] for p in pts3)/len(pts3) for i in range(3)]
    for i in range(len(pts3)):
        g.triangle("accent",cc,pts3[i],pts3[(i+1)%len(pts3)])
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Matt's Place Drive-In", GERS, B,
      [0.81,0.75,0.63,1], [0.30,0.27,0.25,1], [0.15,0.19,0.24,1], EAVE, 10.34,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15,17,23 viewed. Intersecting gables, stucco 1st/shingle 2nd, east 3-bay facade, recessed north entrance, menu/sign boards without lettering, six-pointed star sign to 10.34m, eave 5.4m/main ridge 8.0m by photo proportion. Cross-plan footprint fits; non-contributing garage not modeled. No generator, no photo textures.",
      texture="clapboard")
