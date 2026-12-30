#!/usr/bin/env python3
"""MANUAL bespoke: Philipsburg Grade School (86002789), 1896, Bell & Kent.
Read S7 + Photo p.1. Evidence: 3.5-story five-bay brick+granite school,
four-story central tower, intersecting gable roof, hip roof on back
addition and tower, closed gable ends = triangular pediment with
modillions + circular window in each pediment, 2/2 double-hung windows,
arched windows 2nd story in end bays, large arched granite entrance at
tower base, granite lintels/floor coursing/foundation, Classical Revival;
1927 rear classrooms+gymnasium addition. Photo p.1: tower with clock
discs, open arched belfry, low pyramidal cap+finial; pedimented cross
gables with round windows; paired arched 2nd-story windows; lower rear/
side addition with fire-escape slide at right (later, simplified as rear
hip-roof block only).
FOOTPRINT FLAG (MAJOR): Overture polygon is the whole merged school
complex (~99x99m, incl. later additions), not the 1896 building. Model is
the 1896 block (~34x13m) + 1927 rear hip block, placed in the north part
of the polygon, front facing south (photo street foreground); rest of
polygon left empty. Heights by story/photo: eave 10.2, ridge 13.4, tower
cap 20.6; Overture ML height 5.43m rejected (manifest total 12.67 was
generic). Local: u east, v north; origin offset into footprint north."""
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
 {'gersId':'0ecef72d-9a61-425a-abd4-2dd10ca564ea','version':2,
  'outline':[[-113.2961294,46.329114],[-113.2967441,46.3291147],[-113.2967443,46.3290459],[-113.2972814,46.3290465],[-113.2972818,46.3288889],[-113.2970947,46.3288887],[-113.2970947,46.3288644],[-113.2968915,46.3288641],[-113.2968918,46.3287731],[-113.2968037,46.328773],[-113.2968039,46.3286781],[-113.2965818,46.3286778],[-113.2965821,46.3285601],[-113.2966926,46.3285602],[-113.2966933,46.3282543],[-113.2960065,46.3282534],[-113.2960057,46.3285626],[-113.2962308,46.3285629],[-113.2962304,46.3287211],[-113.2960317,46.3287208],[-113.2960314,46.3288299],[-113.2959965,46.3288299],[-113.2959957,46.3291454],[-113.2961293,46.3291456],[-113.2961294,46.329114]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002789", "0ecef72d-9a61-425a-abd4-2dd10ca564ea"
ORIGIN = (-5.0, 27.0)
def T(u, v): return [ORIGIN[0]+u, ORIGIN[1]+v]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 10.2, 13.4
def build():
    pts, b = footprint(GERS)
    U, V = 17.0, 6.5
    B = Builder([T(-U,-V), T(U,-V), T(U,V), T(-U,V)]); g = B.g
    faces = {"front": S(-U,-V,U,-V), "east": S(U,-V,U,V),
             "rear": S(U,V,-U,V), "west": S(-U,V,-U,-V)}
    for seg in faces.items():
        seg = seg[1]
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.6, "trim", 0.09)        # granite foundation
        B.strip(seg[0], seg[1], 4.55, 4.85, "trim", 0.10)    # granite floor coursing
        B.strip(seg[0], seg[1], EAVE-0.55, EAVE-0.25, "trim", 0.16)  # modillion cornice band
        B.strip(seg[0], seg[1], EAVE-0.25, EAVE, "wall", 0.10)
    # main roof ridge along u + pedimented cross gables at ends (front)
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(-U-0.3, sgn*(V+0.3)), EAVE), (T(U+0.3, sgn*(V+0.3)), EAVE),
                    (T(U+0.3, 0), RIDGE), (T(-U-0.3, 0), RIDGE))
    for cu in (-12.5, 12.5):  # cross gables facing front, circular window in pediment
        for sgn in (-1, 1):
            B.roof_quad("roof", (T(cu+sgn*5.3, -V-0.35), EAVE), (T(cu+sgn*5.3, 1.5), EAVE),
                        (T(cu, 1.5), RIDGE-0.15), (T(cu, -V-0.35), RIDGE-0.15))
        seg = S(cu-5.0, -V-0.06, cu+5.0, -V-0.06)
        B.poly(seg[0], seg[1], 0.5, 10.0, [(-.5,EAVE),(.5,EAVE),(0,RIDGE-0.15)], "wall", 0.0)
        B.disc(seg[0], seg[1], 0.5, 1.15, 11.55, "accent", 0.08, ring=True)
        # modillions under pediment
        for i in range(12):
            B.rect(seg[0], seg[1], (i+0.5)/12, 0.28, EAVE-0.5, EAVE-0.12, mat="trim", trim=False, mullions=0)
    # end gable triangles (east/west) with circular windows
    for name in ("east", "west"):
        seg = faces[name]
        B.poly(seg[0], seg[1], 0.5, 13.0, [(-.5,EAVE),(.5,EAVE),(0,RIDGE)], "wall", 0.0)
        B.disc(seg[0], seg[1], 0.5, 1.0, 11.4, "accent", 0.08, ring=True)
    def at(u): return (u+U)/(2*U)
    f = faces["front"]
    # front fenestration: paired arched 2nd story in end bays, 2/2 elsewhere, basement
    for cu in (-12.5, 12.5):
        for du in (-2.6, 0, 2.6):
            B.arch(f[0], f[1], at(cu+du), 1.25, 6.1, 9.35)
            B.rect(f[0], f[1], at(cu+du), 1.15, 2.15, 4.35, mullions=1)
            B.rect(f[0], f[1], at(cu+du), 1.0, 0.45, 1.35, mullions=1)
    for u in (-6.2, 6.2):  # inner bays beside tower
        B.rect(f[0], f[1], at(u), 1.25, 6.2, 9.2, mullions=1)
        B.rect(f[0], f[1], at(u), 1.15, 2.15, 4.35, mullions=1)
    # side + rear windows
    for name in ("east", "west"):
        seg = faces[name]
        for t in (0.25, 0.5, 0.75):
            B.arch(seg[0], seg[1], t, 1.2, 6.1, 9.3)
            B.rect(seg[0], seg[1], t, 1.1, 2.15, 4.35, mullions=1)
    r = faces["rear"]
    for u in (-14, -9.5, -5, 5, 9.5, 14):
        B.rect(r[0], r[1], at(-u), 1.2, 6.2, 9.2, mullions=1)
        B.rect(r[0], r[1], at(-u), 1.1, 2.15, 4.35, mullions=1)
    # central tower: shaft proud of front, clock, open belfry, pyramidal cap
    TW, TD = 2.9, 3.4  # half width, front projection depth from facade
    tfaces = {"front": S(-TW,-V-TD,TW,-V-TD), "east": S(TW,-V-TD,TW,-V+2),
              "west": S(-TW,-V+2,-TW,-V-TD)}
    for seg in tfaces.values():
        B.wall(seg[0], seg[1], 16.4, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.6, "trim", 0.09)
        B.strip(seg[0], seg[1], 4.55, 4.85, "trim", 0.10)
        B.strip(seg[0], seg[1], 9.85, 10.2, "trim", 0.14)
        B.strip(seg[0], seg[1], 15.95, 16.4, "trim", 0.18)  # belfry sill cornice
    tf = tfaces["front"]
    # arched granite entrance + steps
    B.arch(tf[0], tf[1], 0.5, 2.3, 0.55, 3.9, mat="accent")
    B.steps(tf[0], tf[1], 0.5, w=3.2, top=0.55, n=3)
    B.rect(tf[0], tf[1], 0.5, 1.2, 5.6, 8.6, mullions=1)   # tower window 2nd
    B.rect(tf[0], tf[1], 0.5, 1.1, 10.9, 13.6, mullions=1) # tower window 3rd
    B.disc(tf[0], tf[1], 0.5, 1.7, 14.85, "accent", 0.09, ring=True)  # clock
    for name in ("east", "west"):
        seg = tfaces[name]
        B.rect(seg[0], seg[1], 0.42, 1.0, 5.6, 8.6, mullions=1)
        B.rect(seg[0], seg[1], 0.42, 0.95, 10.9, 13.6, mullions=1)
        B.disc(seg[0], seg[1], 0.42, 1.55, 14.85, "accent", 0.09, ring=True)
    # open belfry: corner piers + arched openings (dark inset panels) 16.4-19.0
    for u, v in [(-TW,-V-TD),(TW,-V-TD),(TW,-V+2),(-TW,-V+2)]:
        c = T(u, v); g.box("wall", [c[0], 17.7, -c[1]], [0.85, 2.6, 0.85])
    bfaces = {"front": S(-TW,-V-TD,TW,-V-TD), "east": S(TW,-V-TD,TW,-V+2),
              "west": S(-TW,-V+2,-TW,-V-TD), "rear": S(TW,-V+2,-TW,-V+2)}
    for seg in bfaces.values():
        B.wall(seg[0], seg[1], 19.0, "accent", 16.4, -0.55)  # dark open interior
        B.arch(seg[0], seg[1], 0.32, 1.15, 16.55, 18.85, mat="accent")
        B.arch(seg[0], seg[1], 0.68, 1.15, 16.55, 18.85, mat="accent")
        B.strip(seg[0], seg[1], 18.85, 19.25, "trim", 0.22)  # cap cornice
    # pyramidal hip cap + finial
    cx, cy = 0, -V-TD/2+1.0
    corners = [T(-TW-0.45,-V-TD-0.45), T(TW+0.45,-V-TD-0.45), T(TW+0.45,-V+2.45), T(-TW-0.45,-V+2.45)]
    apex = T(0, -V-0.7)
    for i in range(4):
        g.triangle("roof", P(corners[i], 19.25), P(corners[(i+1)%4], 19.25), P(apex, 21.15))
    c = apex; g.cylinder("accent", [c[0], 21.1, -c[1]], 0.07, 0.8, segments=8)
    # 1927 rear addition: lower hip-roof block behind (north)
    B.box("wall", ORIGIN[0]-13, ORIGIN[0]+13, ORIGIN[1]+V, ORIGIN[1]+V+9, 0, 7.6)
    # hip roof via roof quads
    a, bb, cc, d = T(-13.3,V-0.2), T(13.3,V-0.2), T(13.3,V+9.3), T(-13.3,V+9.3)
    r0, r1 = T(-8, V+4.5), T(8, V+4.5)
    B.roof_quad("roof", (a,7.6), (bb,7.6), (r1,9.6), (r0,9.6))
    B.roof_quad("roof", (bb,7.6), (cc,7.6), (r1,9.6), (r1,9.6))
    B.roof_quad("roof", (cc,7.6), (d,7.6), (r0,9.6), (r1,9.6))
    g.triangle("roof", P(d,7.6), P(a,7.6), P(r0,9.6))
    seg = S(13, V+9, -13, V+9)
    for u in (-10, -6, -2, 2, 6, 10):
        B.rect(seg[0], seg[1], (13-u)/26, 1.3, 4.4, 6.9, mullions=1)
        B.rect(seg[0], seg[1], (13-u)/26, 1.2, 1.4, 3.6, mullions=1)
    # chimneys
    for u in (-15.5, 15.5):
        c = T(u, 0); g.box("wall", [c[0], RIDGE+0.4, -c[1]], [0.9, 1.8, 0.9])
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Philipsburg Grade School", GERS, B,
      [0.58,0.36,0.28,1], [0.36,0.34,0.32,1], [0.17,0.20,0.25,1], EAVE, 21.9,
      "Manual bespoke from S7+Photo p.1 viewed. Brick+granite Classical Revival, central 4-story tower with clock, open belfry, pyramidal cap 20.6m+finial, pedimented cross gables with circular windows/modillions, arched end-bay windows, arched granite entrance, 1927 rear hip block. Footprint is whole merged complex - model is 1896 block in north of polygon (major mismatch flagged); Overture height rejected. No generator, no photo textures.",
      texture="brick")
