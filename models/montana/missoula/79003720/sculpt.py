#!/usr/bin/env python3
"""MANUAL bespoke: Higgins Block (79003720), Missoula, 202 N. Higgins Ave.
Read S7 (1899 Missoula Gazette description quoted) + Photo p.1 (1979,
looking northeast). Evidence: corner Higgins/Main, 100x90ft original,
largest three-story structure in Montana, Queen Anne varied texture,
native granite/pressed brick/terra cotta/iron, 3 stories + basement,
granite ashlar walls 30ft along each street either side of bank entrance,
belt courses finely cut granite + brown sandstone full length of two street
fronts forming sills/lintels, terra cotta dadoes leaf/scroll between belt
courses at floor lines, neat iron cornice sanded imitation stone, massive
round tower on two polished granite pillars, two-thirds of circle in relief
from walls, soffit covering bank entrance, seven circular steps, bank floor
raised 3ft, copper belt/frieze over entrance (lettering NOT modeled),
granite flagstone vestibule 8x12ft, carved stone pilaster jambs, tower roofs
copper w/ finials. 1911 east addition sympathetic lighter brick; 1955
storefronts altered aluminum, corner/other Higgins entrances altered, silver
paint since removed from corner dome; common wall north. Photo p.1: round
corner tower w/ domed copper cap + finial, paired tower windows each upper
floor, arched ground floor right facade, storefronts left facade, projecting
oriel/bay + pointed turret/spire left facade, heavy dentil cornice, belt
courses, rusticated stone upper walls.
Footprint: Overture polygon used (35.6x30m incl. 1911 east addition vs
100x90ft=30.5x27.4 original; SE notch modeled). Tower at west corner where
two street facades meet. HEIGHT FLAG: manifest eave 6.5m area-default is
incompatible with 3 tall stories in photo; eave/cornice 13.2m, dome 19.4m
by photo proportion.
Edges: 1 NW street (turret/oriel), 2 SW street (arched ground floor),
0 NE rear/common, 7 east addition, 3-6 SE notch. West corner = pts[2].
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
 {'gersId':'83c9d970-6bea-4d05-993f-9fba135d09c7','version':1,
  'outline':[[-113.9936377,46.8715901],[-113.9940666,46.871718],[-113.9942175,46.8714677],[-113.9937859,46.8713431],[-113.9937375,46.871424],[-113.9937909,46.8714386],[-113.9937573,46.8714908],[-113.9937043,46.8714753],[-113.9936377,46.8715901]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79003720", "83c9d970-6bea-4d05-993f-9fba135d09c7"
EAVE, TOTAL = 13.2, 19.9
FLOORS = [(0.9, 4.6), (5.5, 8.7), (9.5, 12.3)]  # window bands ground/2nd/3rd

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    n = len(pts); edges = [(pts[i], pts[(i+1) % n]) for i in range(n)]
    for a, bb in edges:
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.9, "trim", 0.12)                    # granite base
        for h in (4.95, 9.05):                                  # belt courses / terra cotta dado lines
            B.strip(a, bb, h, h+0.42, "trim", 0.14)
        B.strip(a, bb, 12.55, 12.9, "trim", 0.22)               # frieze
        B.strip(a, bb, 12.9, EAVE, "trim", 0.45)                # iron cornice
    # dentil row under cornice on street facades
    for ei in (1, 2):
        a, bb = edges[ei]; nn, L = B.outward(a, bb)
        cnt = int(L/0.85)
        for i in range(cnt):
            B.rect(a, bb, (i+0.5)/cnt, 0.34, 12.55, 12.9, mat="wall", trim=False, mullions=0)
    # flat roof behind cornice
    cx = sum(p[0] for p in pts)/n; cy = sum(p[1] for p in pts)/n
    for i in range(n):
        g.triangle("roof", P([cx,cy], EAVE-0.3), P(pts[i], EAVE-0.3),
                   P(pts[(i+1) % n], EAVE-0.3), normal=[0,1,0])

    def upper_windows(a, bb, bays, skip=()):
        nn, L = B.outward(a, bb)
        for i in range(bays):
            if i in skip: continue
            t = (i+0.5)/bays
            for (h0, h1) in FLOORS[1:]:
                # paired windows per bay (photo)
                for dt in (-0.85/L, 0.85/L):
                    B.rect(a, bb, t+dt, 1.05, h0, h1, mullions=0)
    # SW street facade (edge2, photo right): arched ground, paired upper
    a, bb = edges[2]
    for i in range(7):
        t = (i+0.5)/7
        if i < 5:
            B.arch(a, bb, t, 1.9, 0.9, 4.55)
        else:
            B.rect(a, bb, t, 2.6, 0.7, 4.2, mullions=2)         # altered storefront east end
    upper_windows(a, bb, 7)
    # NW street facade (edge1, photo left): storefronts, oriel, turret bay
    a, bb = edges[1]  # north corner toward west tower corner
    for i in range(6):
        t = (i+0.5)/6
        if i in (4, 5):
            B.arch(a, bb, t, 1.9, 0.9, 4.55)                    # granite bank arches near tower
        elif i == 2:
            B.door(a, bb, t, w=1.5, h0=0.25, h1=3.1, double=True, transom=True)
        else:
            B.rect(a, bb, t, 3.4, 0.65, 3.9, mullions=2)        # storefront glass
            B.rect(a, bb, t, 3.4, 3.95, 4.55, mat="trim", trim=False, mullions=0)  # sign band, no lettering
    upper_windows(a, bb, 6, skip=(2,))
    # projecting oriel/bay on NW facade (photo left, bay i=2 upper floors)
    nn, L = B.outward(a, bb)
    t = 2.5/6; cxp = a[0]+(bb[0]-a[0])*t; cyp = a[1]+(bb[1]-a[1])*t
    yaw = math.atan2(-(bb[1]-a[1])/L, (bb[0]-a[0])/L)
    g.box("wall", [cxp+nn[0]*0.55, 8.6, -(cyp+nn[1]*0.55)], [3.0, 7.6, 1.1], yaw=yaw)
    for (h0, h1) in FLOORS[1:]:
        B.rect(a, bb, t, 2.2, h0, h1, mullions=2)
    # pointed turret/spire above oriel bay (photo left)
    tx, ty = cxp+nn[0]*0.3, cyp+nn[1]*0.3
    g.cylinder("wall", [tx, EAVE-0.2, -ty], 1.55, 1.6, segments=8)
    g.cone("roof", [tx, EAVE+1.4, -ty], 1.95, 3.4, segments=8)
    g.cylinder("trim", [tx, EAVE+4.75, -ty], 0.07, 0.8, segments=6)  # finial
    # rear/common-wall facades: regular paired windows, plainer ground
    for ei in (0, 7):
        a, bb = edges[ei]; nn, L = B.outward(a, bb)
        bays = max(3, int(L//5))
        upper_windows(a, bb, bays)
        for i in range(bays):
            B.rect(a, bb, (i+0.5)/bays, 1.5, 1.1, 4.1, mullions=1)
    for ei in (3, 4, 5, 6):  # SE notch walls
        a, bb = edges[ei]
        B.rect(a, bb, 0.5, 1.2, 5.5, 8.7, mullions=0)
        B.rect(a, bb, 0.5, 1.2, 9.5, 12.3, mullions=0)

    # --- massive round corner tower on two polished granite pillars ---
    corner = pts[2]
    # bisector into building ~22.5deg; tower centre inset, 2/3 circle in relief
    bis = (math.cos(math.radians(22.5)), math.sin(math.radians(22.5)))
    tc = [corner[0]+bis[0]*1.6, corner[1]+bis[1]*1.6]
    # entrance recess + doors under tower soffit, raised bank floor
    g.cylinder("wall", [tc[0], 4.55, -tc[1]], 3.25, EAVE-4.55+0.7, segments=24)
    for h in (4.95, 9.05, 12.9):                                 # tower belt rings
        g.cylinder("trim", [tc[0], h, -tc[1]], 3.42, 0.42, segments=24)
    g.cylinder("roof", [tc[0], 4.25, -tc[1]], 3.45, 0.35, segments=24)  # copper frieze/soffit, no lettering
    # paired tower windows each upper floor, facing SW/W/NW
    for angdeg in (155, 180, 205):
        ang = math.radians(angdeg)
        for (h0, h1) in FLOORS[1:]:
            wx = tc[0]+math.cos(ang)*3.3; wy = tc[1]+math.sin(ang)*3.3
            g.box("accent", [wx, (h0+h1)/2, -wy], [0.85, h1-h0, 0.12],
                  yaw=math.atan2(-math.sin(ang), math.cos(ang))+math.pi/2)
    # two granite pillars + circular steps + bank doors
    for angdeg in (168, 196):
        ang = math.radians(angdeg)
        px = tc[0]+math.cos(ang)*2.75; py = tc[1]+math.sin(ang)*2.75
        B.column(px, py, 0.9, 4.3, r=0.34)
    door_c = [tc[0]-bis[0]*0.4, tc[1]-bis[1]*0.4]
    g.box("accent", [door_c[0], 2.55, -door_c[1]], [2.0, 3.3, 0.25],
          yaw=math.atan2(-bis[1], bis[0])+math.pi/2)
    for i, r in enumerate((3.6, 3.15, 2.7)):
        g.cylinder("trim", [tc[0]-bis[0]*0.7, i*0.3, -(tc[1]-bis[1]*0.7)], r, 0.3, segments=24)
    # domed copper cap + finial (photo)
    g.cylinder("trim", [tc[0], EAVE+0.55, -tc[1]], 3.05, 0.85, segments=24)
    g.sphere("roof", [tc[0], EAVE+1.2, -tc[1]], 3.0, y_scale=1.45, segments=24, rings=12)
    g.cylinder("trim", [tc[0], TOTAL-1.1, -tc[1]], 0.09, 1.1, segments=6)
    g.sphere("trim", [tc[0], TOTAL-0.35, -tc[1]], 0.28, y_scale=1.0, segments=10, rings=6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Higgins Block", GERS, B,
        [0.58,0.47,0.38,1],[0.36,0.48,0.44,1],[0.18,0.22,0.26,1], EAVE, TOTAL,
        "Manual bespoke from S7+Photo p.1 (1979 looking NE) viewed. 3-story granite/pressed-brick/terra-cotta block on Overture polygon incl 1911 east addition, belt courses, terra-cotta dado lines, dentil iron cornice, arched SW ground floor, NW storefronts+oriel+pointed turret, massive round corner tower on two granite pillars w/ circular steps, copper frieze (no lettering), domed copper cap+finial. Eave 13.2m/dome 19.4m by photo proportion; manifest 6.5m area-default rejected (flagged). No generator, no photo textures.",
        texture="ashlar")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/83c9d970-6bea-4d05-993f-9fba135d09c7/model.gltf",
        _here.parent / "models-by-gers/83c9d970-6bea-4d05-993f-9fba135d09c7.gltf",
        _repo / "public/models/montana/79003720.gltf",
        _here / "model.gltf",
        _here / "79003720.gltf",
        _here / "83c9d970-6bea-4d05-993f-9fba135d09c7.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79003720 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79003720 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
