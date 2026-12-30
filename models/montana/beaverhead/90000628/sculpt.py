#!/usr/bin/env python3
"""MANUAL bespoke: Oregon Short Line Passenger Depot (90000628), Dillon, 1910.
Read S7 + Photos pp.1,3,5,11,13,15 (captions even; 7,9 interiors).
Evidence: 'two-story brick building with gently sloped hipped roof with
widely overhanging eaves'; 'two-story, intersecting, gable-roofed section
projects approximately 6' to both the east and west to mark the primary
entrances'; flared eaves 'supported by decorative wooden brackets'; 'green
asbestos shingles'; gabled dormers 'removed during the 1970s' (NOT modeled -
1989 photos show none); 'stretcher courses of red brick with corner quoining
in cast concrete', 'cast concrete banding at window sill and lintel levels',
'molded concrete brackets supporting the two projecting square bay windows
of the east elevation'; 16-over-one windows, upper 20/25-light, transoms;
waiting rooms 'about 30 feet in length' N+S of ticket office; tracks ~52ft
west, S. Montana St east. Photos: SE street elevation central gable w/ 3
upper windows + attic window + sign plaque, square bays; south baggage/
freight end lower w/ freight doors; NW track elevation similar central gable.
FOOTPRINT: rotated rectangle 42.7x13.0m, long axis NW-SE, plain rectangle -
central 6ft projections and square bays are NOT in polygon; sculpted per
text/photo protruding beyond footprint (flagged). Local u=NE along depot,
v=SE to street. Centre section offset north (u=+6) for long south baggage end.
Heights: eave 4.9m, hip ridge 7.6m, central gable 9.6m by photo proportion.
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
 {'gersId':'f570699e-3634-44aa-9e79-0cce358bb1e1','version':1,
  'outline':[[-112.6388233,45.2168618],[-112.63895,45.2169385],[-112.6392963,45.2166535],[-112.6391688,45.2165768],[-112.6388233,45.2168618]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000628", "f570699e-3634-44aa-9e79-0cce358bb1e1"
EU = (0.653, 0.757); EV = (0.757, -0.653)   # u NE, v SE
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V, EAVE, RIDGE, CU = -21.3, 21.3, 6.5, 4.9, 7.6, 6.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"se": S(U0, V, U1, V), "nw": S(U1, -V, U0, -V),
             "ne": S(U1, V, U1, -V), "sw": S(U0, -V, U0, V)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.07)          # concrete foundation
        B.strip(seg[0], seg[1], 1.02, 1.18, "trim", 0.06)      # sill banding
        B.strip(seg[0], seg[1], 3.62, 3.80, "trim", 0.06)      # lintel banding
    # cast-concrete corner quoins: alternating blocks at 4 corners
    for u, v in [(U0, V), (U0, -V), (U1, V), (U1, -V)]:
        for i in range(7):
            c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
            g.box("trim", [c[0], 0.65+i*0.62, -c[1]], [0.62, 0.44, 0.62], yaw=yaw)
    # main gently sloped hip roof, widely overhanging (custom, rotated plan)
    ov, ou = V+1.25, 1.1
    r0, r1 = U0+7.5, U1-7.5
    B.roof_quad("roof", (T(U0-ou, ov), EAVE), (T(U1+ou, ov), EAVE), (T(r1, 0), RIDGE), (T(r0, 0), RIDGE))
    B.roof_quad("roof", (T(U1+ou, -ov), EAVE), (T(U0-ou, -ov), EAVE), (T(r0, 0), RIDGE), (T(r1, 0), RIDGE))
    g.triangle("roof", P(T(U1+ou, ov), EAVE), P(T(U1+ou, -ov), EAVE), P(T(r1, 0), RIDGE))
    g.triangle("roof", P(T(U0-ou, -ov), EAVE), P(T(U0-ou, ov), EAVE), P(T(r0, 0), RIDGE))
    # knee braces / brackets under SE + NW eaves
    for side in (1, -1):
        for i in range(15):
            u = U0+2+i*2.75
            if abs(u-CU) < 5.2: continue
            c = T(u, side*(V+0.55)); yaw = math.atan2(-EU[1], EU[0])
            g.box("trim", [c[0], EAVE-0.45, -c[1]], [0.16, 0.95, 1.15], yaw=yaw)
    # central intersecting gable section projecting 6ft SE + NW
    c0, c1, cv = CU-4.6, CU+4.6, V+1.83
    for seg in [S(c0, cv, c1, cv), S(c1, -cv, c0, -cv), S(c1, cv, c1, -cv), S(c0, -cv, c0, cv)]:
        B.wall(seg[0], seg[1], 6.9, "wall", 0, 0)
        B.strip(seg[0], seg[1], 3.62, 3.80, "trim", 0.06)
    # its gable roof: ridge along v, flared eaves, gable faces SE/NW
    B.roof_quad("roof", (T(c1+0.9, cv+0.7), 6.55), (T(c1+0.9, -(cv+0.7)), 6.55),
                (T(CU, -(cv+0.7)), 9.6), (T(CU, cv+0.7), 9.6))
    B.roof_quad("roof", (T(c0-0.9, -(cv+0.7)), 6.55), (T(c0-0.9, cv+0.7), 6.55),
                (T(CU, cv+0.7), 9.6), (T(CU, -(cv+0.7)), 9.6))
    for sgn in (1, -1):
        g.triangle("wall", P(T(c0, sgn*cv), 6.9), P(T(c1, sgn*cv), 6.9), P(T(CU, sgn*cv), 9.45))
        # decorative brackets under flared gable eaves
        for du in (-4.2, -2.1, 0, 2.1, 4.2):
            c = T(CU+du, sgn*(cv+0.35)); yaw = math.atan2(-EU[1], EU[0])
            g.box("trim", [c[0], 6.25, -c[1]], [0.16, 0.8, 0.8], yaw=yaw)
    # central faces SE + NW: entrance, transom, upper 3 windows, attic, sign (SE)
    for name, seg in [("se", S(c0, cv, c1, cv)), ("nw", S(c1, -cv, c0, -cv))]:
        B.door(seg[0], seg[1], 0.5, w=1.9, h0=0.12, h1=3.15, double=True, transom=True)
        for t in (0.20, 0.80):
            B.rect(seg[0], seg[1], t, 1.25, 1.25, 3.55, mullions=3)
        for t in (0.22, 0.5, 0.78):
            B.rect(seg[0], seg[1], t, 1.35, 4.55, 6.55, mullions=3)   # 20/25-light upper
        B.rect(seg[0], seg[1], 0.5, 1.15, 7.55, 8.25, mullions=3)     # attic window
        if name == "se":
            B.rect(seg[0], seg[1], 0.5, 2.6, 3.95, 4.4, mat="trim", trim=False, mullions=0)  # sign plaque, no lettering
    # square bay windows SE (two, text) on molded concrete brackets
    se = faces["se"]
    def at(u): return (u-U0)/(U1-U0)
    for bu in (CU-9.5, CU+9.5):
        seg = S(bu-1.7, V+0.95, bu+1.7, V+0.95)
        for s in [seg, S(bu+1.7, V+0.95, bu+1.7, V), S(bu-1.7, V, bu-1.7, V+0.95)]:
            B.wall(s[0], s[1], 3.85, "wall", 0.85, 0)
        B.roof_quad("roof", (T(bu-1.95, V+1.2), 3.95), (T(bu+1.95, V+1.2), 3.95),
                    (T(bu+1.95, V-0.2), 4.45), (T(bu-1.95, V-0.2), 4.45))
        B.rect(seg[0], seg[1], 0.5, 1.7, 1.25, 3.55, mullions=0)      # large central
        for t in (0.14, 0.86): B.rect(seg[0], seg[1], t, 0.75, 1.25, 3.55, mullions=2)
        for du in (-1.3, 0, 1.3):
            c = T(bu+du, V+0.45); yaw = math.atan2(-EU[1], EU[0])
            g.box("trim", [c[0], 0.55, -c[1]], [0.3, 0.7, 0.9], yaw=yaw)
    # waiting-room 16/1 windows SE + NW, baggage high windows + freight doors S end
    nw = faces["nw"]
    def atnw(u): return (U1-u)/(U1-U0)
    for u in (CU-13.5, CU-5.8, CU+5.8, CU+13.5):
        if abs(u-(CU-9.5)) > 2.5 and abs(u-(CU+9.5)) > 2.5:
            B.rect(se[0], se[1], at(u), 1.35, 1.25, 3.55, mullions=3)
        B.rect(nw[0], nw[1], atnw(u), 1.35, 1.25, 3.55, mullions=3)
    for u in (-19.5, -16.5, -10.5):
        B.rect(se[0], se[1], at(u), 1.25, 2.0, 3.6, mullions=3)       # high baggage
        B.rect(nw[0], nw[1], atnw(u), 1.25, 2.0, 3.6, mullions=3)
    for seg, fn in [(se, at), (nw, atnw)]:
        B.door(seg[0], seg[1], fn(-13.5), w=2.6, h0=0.12, h1=3.3, double=True, transom=True)  # freight
        B.door(seg[0], seg[1], fn(-6.5), w=1.15, h0=0.12, h1=3.0, transom=True)
    # end elevations NE + SW
    for seg in (faces["ne"], faces["sw"]):
        for t in (0.3, 0.7): B.rect(seg[0], seg[1], t, 1.25, 1.25, 3.55, mullions=3)
    B.door(faces["sw"][0], faces["sw"][1], 0.5, w=1.2, h0=0.12, h1=3.0, transom=False)
    # chimney on central roof (photos)
    c = T(CU-2.5, -2.0); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 8.6, -c[1]], [0.75, 2.2, 0.75], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Oregon Short Line Passenger Depot", GERS, B,
      [0.58,0.27,0.20,1],[0.22,0.34,0.26,1],[0.20,0.26,0.32,1], EAVE, 9.6,
      "Manual bespoke from S7 + Photos pp.1,3,5,11,13,15 viewed. Red-brick Arts&Crafts depot 42.7x13m rotated NW-SE, gently sloped hip green shingles widely overhanging eaves + knee braces, central intersecting gable projecting 6ft SE/NW (not in footprint, flagged) w/ entrances/upper+attic windows/sign plaque, cast-concrete quoins+banding, two square SE bays on concrete brackets, 16/1 windows, south baggage/freight end, dormers removed 1970s not modeled. Eave 4.9m total 9.6m. No generator, no photo textures.",
      texture="brick")
