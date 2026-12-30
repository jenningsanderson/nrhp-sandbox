#!/usr/bin/env python3
"""MANUAL bespoke: Walker House (94000920), ca.1910, Kalispell.
Read S7 + Photos pp.1,3,5,7,9,11 (captions even). Garage p.5 not modeled
(separate rear building, noncontributing count 0/1 house only in form).
Evidence: 1.5-story Prairie cottage, hipped+gabled roof, Japanese-inspired
wide flared eaves, narrow clapboard, wrap-around front porch w/ fluted
square columns + two diamond-pane windows, front bay window, small dormer
in northeast corner, complex plan, concrete basement, central brick
chimney, second-story rear addition w/ wider siding, composition shingles.
Footprint: rotated rectangle 13.4m (SW-NE long edges) x 11.0m. Principal
facade taken as SW long edge (street frontage/photo width; porch wraps SE
short side per p.3) - orientation inferred, captions 'asf E/SE' ambiguous.
Heights kept Overture: eave 4.69m, ridge 6.87m (photo proportion agrees).
Local: u along front SW edge NW->SE, v inward NE. Origin footprint pt2.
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
 {'gersId':'52419611-f881-4bb7-8310-c06684d48a83','version':2,
  'outline':[[-114.311424,48.187258],[-114.311596,48.187224],[-114.311554,48.187129],[-114.311381,48.187163],[-114.311424,48.187258]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000920", "52419611-f881-4bb7-8310-c06684d48a83"
EU = (0.9597, 0.2810); EV = (-0.2810, 0.9597); ORIGIN = (-4.85, -7.13)
EAVE, RIDGE = 4.69, 6.87
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(6.7, 5.5); g = B.g
    # main body inset behind wrap porch (front v<2.1, SE side u>11.5)
    U0, U1, V0, V1 = 0.7, 11.5, 2.1, 9.6
    front, se, rear, nw = S(U0, V0, U1, V0), S(U1, V0, U1, V1), S(U1, V1, U0, V1), S(U0, V1, U0, V0)
    for seg in (front, se, rear, nw):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)   # concrete basement
        B.strip(seg[0], seg[1], 2.95, 3.12, "trim", 0.05)  # Prairie band
    # rear second-story addition (wider siding -> trim-toned mass), NE
    a_front, a_se, a_rear, a_nw = S(2.2, V1, 8.6, V1), S(8.6, V1, 8.6, 11.0), S(8.6, 11.0, 2.2, 11.0), S(2.2, 11.0, 2.2, V1)
    for seg in (a_se, a_rear, a_nw):
        B.wall(seg[0], seg[1], 4.35, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)
    # flared-eave hipped roof: shallow flare band + steeper upper hip, wide overhang
    def hip(u0, u1, v0, v1, eave, top, inset_u, inset_v, flare=0.0):
        if flare:
            hip(u0 - flare, u1 + flare, v0 - flare, v1 + flare, eave - 0.24, eave,
                flare + 0.55, flare + 0.55)
        corners = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
        ridge = [T(u0 + inset_u, (v0 + v1) / 2), T(u1 - inset_u, (v0 + v1) / 2)]
        B.roof_quad("roof", (corners[0], eave), (corners[1], eave), (ridge[1], top), (ridge[0], top))
        B.roof_quad("roof", (corners[2], eave), (corners[3], eave), (ridge[0], top), (ridge[1], top))
        g.triangle("roof", P(corners[1], eave), P(corners[2], eave), P(ridge[1], top))
        g.triangle("roof", P(corners[3], eave), P(corners[0], eave), P(ridge[0], top))
        return ridge
    hip(U0, U1, V0, V1, EAVE, RIDGE, 3.4, 0, flare=0.45)
    # front cross-gable over bay (hipped-and-gabled, p.1/p.3)
    B.roof_quad("roof", (T(2.6, V0 - 0.55), EAVE - 0.2), (T(4.1, V0 - 0.55), 5.95),
                (T(4.1, V0 + 2.8), 6.15), (T(2.6, V0 + 2.8), EAVE + 0.55))
    B.roof_quad("roof", (T(4.1, V0 - 0.55), 5.95), (T(5.6, V0 - 0.55), EAVE - 0.2),
                (T(5.6, V0 + 2.8), EAVE + 0.55), (T(4.1, V0 + 2.8), 6.15))
    g.triangle("wall", P(T(2.6, V0), EAVE), P(T(5.6, V0), EAVE), P(T(4.1, V0), 6.05))
    # addition gable roof, ridge along u, lower
    B.roof_quad("roof", (T(1.9, 9.3), 4.35), (T(8.9, 9.3), 4.35), (T(8.9, 10.3), 5.9), (T(1.9, 10.3), 5.9))
    B.roof_quad("roof", (T(8.9, 11.3), 4.35), (T(1.9, 11.3), 4.35), (T(1.9, 10.3), 5.9), (T(8.9, 10.3), 5.9))
    for u in (2.2, 8.6):
        g.triangle("wall", P(T(u, V1), 4.35), P(T(u, 11.0), 4.35), P(T(u, 10.3), 5.85))
    # small dormer, northeast corner of main roof (rear-SE in local frame)
    d = S(9.7, 8.15, 10.9, 8.15)
    B.wall(d[0], d[1], 5.75, "wall", 4.95, 0)
    B.rect(d[0], d[1], 0.5, 0.62, 5.05, 5.65, mullions=0)
    B.roof_quad("roof", (T(9.55, 7.95), 5.78), (T(11.05, 7.95), 5.78),
                (T(10.3, 9.15), 6.35), (T(10.3, 9.15), 6.35))
    # central brick chimney
    c = T(6.1, 5.9); yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [c[0], 6.65, -c[1]], [0.75, 1.5, 0.75], yaw=yaw)
    g.box("trim", [c[0], 7.42, -c[1]], [0.92, 0.14, 0.92], yaw=yaw)
    # wrap-around porch: front + SE side, low hip roof, square columns, solid rail
    def porch_roof():
        # front slope + SE slope + corner hip triangle
        B.roof_quad("roof", (T(0.15, 0.05), 3.02), (T(13.25, 0.05), 3.02),
                    (T(11.9, 2.35), 3.62), (T(0.55, 2.35), 3.62))
        B.roof_quad("roof", (T(13.25, 0.05), 3.02), (T(13.25, 8.6), 3.02),
                    (T(11.9, 8.6), 3.62), (T(11.9, 2.35), 3.62))
        pass  # no NW return: porch wraps front + SE only (p.3)
    porch_roof()
    pf, pse = S(0.35, 0.25, 13.05, 0.25), S(13.05, 0.25, 13.05, 8.4)
    for seg in (pf, pse):
        B.strip(seg[0], seg[1], 2.78, 3.02, "trim", 0.04)   # porch frieze
        B.strip(seg[0], seg[1], 0.55, 1.25, "wall", 0.03)   # solid railing
        B.strip(seg[0], seg[1], 1.25, 1.34, "trim", 0.07)   # rail cap
    for u in (0.45, 2.9, 5.35, 7.8, 10.25, 12.95):  # fluted square columns
        p = T(u, 0.3); g.box("trim", [p[0], 2.0, -p[1]], [0.24, 2.1, 0.24], yaw=yaw)
        g.box("trim", [p[0], 2.92, -p[1]], [0.36, 0.16, 0.36], yaw=yaw)
    for v in (2.6, 5.0, 7.4, 8.35):
        p = T(13.0, v); g.box("trim", [p[0], 2.0, -p[1]], [0.24, 2.1, 0.24], yaw=yaw)
    # porch deck + entry steps
    for (u0, v0, u1, v1) in [(0.2, 0.05, 13.2, 2.2), (11.4, 2.2, 13.2, 8.55)]:
        cc = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box("trim", [cc[0], 0.27, -cc[1]], [u1 - u0, 0.55, v1 - v0], yaw=yaw)
    B.steps(pf[0], pf[1], 0.62, w=1.9, top=0.55, n=3)
    # front facade behind porch: bay window left, door, diamond-pane windows
    bay = S(3.0, 1.55, 5.2, 1.55)  # projecting bay face
    B.wall(bay[0], bay[1], 3.35, "wall", 0.55, 0)
    for seg in (S(3.0, V0, 3.0, 1.55), S(5.2, 1.55, 5.2, V0)):
        B.wall(seg[0], seg[1], 3.35, "wall", 0.55, 0)
    B.rect(bay[0], bay[1], 0.5, 1.5, 1.25, 2.95, mullions=2)
    B.door(front[0], front[1], (8.1 - U0) / (U1 - U0), w=1.05, h0=0.55, h1=2.8, transom=False)
    for u in (1.7, 6.6, 10.3):
        B.rect(front[0], front[1], (u - U0) / (U1 - U0), 1.0, 1.3, 2.9, mullions=0)
    for u in (6.6, 10.3):  # diamond panes in porch windows (disc seg=4 rotated)
        B.disc(front[0], front[1], (u - U0) / (U1 - U0), 0.55, 2.55, "trim", 0.10, seg=4)
    for u in (2.2, 4.1, 6.2, 8.4, 10.4):  # upper front windows under eave
        B.rect(front[0], front[1], (u - U0) / (U1 - U0), 0.9, 3.45, 4.35, mullions=0)
    # SE side windows (behind porch + upper), NW side, rear
    for v in (3.6, 6.2):
        B.rect(se[0], se[1], (v - V0) / (V1 - V0), 1.0, 1.3, 2.9, mullions=0)
        B.rect(se[0], se[1], (v - V0) / (V1 - V0), 0.9, 3.55, 4.5, mullions=0)
    for v in (3.8, 6.4, 8.6):
        B.rect(nw[0], nw[1], 1 - (v - V0) / (V1 - V0), 1.0, 1.3, 2.9, mullions=0)
    B.rect(nw[0], nw[1], 0.45, 0.9, 3.55, 4.5, mullions=0)
    for u in (1.8, 9.8):
        B.rect(rear[0], rear[1], (U1 - u) / (U1 - U0), 1.0, 1.3, 2.9, mullions=0)
        B.rect(rear[0], rear[1], (U1 - u) / (U1 - U0), 0.9, 3.55, 4.5, mullions=0)
    for u in (3.6, 5.4, 7.2):  # rear addition windows
        B.rect(a_rear[0], a_rear[1], (8.6 - u) / 6.4, 0.95, 1.5, 3.1, mullions=0)
        B.rect(a_rear[0], a_rear[1], (8.6 - u) / 6.4, 0.85, 3.35, 4.15, mullions=0)
    B.door(a_rear[0], a_rear[1], 0.12, w=0.95, h0=0.55, h1=2.7, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Walker House", GERS, B,
                [0.78, 0.76, 0.70, 1], [0.30, 0.28, 0.26, 1], [0.16, 0.20, 0.24, 1],
                EAVE, RIDGE,
                "Manual bespoke from S7+Photos pp.1,3,7,9,11 viewed (garage p.5 "
                "excluded). Prairie 1.5-story, flared-eave hip+gabled roof, wrap "
                "porch w/ square columns + solid rail, front bay, diamond panes, "
                "NE dormer, rear addition, central chimney. Overture eave/ridge "
                "kept. Facade = SW long edge, inferred. No generator, no photo "
                "textures.", texture="clapboard")
