#!/usr/bin/env python3
"""MANUAL bespoke: Ruth, Harold and Marion, House (07000578), 1956, Everett Terrell.
Read S7 + nomination photos pp.22-24 (embedded in Text PDF; separate Photos
PDF is NPS not-digitized placeholder). Evidence: 1-story Western Ranch,
oriented NW-SE facing south, "low-pitched gable roof" cedar shake, exposed
rafters, "rough-sawn vertical board-and-batten cedar siding", stained
"silver-flecked sage green" (S8), interior stone chimney + "decorative
pyramid-roof enclosed cupola to the west of the chimney on the gable ridge",
roof extended over facade porch ~half house length on square posts w/
brackets, flagstone porch floor, enclosed screened porch NW elevation w/
gable roof + exterior stone chimney NW corner, Dutch door entry, picture
windows, north gable-roof extension, east end "slightly canted to the
southeast" w/ ribbon of 6 diamond-mullion windows, "dove cote with seven
round openings located in two levels" in east gable, tuck-under 2-bay garage
under canted section, shed-roof balcony above garage w/ low decorative wood
wall. Dog kennel (contributing structure, ~100yd east) NOT modeled.
Footprint: OSM rectangle 26.9x9.9m NW-SE, simplified (no cant/porches);
evidence form sculpted inside it, cant approximated. Datum = garage floor;
main floor raised 2.4m (slope). Manifest match provisional/low - flagged.
Local u=SE along facade from NW corner, v=NE (rear). Facade = south face v~2.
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
 {'gersId':'6dc38878-1e2f-4fe7-8928-6f8727af9c3e','version':1,
  'outline':[[-108.484115,45.80585],[-108.484433,45.805948],[-108.484484,45.805867],[-108.484166,45.80577],[-108.484115,45.80585]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "07000578", "6dc38878-1e2f-4fe7-8928-6f8727af9c3e"
EU = (0.918, -0.398); EV = (0.398, 0.918)      # u SE, v NE
ORG = (-14.3, 0.9)                             # SW facade NW corner of footprint
def T(u, v): return [ORG[0]+u*EU[0]+v*EV[0], ORG[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
FLOOR, EAVE, RIDGE = 2.4, 5.6, 7.35

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def block(u0, u1, v0, v1, h1, h0=0.0, mat="wall"):
        B.c = T((u0+u1)/2, (v0+v1)/2)
        for seg in [S(u0, v1, u1, v1), S(u1, v1, u1, v0), S(u1, v0, u0, v0), S(u0, v0, u0, v1)]:
            B.wall(seg[0], seg[1], h1, mat, h0, 0)
    def gable(u0, u1, v0, v1, eave, top, axis="u", ov=0.55):
        if axis == "u":
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave),
                        (T(u1+ov, vm), top), (T(u0-ov, vm), top))
            B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave),
                        (T(u0-ov, vm), top), (T(u1+ov, vm), top))
            for u in (u0, u1):
                g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), top))
        else:
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u0-ov, v1+ov), eave),
                        (T(um, v1+ov), top), (T(um, v0-ov), top))
            B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u1+ov, v0-ov), eave),
                        (T(um, v0-ov), top), (T(um, v1+ov), top))
            for v in (v0, v1):
                g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), top))
    # foundation skirt (slope: garage datum) + main block
    block(2.2, 20.5, 2.0, 8.6, FLOOR, 0.0, mat="wall")  # slope foundation, sage
    block(2.2, 20.5, 2.0, 8.6, EAVE, FLOOR)
    gable(2.2, 20.5, 2.0, 8.6, EAVE, RIDGE)
    # east canted section: polygon block, south face canted
    poly = [(20.5, 2.0), (26.9, 3.4), (26.9, 8.8), (20.5, 8.6)]
    B.c = T(23.7, 5.4)
    for i in range(4):
        a, bb = poly[i], poly[(i+1) % 4]
        seg = S(a[0], a[1], bb[0], bb[1])
        B.wall(seg[0], seg[1], FLOOR, "wall", 0, 0)
        B.wall(seg[0], seg[1], EAVE, "wall", FLOOR, 0)
    gable(20.5, 26.9, 2.6, 8.8, EAVE, RIDGE)
    # vertical battens on facade (board-and-batten geometry)
    B.c = T(11, 5.3)
    fac = S(2.2, 2.0, 20.5, 2.0)
    for i in range(20):
        B.rect(fac[0], fac[1], (i+0.5)/20, 0.09, FLOOR, EAVE, mat="wall", trim=False, mullions=0)
    # facade porch ~half length: flagstone floor, posts+brackets, roof extension
    block(2.6, 15.5, 0.25, 2.0, FLOOR+0.12, FLOOR-0.25, mat="trim")
    for u in (3.0, 6.2, 9.4, 12.6, 15.1):
        p = T(u, 0.55)
        B.column(p[0], p[1], FLOOR+0.12, 4.95, r=0.13, square=True)
        g.box("wall", [p[0], 4.82, -p[1]], [0.55, 0.22, 0.55], yaw=yaw)  # bracket block
    B.roof_quad("roof", (T(2.2, -0.15), 5.05), (T(15.9, -0.15), 5.05),
                (T(15.9, 2.6), 5.85), (T(2.2, 2.6), 5.85))
    # exposed rafter tails along main eaves
    for u in [2.8+i*1.7 for i in range(14)]:
        p = T(u, 1.55); g.box("wall", [p[0], EAVE-0.12, -p[1]], [0.11, 0.14, 0.65], yaw=yaw)
        p = T(u, 9.05); g.box("wall", [p[0], EAVE-0.12, -p[1]], [0.11, 0.14, 0.65], yaw=yaw)
    # chimney on ridge + pyramid cupola west of it
    c = T(13.2, 5.3); g.box("trim", [c[0], 7.75, -c[1]], [0.95, 1.7, 0.95], yaw=yaw)
    block(9.9, 11.1, 4.7, 5.9, 7.95, RIDGE-0.25)
    cc = T(10.5, 5.3)
    g.cone("roof", [cc[0], 7.95, -cc[1]], 1.05, 0.95, segments=4)
    # enclosed screened porch, NW (west) end + exterior stone chimney NW corner
    block(0.1, 2.2, 3.4, 8.6, FLOOR+0.95, FLOOR, mat="wall")      # low wall
    B.c = T(1.15, 6.0)
    for seg in [S(0.1, 8.6, 0.1, 3.4), S(0.1, 3.4, 2.2, 3.4)]:
        B.wall(seg[0], seg[1], EAVE-0.35, "accent", FLOOR+0.95, 0)  # screening
    gable(0.1, 2.2, 3.4, 8.6, EAVE-0.3, 6.55)
    block(-0.15, 0.75, 7.9, 8.85, 6.9, 0.0, mat="trim")            # stone chimney
    # north gable extension
    block(5.5, 10.5, 8.6, 9.85, EAVE, FLOOR)
    gable(5.5, 10.5, 7.6, 9.85, EAVE, 6.7, axis="v")
    # facade fenestration: picture windows W of Dutch door, stained glass
    B.c = T(11, 5.3)
    def atu(u): return (u-2.2)/18.3
    for u in (4.6, 7.4):
        B.rect(fac[0], fac[1], atu(u), 2.3, FLOOR+0.75, EAVE-0.55, mullions=2)
    B.door(fac[0], fac[1], atu(11.6), w=1.05, h0=FLOOR, h1=FLOOR+2.15, transom=False)
    B.rect(fac[0], fac[1], atu(12.7), 0.55, FLOOR+0.9, FLOOR+2.0, mullions=0)  # stained glass
    for u in (14.6, 17.2, 19.4):
        B.rect(fac[0], fac[1], atu(u), 1.9, FLOOR+0.75, EAVE-0.55, mullions=1)
    # rear (north) fenestration
    rear = S(20.5, 8.6, 2.2, 8.6)
    for u in (4.0, 13.5, 16.5, 19.0):
        B.rect(rear[0], rear[1], (20.5-u)/18.3, 1.9, FLOOR+0.75, EAVE-0.55, mullions=1)
    nxt = S(10.5, 9.85, 5.5, 9.85); B.c = T(8, 9.2)
    for t in (0.32, 0.68):
        B.rect(nxt[0], nxt[1], t, 0.85, FLOOR+0.8, EAVE-0.6, mullions=0)
    # west gable end windows
    west = S(2.2, 2.0, 2.2, 3.4); B.c = T(4, 3)
    B.rect(west[0], west[1], 0.5, 0.9, FLOOR+0.8, EAVE-0.6, mullions=0)
    # east canted face: ribbon of 6 diamond-mullion windows, balcony, garage
    cant = S(20.5, 2.0, 26.9, 3.4); B.c = T(23.7, 5.4)
    for i in range(6):
        t = 0.14 + i*0.145
        B.rect(cant[0], cant[1], t, 0.72, FLOOR+1.15, EAVE-0.45, mullions=1)
    # balcony platform + low decorative wall + shed roof above
    bp = [T(21.3, 1.15), T(26.6, 2.35), T(26.9, 3.4), T(20.5, 2.0)]
    g.quad("wall", P(bp[0], FLOOR+0.05), P(bp[1], FLOOR+0.05), P(bp[2], FLOOR+0.05),
           P(bp[3], FLOOR+0.05), u=4, v=1, normal=[0, 1, 0])
    balc = (bp[0], bp[1]); B.c = T(23.7, 5.4)
    B.wall(balc[0], balc[1], FLOOR+1.0, "trim", FLOOR+0.05, 0)
    for i in range(9):  # decorative balusters/slots suggested by trim strips
        B.rect(balc[0], balc[1], (i+0.5)/9, 0.14, FLOOR+0.25, FLOOR+0.8,
               mat="wall", trim=False, mullions=0)
    B.roof_quad("roof", (T(21.0, 0.85), 5.25), (T(26.7, 2.1), 5.25),
                (T(26.9, 3.6), 5.95), (T(20.5, 2.2), 5.95))
    for t in (0.28, 0.62):  # two roll-up garage bays under canted section
        B.rect(cant[0], cant[1], t, 2.3, 0.08, 2.15, mat="accent", mullions=2)
    B.door(cant[0], cant[1], 0.93, w=0.9, h0=0.05, h1=2.05, transom=False)
    # east gable end: dove cote, 7 round openings in two levels
    east = S(26.9, 8.8, 26.9, 3.4); B.c = T(23.7, 5.4)
    for t in (0.32, 0.5, 0.68):
        B.disc(east[0], east[1], t, 0.34, 6.05, mat="accent")
    for t in (0.23, 0.41, 0.59, 0.77):
        B.disc(east[0], east[1], t, 0.34, 6.55, mat="accent")
    B.door(east[0], east[1], 0.5, w=0.95, h0=FLOOR, h1=FLOOR+2.1, transom=False)
    for t in (0.3, 0.7):
        B.rect(east[0], east[1], t, 0.7, FLOOR+0.85, EAVE-0.55, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Ruth, Harold and Marion, House", GERS, B,
        [0.45, 0.52, 0.42, 1], [0.45, 0.38, 0.30, 1], [0.15, 0.18, 0.16, 1],
        EAVE, 8.9,
        "Manual bespoke from S7 + nomination photos pp.22-24 viewed. Western Ranch, sage-green "
        "board-and-batten (batten geometry on facade), low cedar-shake gable, exposed rafters, "
        "facade porch on square posts, enclosed NW screened porch + stone chimney, north gable "
        "extension, canted east section w/ 6 diamond-mullion windows, balcony over 2-bay "
        "tuck-under garage, dove cote 7 round openings in east gable, ridge chimney + pyramid "
        "cupola (total 8.9m incl cupola, eave 5.6m above garage datum, ridge 7.35m). OSM "
        "rectangle simplified; dog kennel not modeled. No generator, no photo textures.",
        texture="clapboard")
