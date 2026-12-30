#!/usr/bin/env python3
"""MANUAL bespoke: A. J. Dean House (80002415), Kalispell, 1895 carriage-house
center section moved 1928, Tudor-revival conversion.
Read Section 7 + Photos pp.1,7 (east facade, Woodland Ave; captions pp.2,8),
p.3/5 are Conrad Mansion/barn neighbours, NOT modeled. Photo p.1: large round
turret with steep conical shingle roof at left (south) of east facade, stone
entry far left, steep half-timbered gable centre, quatrefoil panels under
upper windows, roof slope descending right (north) toward attached garage
(tree-obscured, car/driveway at right). Text: stucco+boards quasi-half-timber,
second story projects ~18in on east, east 4 continuous 12-light casements
ground + 4 upper, turret 3 casements/floor (6-light upper, taller 8-light
ground, basement light), ashlar stone entry shed roof, semicircular door
opening plank door strap hinges + 3-over-3 semicircular light, tall ashlar
chimney between house and garage, garage hip roof, double plank garage doors
rounded corners 3x 4-light windows each, south facade entry vestibule roof
continues main slope + narrow 6-light + 12-light casement + 3 leaded
diamond-pane stair sash + 2 basement windows, west facade mirrors east
(half-timber, quatrefoils, identical windows, 4 basement windows), north
door behind garage + 6-light upper + garage 3x 9-light sash.
FOOTPRINT/IDENTITY FLAG: match confidence LOW/provisional in manifest.
Polygon 18.3x8.9 m, long axis NNW-SSE: interpreted as entry+turret (SSE) +
11 m gable-front house + attached garage (NNW) in one rectangle; garage
split/position inferred from text+photo, not surveyed. Principal facade =
east long side (Woodland Ave frontage + photo), ridge ENE-WSW across depth.
Heights: eave 6.1 m (2 stories), gable peak 12.7 m by photo triangle
proportion (Overture total 12.95 corroborates), turret cone top 10.6 m.
Local: u SSE(-)->NNW(+) along 105.9 deg, v WSW(-)->ENE(+) front.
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
 {'gersId':'e0ee7971-4b1d-4447-85dc-b9da76bcd3b4','version':2,
  'outline':[[-114.3035523,48.1977561],[-114.3034846,48.1975964],[-114.3033697,48.1976179],[-114.3034374,48.1977776],[-114.3035523,48.1977561]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002415", "e0ee7971-4b1d-4447-85dc-b9da76bcd3b4"
A = math.radians(105.9)
EU = (math.cos(A), math.sin(A)); EV = (math.cos(A-math.pi/2), math.sin(A-math.pi/2))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, PEAK = 6.1, 12.7
HU0, HU1, HV = -7.5, 3.5, 4.45      # house block; ridge u=-2.0
RIDGE_U = -2.0

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(RIDGE_U, 0)
    # house walls: east/west gable walls (rect to eave + triangle), N/S eave walls
    east, west = S(HU0,HV,HU1,HV), S(HU1,-HV,HU0,-HV)
    south, north = S(HU0,-HV,HU0,HV), S(HU1,HV,HU1,-HV)
    for seg in (east, west, south, north):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "roof", 0.06)          # concrete foundation
        B.strip(seg[0], seg[1], 3.05, 3.22, "accent", 0.05)     # floor band / timber line
    for v, seg in ((HV, east), (-HV, west)):                    # gable triangles
        g.triangle("wall", P(T(HU0,v),EAVE), P(T(HU1,v),EAVE), P(T(RIDGE_U,v),PEAK))
    # steep roof slopes descending to south/north eaves, overhang
    for u_eave in (HU0-0.35, HU1+0.35):
        g.quad("roof", P(T(u_eave,-HV-0.3),EAVE-0.15), P(T(u_eave,HV+0.3),EAVE-0.15),
               P(T(RIDGE_U,HV+0.3),PEAK), P(T(RIDGE_U,-HV-0.3),PEAK), u=3, v=3)
    # half-timber on east/west gables: verticals, rails, X-brace hints (accent)
    for seg in (east, west):
        L = HU1-HU0
        for u in (-6.2,-4.4,-2.0,0.4,2.2):
            top = PEAK - abs(u-RIDGE_U)/(L/2)*(PEAK-EAVE) - 0.15
            B.rect(seg[0], seg[1], (u-HU0)/L if seg is east else (HU1-u)/L,
                   0.20, EAVE, top, mat="accent", trim=False, mullions=0)
        for hh in (EAVE+0.1, 8.6, 10.8):
            wfrac = 1 - (hh-EAVE)/(PEAK-EAVE)
            B.rect(seg[0], seg[1], 0.5, L*wfrac, hh, hh+0.20, mat="accent", trim=False, mullions=0)
        for uc in (-4.4, 0.4):
            for sgn in (-1, 1):
                t0 = (uc-HU0)/L if seg is east else (HU1-uc)/L
                B.poly(seg[0], seg[1], t0, 1.7,
                       [(-0.5, EAVE+0.25 if sgn>0 else 8.35), (-0.38, EAVE+0.25 if sgn>0 else 8.35),
                        (0.5, 8.35 if sgn>0 else EAVE+0.25), (0.38, 8.35 if sgn>0 else EAVE+0.25)],
                       "accent", 0.06)
        # finial at peak
    for v in (HV, -HV):
        c = T(RIDGE_U, v); g.cylinder("accent", [c[0], PEAK, -c[1]], 0.05, 0.55, segments=8)
    # east + west fenestration: 4 ground casements, 4 upper, quatrefoils, basement
    for seg, flip in ((east, False), (west, True)):
        L = HU1-HU0
        for u in (-5.6,-3.4,-1.2,1.2):
            t = (HU1-u)/L if flip else (u-HU0)/L
            B.rect(seg[0], seg[1], t, 1.55, 1.15, 2.85, mullions=3)     # 12-light band
            B.rect(seg[0], seg[1], t, 1.35, 4.05, 5.75, mullions=3)
            # quatrefoil panel below upper window
            B.rect(seg[0], seg[1], t, 0.85, 3.28, 3.95, mat="trim", trim=False, mullions=0)
            B.disc(seg[0], seg[1], t, 0.62, 3.62, mat="accent", seg=12)
            B.rect(seg[0], seg[1], t, 1.25, 0.18, 0.72, mullions=2)     # basement
        # upper windows inside gable (photo: pair centre)
        for u in (-2.9,-1.1):
            t = (HU1-u)/L if flip else (u-HU0)/L
            B.rect(seg[0], seg[1], t, 1.05, 6.55, 8.15, mullions=2)
    # second-story projection strip east (18 in)
    B.strip(east[0], east[1], 3.22, EAVE, "wall", 0.0)
    # ---- turret at SE of east facade (u=-7.0, v=3.9), conical roof
    tc = T(-7.0, 3.9)
    g.cylinder("wall", [tc[0], 0, -tc[1]], 1.72, 6.35, segments=20)
    g.cylinder("roof", [tc[0], 0, -tc[1]], 1.80, 0.55, segments=20)    # foundation ring
    g.cone("roof", [tc[0], 6.35, -tc[1]], 2.02, 4.25, segments=20)
    g.cylinder("accent", [tc[0], 10.55, -tc[1]], 0.06, 0.45, segments=8)  # finial ball stem
    B.c = tc
    for ang_deg, (h0, h1) in [(15,(1.15,3.05)), (55,(1.15,3.05)), (95,(1.15,3.05))]:
        # casements facing ENE/SE/S around turret (local v/u directions)
        th = math.radians(ang_deg)
        dirv = (math.cos(th)*EV[0]+math.sin(th)*EU[0], math.cos(th)*EV[1]+math.sin(th)*EU[1])
        c = [tc[0]+dirv[0]*1.72, tc[1]+dirv[1]*1.72]
        perp = [-dirv[1], dirv[0]]
        seg = ([c[0]-perp[0]*0.4, c[1]-perp[1]*0.4], [c[0]+perp[0]*0.4, c[1]+perp[1]*0.4])
        B.rect(seg[0], seg[1], 0.5, 0.62, h0, h1, mullions=1)           # 8-light ground
        B.rect(seg[0], seg[1], 0.5, 0.58, 4.15, 5.75, mullions=1)       # 6-light upper
    B.c = T(RIDGE_U, 0)
    # ---- ashlar stone entry south of turret, shed roof, arched plank door
    B.c = T(-8.35, 3.6)
    entry = {"e": S(-9.15,4.95,-7.55,4.95), "s": S(-9.15,2.6,-9.15,4.95),
             "w": S(-7.55,4.95,-7.55,2.6)}
    for seg in entry.values():
        B.wall(seg[0], seg[1], 3.15, "trim", 0, 0)                      # ashlar (light stone)
        B.strip(seg[0], seg[1], 0, 0.4, "roof", 0.05)
    g.quad("roof", P(T(-9.3,2.45),3.75), P(T(-7.4,2.45),3.75),
           P(T(-7.4,5.15),3.05), P(T(-9.3,5.15),3.05), u=2, v=1)        # shed roof
    seg = entry["e"]
    B.arch(seg[0], seg[1], 0.5, 1.05, 0.12, 2.45, mat="accent")         # semicircular door
    B.disc(seg[0], seg[1], 0.5, 0.62, 2.72, mat="accent", ring=True)    # 3-over-3 light
    B.steps(seg[0], seg[1], 0.5, w=1.5, top=0.36, n=2)
    B.c = T(RIDGE_U, 0)
    # south facade: narrow 6-light, 12-light casement, diamond stair sash, basement
    seg = south   # v -HV -> +HV
    def ts(v): return (v+HV)/(2*HV)
    B.rect(seg[0], seg[1], ts(2.6), 0.55, 1.3, 2.9, mullions=1)
    B.rect(seg[0], seg[1], ts(0.4), 1.45, 1.15, 2.85, mullions=3)
    for i, v in enumerate((-1.6,-2.6,-3.6)):                            # stair sash rising west
        B.rect(seg[0], seg[1], ts(v), 0.72, 2.2+i*0.85, 3.6+i*0.85, mullions=1)
    for v in (1.8,-0.8):
        B.rect(seg[0], seg[1], ts(v), 1.0, 0.18, 0.72, mullions=1)
    # ---- attached garage NNW: hip roof, double plank doors east, sash north
    B.c = T(6.4, 0)
    gar = {"e": S(3.9,HV,9.0,HV), "n": S(9.0,HV,9.0,-HV), "w": S(9.0,-HV,3.9,-HV)}
    for seg in gar.values():
        B.wall(seg[0], seg[1], 3.05, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.45, "roof", 0.06)
    # hip roof over garage rectangle (bespoke quads in local frame)
    gu0, gu1, gv, gh, gt = 3.7, 9.2, HV+0.25, 3.05, 5.35
    # hip: ridge along u; east slope faces Woodland Ave, west slope to rear,
    # triangular hips at south (house) and north ends
    g.quad("roof", P(T(gu0,gv),gh), P(T(gu1,gv),gh), P(T(7.6,0),gt), P(T(5.6,0),gt), u=3, v=2)
    g.quad("roof", P(T(gu1,-gv),gh), P(T(gu0,-gv),gh), P(T(5.6,0),gt), P(T(7.6,0),gt), u=3, v=2)
    g.triangle("roof", P(T(gu1,gv),gh), P(T(gu1,-gv),gh), P(T(7.6,0),gt))
    g.triangle("roof", P(T(gu0,-gv),gh), P(T(gu0,gv),gh), P(T(5.6,0),gt))
    seg = gar["e"]
    for u in (5.35, 7.55):                                              # double plank doors
        t = (u-3.9)/(9.0-3.9)
        B.rect(seg[0], seg[1], t, 2.05, 0.08, 2.72, mat="accent", trim=True, mullions=1)
        for dv in (-0.55, 0, 0.55):
            B.rect(seg[0], seg[1], t+dv/5.1, 0.42, 1.95, 2.45, mullions=1)
    seg = gar["n"]
    for v in (2.4, 0, -2.4):                                            # 3x 9-light sash
        B.rect(seg[0], seg[1], (HV-v)/(2*HV), 1.15, 1.25, 2.55, mullions=2)
    # north house door behind garage + upper 6-light (on house north wall, west part)
    B.c = T(RIDGE_U, 0)
    seg = north   # v +HV -> -HV
    B.door(seg[0], seg[1], (HV+3.4)/(2*HV), w=0.95, h0=0.1, h1=2.3, transom=False)
    B.rect(seg[0], seg[1], (HV+3.4)/(2*HV), 0.72, 4.2, 5.7, mullions=1)
    B.rect(seg[0], seg[1], (HV-1.5)/(2*HV), 1.2, 1.2, 2.8, mullions=2)
    # tall ashlar chimney between house and garage
    cc = T(3.75, 1.6)
    g.box("trim", [cc[0], 5.3, -cc[1]], [0.82, 10.6, 0.82], yaw=math.atan2(-EU[1], EU[0]))
    g.box("roof", [cc[0], 10.68, -cc[1]], [1.02, 0.18, 1.02], yaw=math.atan2(-EU[1], EU[0]))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Dean, A. J., House", GERS, B,
        [0.90,0.84,0.71,1], [0.34,0.28,0.24,1], [0.24,0.17,0.12,1], EAVE, PEAK,
        "Manual bespoke from Section 7 + Photos pp.1,7 east facade viewed (p.3/5 Conrad neighbours not modeled). Steep half-timbered gable front (peak 12.7m by photo proportion, Overture total 12.95 corroborates; eave 6.1m), round turret conical roof SE, ashlar stone entry arched plank door, quatrefoil panels, 4+4 casement bands E/W, diamond stair sash south, attached garage NNW hip roof double plank doors, tall ashlar chimney. IDENTITY/FOOTPRINT FLAG: manifest match low/provisional; 18.3x8.9m polygon split entry/house/garage inferred. No generator, no photo textures.",
        texture="stucco")
