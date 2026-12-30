#!/usr/bin/env python3
"""MANUAL bespoke: Paradise School (100006231), 1910, John & Josephine Kennedy.
NPS Text+Photos PDFs both returned 1,965-byte 'Unknown Asset' placeholder PNG
(not digitized; listed 2021) - sculpted from Historic Montana (MT SHPO sign
program) text + photos viewed: historicmt.org/items/show/3370 facade/side
photo and Paradise Center front photo. Evidence: 'elegant, four-room, brick
school with Italian Renaissance and Craftsman style details', opening 1910;
projecting central entrance with arched window lighting hall/stair; 2-story
red brick, triple windows flanking central bay both floors, 5 narrow windows
per floor on side elevation, low hip roof with wide bracketed eaves, large
white louvered cupola (2 arched louvers/face) with green metal pyramidal
roof over front bay, raised entrance with steps/ramp, stone basement.
FOOTPRINT FLAG (MAJOR): OSM polygon merges school (SW block ~16.4x16.0m)
with later gym/cafeteria (NE block) + corridor, 44x44m bbox. Model is the
1910 school only, SW block; gym not modeled. Front = SE edge (street/hill
frontage, steps in photos), depth NW. Heights by photo proportion: eave
8.3m, hip ridge 10.15m, cupola top 13.25m; manifest area-default 6.5m rejected
(2 tall classroom stories + cupola). Local u=NE along facade, v=NW depth.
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
 {'gersId':'1972054f-5a7d-43b1-83cb-4bd93ca55ba4','version':1,
  'outline':[[-114.7961442,47.3874338],[-114.7963205,47.3873425],[-114.7962767,47.3873037],[-114.7962939,47.3872948],[-114.7962508,47.3872566],[-114.7962232,47.3872709],[-114.7961808,47.3872334],[-114.7960192,47.387317],[-114.7960582,47.3873515],[-114.7959632,47.3874008],[-114.7959408,47.3873809],[-114.7957379,47.387486],[-114.7957892,47.3875314],[-114.7957326,47.3875607],[-114.7958137,47.3876323],[-114.7958734,47.3876014],[-114.7959125,47.3876359],[-114.7961177,47.3875296],[-114.796002,47.3874272],[-114.796087,47.3873832],[-114.7961442,47.3874338]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100006231", "1972054f-5a7d-43b1-83cb-4bd93ca55ba4"
ANG = math.radians(37.2)
EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
UC, VC = -17.5, -2.88  # SW-block centre in footprint (u,v) coords
def T(u, v): return [EU[0]*(UC+u)+EV[0]*(VC+v), EU[1]*(UC+u)+EV[1]*(VC+v)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE, CUPTOP = 8.3, 10.15, 13.25
W2, D2 = 8.2, 8.0  # half width (NE-SW), half depth (NW-SE)

def build():
    pts, b = footprint(GERS)
    corners = [T(-W2,-D2), T(W2,-D2), T(W2,D2), T(-W2,D2)]
    B = Builder(corners); g = B.g
    faces = {"front": S(-W2,-D2,W2,-D2), "ne": S(W2,-D2,W2,D2),
             "rear": S(W2,D2,-W2,D2), "sw": S(-W2,D2,-W2,-D2)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.07)       # stone basement
        B.strip(seg[0], seg[1], 4.35, 4.55, "wall", 0.06)   # floor band
    # central projecting entrance bay (front, SE)
    bay = {"front": S(-2.0,-D2-1.05,2.0,-D2-1.05), "e": S(2.0,-D2-1.05,2.0,-D2),
           "w": S(-2.0,-D2,-2.0,-D2-1.05)}
    for seg in bay.values():
        B.wall(seg[0], seg[1], EAVE+0.25, "wall")
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.07)
    # low hip roof, wide overhang, ridge along facade axis
    eo = [( -W2-0.95,-D2-0.95),(W2+0.95,-D2-0.95),(W2+0.95,D2+0.95),(-W2-0.95,D2+0.95)]
    r0, r1 = (-4.6, 0), (4.6, 0)
    B.roof_quad("roof", (T(*eo[0]),EAVE), (T(*eo[1]),EAVE), (T(*r1),RIDGE), (T(*r0),RIDGE))
    B.roof_quad("roof", (T(*eo[2]),EAVE), (T(*eo[3]),EAVE), (T(*r0),RIDGE), (T(*r1),RIDGE))
    g.triangle("roof", P(T(*eo[1]),EAVE), P(T(*eo[2]),EAVE), P(T(*r1),RIDGE))
    g.triangle("roof", P(T(*eo[3]),EAVE), P(T(*eo[0]),EAVE), P(T(*r0),RIDGE))
    # bracketed eave: fascia strips + exposed bracket blocks all round
    for i in range(4):
        a, bb = T(*eo[i]), T(*eo[(i+1)%4])
        B.strip(a, bb, EAVE-0.38, EAVE, "trim", 0.02)
        seg = [faces["front"], faces["ne"], faces["rear"], faces["sw"]][i]
        n = int(math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]) / 1.15)
        for k in range(n):
            t = (k+0.5)/n
            cx = seg[0][0]+(seg[1][0]-seg[0][0])*t; cy = seg[0][1]+(seg[1][1]-seg[0][1])*t
            nn, _ = B.outward(seg[0], seg[1])
            yaw = math.atan2(-(seg[1][1]-seg[0][1]), seg[1][0]-seg[0][0])
            g.box("trim", [cx+nn[0]*0.42, EAVE-0.55, -(cy+nn[1]*0.42)], [0.22,0.42,0.95], yaw=yaw)
    f = faces["front"]
    def at(u): return (u+W2)/(2*W2)
    # front triple windows flanking bay, both floors (photos)
    for u in (-5.2, 5.2):
        B.rect(f[0], f[1], at(u), 3.0, 1.7, 4.05, mullions=2)
        B.rect(f[0], f[1], at(u), 3.0, 5.0, 7.35, mullions=2)
    # bay: arched stair window above, double door + transom below, steps
    bf = bay["front"]
    B.arch(bf[0], bf[1], 0.5, 1.9, 5.0, 7.6)
    B.door(bf[0], bf[1], 0.5, w=1.7, h0=1.05, h1=3.25, double=True, transom=True)
    B.steps(bf[0], bf[1], 0.5, w=2.6, top=1.05, n=5)
    for seg in (bay["e"], bay["w"]):  # narrow bay side lights
        B.rect(seg[0], seg[1], 0.5, 0.45, 5.2, 7.2, mullions=0)
    for u in (-2.0, 2.0):
        B.rect(bf[0], bf[1], (u+2.0)/4.0, 0.34, 0.9, EAVE+0.1, mat="trim", trim=False, mullions=0)
    # concrete access ramp along front, east of steps (photos; railing omitted)
    ra, rb = T(1.6,-D2-2.5), T(7.6,-D2-2.5)
    g.quad("trim", P(ra,1.0), P(rb,0.12), P(T(7.6,-D2-1.15),0.12), P(T(1.6,-D2-1.15),1.0), normal=[0,1,0])
    B.wall(ra, rb, 1.0, "trim", 0, 0)
    # NE side: 5 narrow windows per floor (photo); SW side inferred 4
    ne = faces["ne"]
    for v in (-5.6,-2.8,0,2.8,5.6):
        t = (v+D2)/(2*D2)
        B.rect(ne[0], ne[1], t, 0.95, 1.7, 4.05, mullions=0)
        B.rect(ne[0], ne[1], t, 0.95, 5.0, 7.35, mullions=0)
    sw = faces["sw"]
    for v in (-4.8,-1.6,1.6,4.8):
        t = 1-(v+D2)/(2*D2)
        B.rect(sw[0], sw[1], t, 0.95, 1.7, 4.05, mullions=0)
        B.rect(sw[0], sw[1], t, 0.95, 5.0, 7.35, mullions=0)
    # rear (inferred): triple windows + central door
    r = faces["rear"]
    for u in (-5.2, 5.2):
        B.rect(r[0], r[1], 1-at(u), 3.0, 1.7, 4.05, mullions=2)
        B.rect(r[0], r[1], 1-at(u), 3.0, 5.0, 7.35, mullions=2)
    B.door(r[0], r[1], 0.5, w=1.2, h0=0.9, h1=3.1, transom=False)
    B.steps(r[0], r[1], 0.5, w=1.8, top=0.9, n=4)
    # white louvered cupola over front bay: square drum, 2 arched louvers/face,
    # bracketed eave slab, green pyramidal roof
    cu, cv, cw = 0.0, -4.6, 2.3
    cfaces = [S(cu-cw,cv-cw,cu+cw,cv-cw), S(cu+cw,cv-cw,cu+cw,cv+cw),
              S(cu+cw,cv+cw,cu-cw,cv+cw), S(cu-cw,cv+cw,cu-cw,cv-cw)]
    for seg in cfaces:
        B.wall(seg[0], seg[1], 11.85, "trim", 9.35, 0)
        for t in (0.30, 0.70):
            B.arch(seg[0], seg[1], t, 0.85, 9.95, 11.55, mat="accent")
            for hh in (10.3, 10.65, 11.0):  # louver slats
                B.poly(seg[0], seg[1], t, 0.8, [(-.5,hh),(.5,hh),(.5,hh+0.09),(-.5,hh+0.09)], "trim", 0.095)
    eo2 = [(cu-cw-0.55,cv-cw-0.55),(cu+cw+0.55,cv-cw-0.55),(cu+cw+0.55,cv+cw+0.55),(cu-cw-0.55,cv+cw+0.55)]
    for i in range(4):
        B.strip(T(*eo2[i]), T(*eo2[(i+1)%4]), 11.85, 12.2, "trim", 0.02)
        g.triangle("roof", P(T(*eo2[i]),12.2), P(T(*eo2[(i+1)%4]),12.2), P(T(cu,cv),CUPTOP))
    # small brick chimney on rear slope
    c = T(-5.5, 3.5); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 9.9, -c[1]], [0.75, 1.6, 0.75], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Paradise School", GERS, B,
      [0.62,0.36,0.27,1], [0.35,0.52,0.45,1], [0.16,0.20,0.24,1], EAVE, CUPTOP,
      "Manual bespoke; NPS Text/Photos PDFs are 'Unknown Asset' placeholders (not digitized) - from Historic Montana text+photos viewed. 1910 four-room brick school, central projecting bay w/ arched stair window, triple windows, bracketed hip eaves, white louvered cupola w/ green pyramidal roof 13.25m, eave 8.3m by photo proportion (manifest 6.5m rejected). OSM footprint merges school SW block with later gym/cafeteria NE block - school only modeled, major mismatch flagged. No generator, no photo textures.",
      texture="brick")
