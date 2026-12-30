#!/usr/bin/env python3
"""MANUAL bespoke: Garage and Fire Station (86002063), 1934, Fort Peck,
Swiss Chalet, Johnson Drake & Piper.
Read S7 + Photos pp.1,3 (captions 2,4: looking NW; looking NE).
Evidence: 1-story L-shaped plan, gable roof, wood frame, horizontal wood
siding, composition roof, originally brown/gray stain, trim blue/green/
red/maroon, minor timber bracketing. Photo p.1 (looking NW): dark siding,
long wing receding NE w/ 2 large light sectional vehicle doors on SE
facade + pedestrian door/windows between, cross wing at SW w/ gable
facing SE, 1 large vehicle door, small windows, blank sign board on
gable, low-pitch wide-eaved roofs, metal chimney at junction.
Photo p.3 (looking NE): gable end w/ large door under bracketed shed
canopy, louver vent in gable, 2 tall multi-light windows beside door,
long SE facade receding w/ further vehicle doors.
FOOTPRINT FLAG (MAJOR): Overture polygon 42x50m bbox, 8 pts - merged/
yard-scale, not the L building outline. Model is evidence L form centred
on footprint centroid, long axis NE-SW per photo captions (principal
facades SE); dimensions from vehicle-door scale (doors ~3.4m wide):
long wing 30x9m, cross wing 17x9m, eave 3.7m, ridge 5.4m. ML height
4.76m is between eave/ridge, not used directly.
Local: u NE, v NW. Long wing u-15..15 v-4.5..4.5; cross wing at SW end
u-15..-6, v-4.5..12.5 (extends NW), gable facing SE (v=-4.5 face).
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
 {'gersId':'0198280f-f2a3-4efb-a95b-89309f06980f','version':2,
  'outline':[[-106.4481105,48.0081682],[-106.4479745,48.0083427],[-106.4481705,48.0084111],[-106.4484006,48.0081158],[-106.4479478,48.0079579],[-106.447834,48.0081041],[-106.4479146,48.0081322],[-106.4479344,48.0081068],[-106.4481105,48.0081682]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002063", "0198280f-f2a3-4efb-a95b-89309f06980f"
ANG = math.radians(45); EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 3.7, 5.4
def gable_roof(B, u0, u1, v0, v1, axis):
    g = B.g; ov = 0.85  # wide Swiss-chalet eaves
    if axis == "u":  # ridge along u, gables at u ends
        vm = (v0+v1)/2
        B.roof_quad("roof", (T(u0-ov,v0-ov),EAVE), (T(u1+ov,v0-ov),EAVE), (T(u1+ov,vm),RIDGE), (T(u0-ov,vm),RIDGE))
        B.roof_quad("roof", (T(u1+ov,v1+ov),EAVE), (T(u0-ov,v1+ov),EAVE), (T(u0-ov,vm),RIDGE), (T(u1+ov,vm),RIDGE))
        for u in (u0, u1):
            g.triangle("wall", P(T(u,v0),EAVE), P(T(u,v1),EAVE), P(T(u,vm),RIDGE))
    else:  # ridge along v, gables at v ends
        um = (u0+u1)/2
        B.roof_quad("roof", (T(u1+ov,v0-ov),EAVE), (T(u1+ov,v1+ov),EAVE), (T(um,v1+ov),RIDGE), (T(um,v0-ov),RIDGE))
        B.roof_quad("roof", (T(u0-ov,v1+ov),EAVE), (T(u0-ov,v0-ov),EAVE), (T(um,v0-ov),RIDGE), (T(um,v1+ov),RIDGE))
        for v in (v0, v1):
            g.triangle("wall", P(T(u0,v),EAVE), P(T(u1,v),EAVE), P(T(um,v),RIDGE))
def vehicle_door(B, face, t, w=3.4):
    B.poly(face[0], face[1], t, w+0.24, [(-0.5,0.02),(0.5,0.02),(0.5,3.25),(-0.5,3.25)], "accent", 0.055)
    B.poly(face[0], face[1], t, w, [(-0.5,0.05),(0.5,0.05),(0.5,3.18),(-0.5,3.18)], "trim", 0.075)
    # glazed row + panel divisions
    B.poly(face[0], face[1], t, w-0.2, [(-0.5,1.55),(0.5,1.55),(0.5,2.05),(-0.5,2.05)], "accent", 0.09)
    n, L = B.outward(face[0], face[1])
    for du in (-w/4, 0, w/4):
        B.poly(face[0], face[1], t+du/L, 0.07, [(-0.5,0.05),(0.5,0.05),(0.5,3.18),(-0.5,3.18)], "accent", 0.09)
    for h in (0.8, 2.45):
        B.poly(face[0], face[1], t, w, [(-0.5,h),(0.5,h),(0.5,h+0.06),(-0.5,h+0.06)], "accent", 0.09)
def brackets(B, face, count):
    n, L = B.outward(face[0], face[1])
    for i in range(count):
        B.poly(face[0], face[1], (i+0.5)/count, 0.16, [(-0.5,3.05),(0.5,3.05),(0.5,3.68),(-0.5,3.68)], "accent", 0.30)
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(-3, 1.5); g = B.g  # outward ref = building centre, not merged-footprint centroid
    # walls: long wing + cross wing (union outline, inner corner at (-6,4.5)... L outline)
    outline = [(-15,-4.5),(15,-4.5),(15,4.5),(-6,4.5),(-6,12.5),(-15,12.5)]
    for i in range(len(outline)):
        a, bb = outline[i], outline[(i+1)%len(outline)]
        B.wall(T(*a), T(*bb), EAVE, "wall")
        B.strip(T(*a), T(*bb), 0, 0.3, "accent", 0.04)
    gable_roof(B, -15, 15, -4.5, 4.5, "u")
    gable_roof(B, -15, -6, -4.5, 12.5, "v")
    se = S(-15,-4.5,15,-4.5)          # principal long facade SE
    def atu(u): return (u+15)/30
    # cross-wing gable door at SW portion of SE face + sign board above
    vehicle_door(B, se, atu(-10.5))
    B.poly(se[0], se[1], atu(-13.6), 1.9, [(-0.5,2.55),(0.5,2.55),(0.5,3.15),(-0.5,3.15)], "trim", 0.10)  # blank sign, no lettering
    B.rect(se[0], se[1], atu(-13.2), 0.85, 1.15, 2.5, mullions=0)
    B.rect(se[0], se[1], atu(-7.6), 0.85, 1.15, 2.5, mullions=0)
    # bracketed shed canopy over gable vehicle door (photo p.3)
    yaw = math.atan2(-EU[1], EU[0])
    cc = T(-10.5, -5.25); g.box("roof", [cc[0], 3.42, -cc[1]], [4.6, 0.1, 1.6], yaw=yaw)
    # long wing: 2 vehicle doors, pedestrian door + windows between (p.1)
    vehicle_door(B, se, atu(1.5)); vehicle_door(B, se, atu(11.5))
    B.door(se[0], se[1], atu(-3.4), w=1.0, h0=0.1, h1=2.4, transom=True)
    B.rect(se[0], se[1], atu(-5.2), 0.8, 1.5, 2.6, mullions=0)
    B.rect(se[0], se[1], atu(6.2), 1.15, 1.05, 2.65, mullions=1)
    B.rect(se[0], se[1], atu(14.2), 0.75, 1.5, 2.6, mullions=0)
    brackets(B, se, 16)
    # NE gable end: tall windows + louver vent
    ne = S(15,-4.5,15,4.5)
    B.rect(ne[0], ne[1], 0.30, 1.15, 1.0, 2.65, mullions=1)
    B.rect(ne[0], ne[1], 0.70, 1.15, 1.0, 2.65, mullions=1)
    for h in (4.35, 4.6, 4.85):
        B.poly(ne[0], ne[1], 0.5, 0.55, [(-0.5,h),(0.5,h),(0.5,h+0.13),(-0.5,h+0.13)], "accent", 0.08)
    # NW long facade (rear): windows + door, plainer
    nw = S(15,4.5,-6,4.5)
    for t in (0.18, 0.42, 0.66, 0.88):
        B.rect(nw[0], nw[1], t, 1.1, 1.15, 2.6, mullions=1)
    B.door(nw[0], nw[1], 0.55, w=1.0, h0=0.1, h1=2.4, transom=False)
    brackets(B, nw, 12)
    # cross wing NE side (inner L) + NW gable + SW side
    inner = S(-6,4.5,-6,12.5)
    B.rect(inner[0], inner[1], 0.35, 1.1, 1.15, 2.6, mullions=1)
    B.door(inner[0], inner[1], 0.72, w=1.0, h0=0.1, h1=2.4, transom=False)
    nwg = S(-6,12.5,-15,12.5)
    vehicle_door(B, nwg, 0.5, w=3.0)
    B.rect(nwg[0], nwg[1], 0.16, 0.9, 1.3, 2.6, mullions=0)
    sw = S(-15,12.5,-15,-4.5)
    for t in (0.25, 0.5, 0.75):
        B.rect(sw[0], sw[1], t, 1.1, 1.15, 2.6, mullions=1)
    # metal chimney at junction (p.1 tall stack)
    cc = T(-4.5, 1.5); B.column(cc[0], cc[1], 4.2, 7.6, r=0.32, mat="accent")
    g.cylinder("accent", [cc[0], 7.55, -cc[1]], 0.42, 0.22, segments=12)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Garage and Fire Station", GERS, B,
      [0.34,0.28,0.23,1],[0.38,0.36,0.34,1],[0.16,0.15,0.14,1], EAVE, 7.77,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Swiss Chalet L-plan, dark horizontal siding, low wide-eaved gable roofs eave 3.7m ridge 5.4m, 3+ sectional vehicle doors, timber brackets, metal chimney, blank sign board. Footprint 42x50m merged/yard polygon flagged major; evidence form centred on centroid. No generator, no photo textures.",
      texture="clapboard")
