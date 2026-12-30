#!/usr/bin/env python3
"""MANUAL bespoke: Rainbow Conoco (94000866), Shelby, 1936 + 1941 bay.
Read Section 7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: SW corner Main/Third, faces Main (NE); English-cottage domestic
station; off-white glazed brick, dark green asphalt shingle steep gable
roof, orange-red natural brick trim; office at SE with centrally positioned
plate-glass door flanked by two almost-square fixed windows, identical
window on SE gable (photo p.3), chimney on office ridge; two perpendicular
gabled service bays NW of office projecting toward street, slit louver
vents near each gable peak, dark sign bands (no lettering modeled) over
large bay openings; rear (SW) office wall: two smaller four-pane windows +
ladies' wood door (photo p.5). 1975 flat-roof metal addition (29x35 ft,
photo p.9) adjoins NW bay, reads as separate building: NOT modeled.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon (16.3x23.1 m bbox, 233 m2)
merges historic station with the 1975 metal addition and NE protrusions.
In front-axis coords (u NW, v SW) the historic station is the SE rectangle
u -9.6..4.6 x v 1.6..8.2 (14.2x6.6 m); the 12.0x10.6 m NE block is the
metal addition/merged mass. Model is the 14.2 m historic station on that
SE rectangle, bay gables projecting 0.9 m NE of the office front.
Heights: eave 3.4 m, gable peaks 6.9 m by photo proportion (door ~2.4 m);
manifest total 6.91 m retained, ML height 4.17 m is neither eave nor peak.
Local: u SE(-) -> NW(+), v front NE(0) -> rear SW(+).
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
 {'gersId':'5c2e25ea-6b7e-4549-8bb6-476175f4de04','version':2,
  'outline':[[-111.85977,48.506319],[-111.859747,48.506349],[-111.859892,48.506397],[-111.859957,48.506311],[-111.859911,48.506296],[-111.859949,48.506245],[-111.859776,48.506188],[-111.859736,48.506241],[-111.859783,48.506256],[-111.859743,48.50631],[-111.85977,48.506319]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000866", "5c2e25ea-6b7e-4549-8bb6-476175f4de04"
EU = (-0.896, 0.444)    # NW along Main St frontage
EV = (-0.444, -0.896)   # SW, inward from front
ORIGIN = (1.52, -2.57)  # footprint u=-2.5, v=1.63 (historic front line)

def T(u, v):
    return [ORIGIN[0] + u * EU[0] + v * EV[0],
            ORIGIN[1] + u * EU[1] + v * EV[1]]

def S(u0, v0, u1, v1):
    return T(u0, v0), T(u1, v1)

EAVE, PEAK = 3.4, 6.9
U0, U1, VD = -7.1, 7.1, 6.58          # SE end, NW end, rear wall
OFF_U1 = -2.6                          # office / first bay division
BAY_C = [-0.2, 4.65]                   # service bay centres

def build():
    pts, _b = footprint(GERS)
    corners = [T(U0, 0), T(U1, 0), T(U1, VD), T(U0, VD)]
    B = Builder(corners)
    g = B.g

    def wall(u0, v0, u1, v1, h=EAVE, h0=0.0, mat="wall", off=0.0):
        a, b = S(u0, v0, u1, v1)
        B.wall(a, b, h, mat, h0, off)
        return a, b

    def win(seg, t, w, h0, h1, mullions=1):
        """Orange-red brick frame (accent), dark-green glass (roof mat)."""
        a, b = seg
        B.poly(a, b, t, w + 0.34, [(-.5, h0 - .17), (.5, h0 - .17),
               (.5, h1 + .17), (-.5, h1 + .17)], "accent", 0.055)
        B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)],
               "roof", 0.08)
        n, L = B.outward(a, b)
        for k in range(mullions):
            tt = t + (k - (mullions - 1) / 2) * (w / max(mullions, 1)) / L
            B.poly(a, b, tt, 0.07, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)],
                   "accent", 0.095)
        B.poly(a, b, t, w, [(-.5, (h0 + h1) / 2 - .035), (.5, (h0 + h1) / 2 - .035),
               (.5, (h0 + h1) / 2 + .035), (-.5, (h0 + h1) / 2 + .035)],
               "accent", 0.095)

    def slit(seg, t, hc):
        """Louver slit vent near gable peak (photos pp.1,3,7)."""
        a, b = seg
        B.poly(a, b, t, 0.34, [(-.5, hc - .45), (.5, hc - .45),
               (.5, hc + .45), (-.5, hc + .45)], "accent", 0.06)
        for i in range(3):
            hh = hc - 0.28 + i * 0.28
            B.poly(a, b, t, 0.26, [(-.5, hh), (.5, hh), (.5, hh + .1),
                   (-.5, hh + .1)], "trim", 0.085)

    # ---- walls: office front recessed 0.9 m behind bay fronts ----
    office_front = wall(U0, 0.9, OFF_U1, 0.9, h=3.3)
    bay_fronts = [wall(OFF_U1, 0, 2.2, 0), wall(2.2, 0, U1, 0)]
    rear = wall(U1, VD, U0, VD)
    se_end = wall(U0, VD, U0, 0.9)          # SE gable end wall
    nw_end = wall(U1, 0, U1, VD)            # NW end, against 1975 addition
    wall(OFF_U1, 0.9, OFF_U1, 0)            # office/bay front step
    # concrete foundation strip
    for seg in [office_front, rear, se_end] + bay_fronts:
        B.strip(seg[0], seg[1], 0, 0.28, "trim", 0.05)

    # ---- office roof: ridge along u, steep slopes NE + SW ----
    ridge_v, off_peak = 3.74, 6.7
    B.roof_quad("roof", (T(U0 - 0.25, 0.62), 3.3), (T(-2.55, 0.62), 3.3),
                (T(-2.55, ridge_v), off_peak), (T(U0 - 0.25, ridge_v), off_peak))
    B.roof_quad("roof", (T(-2.55, VD + 0.28), 3.3), (T(U0 - 0.25, VD + 0.28), 3.3),
                (T(U0 - 0.25, ridge_v), off_peak), (T(-2.55, ridge_v), off_peak))
    # SE office gable triangle (glazed brick) + slit vent
    g.triangle("wall", P(T(U0, 0.9), 3.3), P(T(U0, VD), 3.3),
               P(T(U0, ridge_v), off_peak))
    slit(se_end, 0.5, 5.55)

    # ---- service bay roofs: perpendicular gables facing NE ----
    for c in BAY_C:
        hw = 2.42
        B.roof_quad("roof", (T(c - hw - 0.04, -0.28), EAVE),
                    (T(c - hw - 0.04, VD + 0.25), EAVE),
                    (T(c, VD + 0.25), PEAK), (T(c, -0.28), PEAK))
        B.roof_quad("roof", (T(c + hw + 0.04, VD + 0.25), EAVE),
                    (T(c + hw + 0.04, -0.28), EAVE),
                    (T(c, -0.28), PEAK), (T(c, VD + 0.25), PEAK))
        # front + rear gable triangles
        g.triangle("wall", P(T(c - hw, 0), EAVE), P(T(c + hw, 0), EAVE),
                   P(T(c, 0), PEAK))
        g.triangle("wall", P(T(c + hw, VD), EAVE), P(T(c - hw, VD), EAVE),
                   P(T(c, VD), PEAK))
    for seg, c in zip(bay_fronts, BAY_C):
        slit(seg, 0.5, 5.75)
        # dark sign band over bay opening, no lettering
        a, b = seg
        B.poly(a, b, 0.5, 3.7, [(-.5, 3.02), (.5, 3.02), (.5, 3.42),
               (-.5, 3.42)], "accent", 0.07)
        B.poly(a, b, 0.5, 3.7, [(-.5, 2.98), (.5, 2.98), (.5, 3.03),
               (-.5, 3.03)], "trim", 0.085)
        # large bay opening, dark interior
        B.poly(a, b, 0.5, 3.5, [(-.5, 0.05), (.5, 0.05), (.5, 3.0),
               (-.5, 3.0)], "roof", 0.06)
    # SE bay: glazed double doors inset in opening (photos pp.1,7)
    a, b = bay_fronts[0]
    for dt in (-0.13, 0.13):
        B.poly(a, b, 0.5 + dt, 1.15, [(-.5, 0.1), (.5, 0.1), (.5, 2.35),
               (-.5, 2.35)], "trim", 0.085)
        B.poly(a, b, 0.5 + dt, 0.9, [(-.5, 0.95), (.5, 0.95), (.5, 2.1),
               (-.5, 2.1)], "roof", 0.1)
    # NW bay: overhead-door horizontal lines
    a, b = bay_fronts[1]
    for hh in (0.75, 1.5, 2.25):
        B.poly(a, b, 0.5, 3.5, [(-.5, hh), (.5, hh), (.5, hh + .07),
               (-.5, hh + .07)], "trim", 0.085)

    # ---- office front: central plate-glass door, square windows flanking ----
    def at(u, u0, u1):
        return (u - u0) / (u1 - u0)
    win(office_front, at(-6.3, U0, OFF_U1), 1.1, 1.15, 2.4, mullions=0)
    win(office_front, at(-3.4, U0, OFF_U1), 1.1, 1.15, 2.4, mullions=0)
    a, b = office_front
    t = at(-4.85, U0, OFF_U1)
    B.poly(a, b, t, 1.34, [(-.5, 0.05), (.5, 0.05), (.5, 2.62), (-.5, 2.62)],
           "accent", 0.055)
    B.poly(a, b, t, 1.1, [(-.5, 0.08), (.5, 0.08), (.5, 2.5), (-.5, 2.5)],
           "roof", 0.08)
    B.poly(a, b, t, 0.08, [(-.5, 0.08), (.5, 0.08), (.5, 2.5), (-.5, 2.5)],
           "accent", 0.095)
    # SE gable large square window (photo p.3)
    win(se_end, 0.5, 1.5, 1.0, 2.5, mullions=0)
    # rear SW: two four-pane windows + ladies' door near SE (photo p.5)
    # rear seg runs NW->SE, so t measured from NW end
    win(rear, at(-3.35, U1, U0), 0.85, 1.25, 2.45, mullions=1)
    win(rear, at(-4.9, U1, U0), 0.85, 1.25, 2.45, mullions=1)
    a, b = rear
    t = at(-6.35, U1, U0)
    B.poly(a, b, t, 1.1, [(-.5, 0.05), (.5, 0.05), (.5, 2.3), (-.5, 2.3)],
           "accent", 0.055)
    B.poly(a, b, t, 0.9, [(-.5, 0.08), (.5, 0.08), (.5, 2.18), (-.5, 2.18)],
           "trim", 0.08)
    # bay rear small windows; NW end plain small window
    for c in BAY_C:
        win(rear, at(c, U1, U0), 0.9, 1.5, 2.5, mullions=1)
    win(nw_end, 0.5, 0.9, 1.5, 2.5, mullions=1)

    # ---- chimney on office ridge near bay division (photos pp.1,3,5) ----
    c = T(-3.3, ridge_v)
    yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 6.9, -c[1]], [0.62, 1.9, 0.62], yaw=yaw)
    g.box("accent", [c[0], 7.82, -c[1]], [0.78, 0.16, 0.78], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Rainbow Conoco", GERS, B,
                [0.96, 0.93, 0.87, 1], [0.13, 0.28, 0.20, 1],
                [0.68, 0.27, 0.16, 1], EAVE, 7.9,
                "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. "
                "Off-white glazed brick, dark green steep gable roofs, "
                "orange-red brick trim, office SE with square windows + "
                "central door + chimney, two perpendicular gabled service "
                "bays with slit vents and sign bands (no lettering). "
                "1975 metal addition excluded. Footprint merges addition/"
                "NE block - model on SE 14.2x6.6m historic rectangle "
                "(major mismatch flagged). Eave 3.4m peak 6.9m photo "
                "proportion. No generator, no photo textures.",
                texture="brick")
