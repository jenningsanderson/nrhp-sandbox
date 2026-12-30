#!/usr/bin/env python3
"""MANUAL bespoke: U.S. Post Office / Federal Building-Courthouse (79001406),
200 E Broadway, Missoula. Read S7 facade analysis + Photos pp.1,3,5,7,9,11,
13,21 (captions even pp.; interiors pp.15,17,19 viewed in contact sheet).
Evidence: original 1911-13 3-storey 101'2x70', Broadway principal facade
9 bays symmetrical centre entrance, granite foundation, rusticated first
storey, 6 basement windows, 6 first-storey casements, 3 semicircular arched
doors, beltcourse 4'3 below 2nd, Greek fret band, tall narrow 2nd casements
w/ mouldings/cornices/consoles, shorter 3rd casements architrave, engaged
Corinthian columns between windows spanning 2nd-3rd, plain entablature +
parapet, low hip gravel roof, light court; vertical dims basement 10'6,
1st 15', 2nd 13', 3rd 10', entablature 4'6, parapet 2'6. Annex#1 (1929)
3-bay Broadway facade, pilasters not columns, eagle relief parapet centre,
east facade 20 bays cream brick centre, 9/9 sash. Annex#2 (1937) U-shaped
3-storey, Pine facade 13 bays 2 entrances 6/6 sash, Pattee 10 bays;
Pattee original 8 bays; entrances replicating main on Pattee sections.
Buff limestone street facades, cream brick court/east centre, 3 white
stucco penthouses + Annex#2 fan room 25x64'10. Complex ~2/3 block, C-shaped
around service court. Footprint polygon (20 pts) matches complex incl.
Broadway notch between original/Annex#1 and service court - used as-is.
Heights: parapet 14.5m (storey dims + raised first floor/steps, photo),
entablature top/eave 13.9m, penthouse top 16.7m total.
Edge map (footprint pts): 7-8 Broadway original, 11-12 Broadway Annex#1,
6-7 Pattee original, 14-15 Pattee Annex#2, 13-14 Pine Annex#2, 12-13 East
Annex#1, rest service-court/rear plain.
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
import manual_lib as ml
import footprints
FOOTPRINTS=[
 {'gersId':'91773c5a-4681-465d-a494-9a94f68efa43','version':2,
  'outline':[[-113.9916784,46.8720065],[-113.9916971,46.8719766],[-113.991979,46.8720587],[-113.9920019,46.8720219],[-113.9921032,46.8720527],[-113.9921166,46.8720314],[-113.9921942,46.8720542],[-113.9923535,46.8718011],[-113.9920038,46.8716982],[-113.9919407,46.871798],[-113.9917883,46.8717536],[-113.9918521,46.8716528],[-113.9916797,46.8716018],[-113.9912428,46.8722929],[-113.9919084,46.8724896],[-113.9921089,46.8721725],[-113.9919549,46.872127],[-113.9918609,46.8722757],[-113.9915217,46.8721755],[-113.9916381,46.8719948],[-113.9916784,46.8720065]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "79001406", "91773c5a-4681-465d-a494-9a94f68efa43"
EAVE, PARAPET, TOTAL = 13.9, 14.5, 16.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    n = len(pts)
    # winding -> true outward per edge (centroid test fails on concave court)
    area = sum(pts[i][0]*pts[(i+1) % n][1]-pts[(i+1) % n][0]*pts[i][1] for i in range(n))
    def edge(i):
        a, bb = pts[i], pts[(i+1) % n]
        dx, dy = bb[0]-a[0], bb[1]-a[1]; L = math.hypot(dx, dy)
        out = [dy/L, -dx/L] if area > 0 else [-dy/L, dx/L]
        mid = [(a[0]+bb[0])/2, (a[1]+bb[1])/2]
        B.c = (mid[0]-out[0]*3, mid[1]-out[1]*3)  # interior ref for Builder.outward
        return a, bb, L, out
    street = {7, 11, 6, 14, 13, 12}
    # walls + granite base + beltcourse + entablature/parapet on street edges
    for i in range(n):
        a, bb, L, out = edge(i)
        B.wall(a, bb, PARAPET if i in street else 13.6, "wall")
        B.strip(a, bb, 0, 1.25, "trim", 0.10)                    # granite foundation
        if i in street:
            B.strip(a, bb, 1.25, 1.45, "trim", 0.16)             # water table
            for k in range(7):                                   # rusticated first storey
                B.strip(a, bb, 1.55+k*0.58, 1.68+k*0.58, "wall", 0.07)
            B.strip(a, bb, 5.45, 5.75, "trim", 0.18)             # beltcourse
            B.strip(a, bb, 12.55, 13.05, "wall", 0.12)           # entablature
            B.strip(a, bb, 13.05, 13.45, "trim", 0.22)           # cornice
            B.strip(a, bb, 13.45, PARAPET, "wall", 0.10)         # parapet
        else:
            B.strip(a, bb, 5.45, 5.70, "trim", 0.12)
            B.strip(a, bb, 13.15, 13.6, "wall", 0.14)
    # flat/low roof slab over whole polygon below parapet
    for i, j, k in ml.bm.ear_clip([list(p) for p in pts]):
        g.triangle("roof", P(pts[i], 13.55), P(pts[j], 13.55), P(pts[k], 13.55), normal=[0, 1, 0])
    def windows(i, bays, first=True, second=True, third=True, basement=False,
                w=1.15, doors=(), door_bays=()):
        a, bb, L, out = edge(i)
        for k in range(bays):
            t = (k+0.5)/bays
            if k in door_bays:
                B.arch(a, bb, t, 1.55, 1.25, 4.55)
                continue
            if basement: B.poly(a, bb, t, 0.95, [(-.5,0.35),(.5,0.35),(.5,1.05),(-.5,1.05)], 'accent', 0.16)
            if first: B.rect(a, bb, t, w+0.15, 1.85, 4.85, mullions=1)
            if second:
                B.rect(a, bb, t, w, 6.35, 9.65, mullions=1)
                B.rect(a, bb, t, w+0.35, 9.70, 9.92, mat="trim", trim=False, mullions=0)  # projecting cornice
                B.rect(a, bb, t, w+0.30, 5.95, 6.28, mat="trim", trim=False, mullions=0)  # apron/consoles
            if third: B.rect(a, bb, t, w, 10.55, 12.25, mullions=1)
    # Broadway original 9 bays: 3 centre arched doors, engaged columns 2nd-3rd
    windows(7, 9, basement=True, door_bays=(3, 4, 5))
    a, bb, L, out = edge(7)
    for k in range(10):
        t = k/9; tt = min(max(t, 0.012), 0.988)
        # engaged column: slim box proud of facade spanning 2nd+3rd storeys
        cx = a[0]+(bb[0]-a[0])*t+out[0]*0.28; cy = a[1]+(bb[1]-a[1])*t+out[1]*0.28
        g.cylinder("wall", [cx, 5.85, -cy], 0.34, 6.65, segments=12)
        g.box("trim", [cx, 12.62, -cy], [0.85, 0.28, 0.85])
        g.box("trim", [cx, 5.95, -cy], [0.85, 0.30, 0.85])
    B.rect(a, bb, 0.5, 5.2, 5.48, 5.72, mat="trim", trim=False, mullions=8)  # Greek fret band (abstracted)
    B.steps(a, bb, 0.5, w=8.5, top=1.25, n=6)                                # 27'10 main steps
    for t in (0.36, 0.64):                                                   # bracketed lamps (blocks)
        B.rect(a, bb, t, 0.42, 3.55, 4.35, mat="trim", trim=False, mullions=0)
    # Broadway Annex#1 3 bays, centre arched door, pilasters, eagle relief
    windows(11, 3, basement=True, door_bays=(1,), w=1.35)
    a, bb, L, out = edge(11)
    for t in (0.02, 0.35, 0.65, 0.98):
        B.poly(a, bb, t, 0.80, [(-.5,5.85),(.5,5.85),(.5,12.50),(-.5,12.50)], 'wall', 0.16)
    B.disc(a, bb, 0.5, 1.7, 14.02, mat="trim", off=0.20, ring=False, seg=14)           # eagle relief (abstracted disc)
    B.steps(a, bb, 0.5, w=3.4, top=1.25, n=6)
    # Pattee original 8 bays + entrance; Pattee Annex#2 10 bays + entrance
    windows(6, 8, basement=True, door_bays=(4,))
    a, bb, L, out = edge(6); B.steps(a, bb, 4.5/8, w=3.2, top=1.25, n=6)
    windows(14, 10, basement=True, door_bays=(5,))
    a, bb, L, out = edge(14); B.steps(a, bb, 5.5/10, w=3.2, top=1.25, n=6)
    # Pine Annex#2 13 bays, 2 entrances
    windows(13, 13, basement=True, door_bays=(3, 9), w=1.25)
    a, bb, L, out = edge(13)
    for t in (3.5/13, 9.5/13): B.steps(a, bb, t, w=3.0, top=1.0, n=5)
    # East Annex#1 20 bays, plainer (cream brick centre not differentiated)
    windows(12, 20, basement=True, w=1.05)
    # service court / rear plain edges: sparse windows 2 floors
    for i in range(n):
        if i in street: continue
        a, bb, L, out = edge(i)
        if L < 5: continue
        bays = max(1, int(L//4.5))
        for k in range(bays):
            t = (k+0.5)/bays
            B.rect(a, bb, t, 1.15, 2.2, 4.5, mullions=1)
            B.rect(a, bb, t, 1.15, 6.5, 9.4, mullions=1)
            B.rect(a, bb, t, 1.15, 10.6, 12.2, mullions=1)
    # penthouses (white stucco trim) + fan room, placed in Broadway/Pattee local frame
    O = pts[7]; EU = [pts[8][0]-O[0], pts[8][1]-O[1]]; le = math.hypot(*EU); EU = [c/le for c in EU]
    EV = [-EU[1], EU[0]]  # NNE into site
    if EV[1] < 0: EV = [-EV[0], -EV[1]]
    def T(u, v): return [O[0]+u*EU[0]+v*EV[0], O[1]+u*EU[1]+v*EV[1]]
    yaw = math.atan2(-EU[1], EU[0])
    def pent(u, v, w, d, htop):
        c = T(u, v)
        g.box("trim", [c[0], (13.55+htop)/2, -c[1]], [w, htop-13.55, d], yaw=yaw)
        g.box("accent", [c[0], htop-0.12, -c[1]], [w+0.35, 0.24, d+0.35], yaw=yaw)  # dark cornice
    pent(10, 22, 9, 7, TOTAL)        # original penthouse (photo p.3 white block)
    pent(38, 18, 8, 6, 16.2)         # Annex#1 penthouse
    pent(18, 72, 8, 6, 16.2)         # Annex#2 penthouse
    pent(34, 66, 19.8, 7.6, 15.9)    # Annex#2 fan room 25x64'10
    # shallow low-hip cap over original block behind parapet (u 1..28, v 1..29)
    hip = [(1, 1), (28, 1), (28, 29), (1, 29)]; inset = [(6, 6), (23, 6), (23, 24), (6, 24)]
    for k in range(4):
        a2, b2 = hip[k], hip[(k+1) % 4]; c2, d2 = inset[(k+1) % 4], inset[k]
        B.roof_quad("roof", (T(*a2), 13.60), (T(*b2), 13.60), (T(*c2), 14.25), (T(*d2), 14.25))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "U.S. Post Office", GERS, B,
        [0.78, 0.70, 0.56, 1], [0.42, 0.41, 0.39, 1], [0.20, 0.24, 0.28, 1], EAVE, TOTAL,
        "Manual bespoke from S7 facade analysis+Photos pp.1,3,5,7,9,11,13,21. Federal Building/Post Office/Courthouse complex: original 9-bay Broadway Italian Renaissance Revival buff limestone, rusticated 1st, engaged columns 2nd-3rd, entablature/parapet 14.5m, Annex#1 3-bay+eagle, Annex#2 Pine 13/Pattee 10 bays, east 20 bays, service court plain, 3 penthouses+fan room total 16.7m. Footprint C-complex polygon used as-is. Cream-brick court/east centre not differentiated. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/91773c5a-4681-465d-a494-9a94f68efa43/model.gltf",
        _here.parent / "models-by-gers/91773c5a-4681-465d-a494-9a94f68efa43.gltf",
        _repo / "public/models/montana/79001406.gltf",
        _here / "model.gltf",
        _here / "79001406.gltf",
        _here / "91773c5a-4681-465d-a494-9a94f68efa43.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001406 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001406 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
