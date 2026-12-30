#!/usr/bin/env python3
"""MANUAL bespoke: Grand Pacific Hotel (83001072), Missoula, 1902.
Read S7 + Photos p.1 (caption p.2: 'Looking southeast', April 1983).
Evidence: 118 W Alder, faces Railroad/Alder/N Higgins, trapezoidal plan,
zero lot lines, 3 stories; first floor altered, storefronts infilled +
monolithic stucco, aluminum fixed windows, ca.1930 surround at main lobby
entrance facing BN station; stone string course ends 1st story; diamond-
pattern corbelled brick + stone string course ends 2nd; 3rd brick quoining
around windows, stucco infill between; bracketed cornice wide overhang,
decorative pressed-metal fascia. Detailing repeated on all facades.
Photo p.1: chamfered corner w/ paired windows upper + entrance under flat
canopy wrapping the 3-bay short facade; long facade paired upper windows,
blank stucco ground, 1 window + lounge entrance w/ awning far end.
Caption says 'looking southeast', but image geometry (3-bay facade left,
long facade right) + footprint (E angled face 9.5m = 3 bays, N long face
45m) + text (lobby entrance faces BN station, to the N) place chamfer at
NE corner, camera NE looking SW, short facade = E/Higgins, long =
N/Railroad; caption direction treated as erroneous (flagged).
Diamond corbel band + stucco panels between 3rd windows clear.
FOOTPRINT: Overture/OSM trapezoid 46m long axis; NE jog (3.4m seg) is
under-sized for photo chamfer - chamfer face cut from N facade to E
facade top per photo (flagged). Heights: eave/cornice 9.6m (Overture 3 floors), cornice slab
top 10.05m; wide overhang cornice modeled as projecting slab + brackets.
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
 {'gersId':'31f895aa-dc58-45c5-9d8a-d600472146b5','version':1,
  'outline':[[-113.992495,46.8754076],[-113.9927196,46.8755283],[-113.9928422,46.875339],[-113.9925999,46.8752665],[-113.9922849,46.8751732],[-113.9922341,46.8752517],[-113.9922437,46.8752817],[-113.992495,46.8754076]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001072", "31f895aa-dc58-45c5-9d8a-d600472146b5"
EAVE = 9.6
def lerp(a, b, t): return [a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # pts: 0 NE-mid, 1 N corner, 2 W, 3 S-mid, 4 SE corner, 5 E, 6 E-jog
    cn_n = lerp(pts[6], pts[0], 3.0/23.65)   # chamfer cut into N facade
    chamfer = (cn_n, pts[5])                 # NE chamfer (absorbs 3.4m jog)
    east = [(pts[5], pts[4])]                # Higgins short facade, 3 bays
    south = [(pts[4], pts[3]), (pts[3], pts[2])]       # Alder long facade
    west = (pts[2], pts[1])                          # W end
    north = [(pts[1], pts[0]), (pts[0], cn_n)]       # Railroad long facade
    all_faces = east + [chamfer] + south + [west] + north
    poly = [pts[1], pts[0], cn_n, pts[5], pts[4], pts[3], pts[2]]
    for a, bb in all_faces:
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.wall(a, bb, 3.35, "trim", 0, 0.03)          # stucco-infilled ground story
        B.strip(a, bb, 3.35, 3.58, "trim", 0.16)      # stone string course 1st
        B.strip(a, bb, 6.55, 6.78, "trim", 0.16)      # stone string course 2nd
        # diamond corbel band below 2nd string course: rotated squares (disc seg=4)
        n, L = B.outward(a, bb); cnt = max(2, int(L/1.15))
        for i in range(cnt):
            B.disc(a, bb, (i+0.5)/cnt, 0.85, 6.12, "wall", 0.16, seg=4)
        # wide bracketed cornice: soffit slab + fascia + brackets
        a2 = [a[0]+n[0]*0.85, a[1]+n[1]*0.85]; b2 = [bb[0]+n[0]*0.85, bb[1]+n[1]*0.85]
        g.quad("trim", P(a, EAVE-0.18), P(bb, EAVE-0.18), P(b2, EAVE-0.18), P(a2, EAVE-0.18),
               u=4, v=1, normal=[0, -1, 0])
        B.strip(a, bb, EAVE-0.18, EAVE+0.22, "accent", 0.85)   # pressed-metal fascia
        B.strip(a, bb, EAVE+0.22, EAVE+0.38, "trim", 0.70)
        cnt2 = max(2, int(L/1.3))
        for i in range(cnt2):
            B.rect(a, bb, (i+0.5)/cnt2, 0.24, EAVE-1.0, EAVE-0.18,
                   mat="trim", trim=False, mullions=0)
    # flat roof behind cornice
    for i in range(1, len(poly)-1):
        g.triangle("roof", P(poly[0], EAVE-0.05), P(poly[i], EAVE-0.05),
                   P(poly[i+1], EAVE-0.05), normal=[0, 1, 0])
    def upper(a, bb, ts, w=1.05):
        for t in ts:
            B.rect(a, bb, t, w, 4.15, 6.25, mullions=0)     # 2nd sash
            # 3rd: stucco panel between, brick quoin strips flanking window
            B.rect(a, bb, t, w+1.15, 7.05, 9.0, mat="trim", trim=False, mullions=0)
            B.rect(a, bb, t, w, 7.25, 8.95, mullions=0)
    # east (Higgins) short facade: 3 bays, large ground windows, canopy
    upper(east[0][0], east[0][1], [0.22, 0.52, 0.82])
    for t in (0.3, 0.72):
        B.rect(east[0][0], east[0][1], t, 1.9, 0.7, 2.9, mullions=1)
    # chamfer: paired windows + lobby entrance, canopy wraps east+chamfer
    for t in (0.32, 0.68):
        B.rect(chamfer[0], chamfer[1], t, 0.95, 4.15, 6.25, mullions=0)
        B.rect(chamfer[0], chamfer[1], t, 0.95, 7.25, 8.95, mullions=0)
    B.door(chamfer[0], chamfer[1], 0.5, w=1.7, h0=0.1, h1=2.7, double=True, transom=True)
    for a, bb in [east[0], chamfer]:
        n, L = B.outward(a, bb)
        mid = lerp(a, bb, 0.5); yaw = math.atan2(-(bb[1]-a[1])/L, (bb[0]-a[0])/L)
        g.box("accent", [mid[0]+n[0]*0.75, 3.28, -(mid[1]+n[1]*0.75)], [L*0.96, 0.14, 1.6], yaw=yaw)
    # north long facade: paired upper; blank stucco ground, 1 window, lounge door/awning far W
    for a, bb in north:
        n, L = B.outward(a, bb); pairs = max(2, int(L/7.5)); ts = []
        for i in range(pairs):
            c = (i+0.5)/pairs; ts += [c-1.05/L, c+1.05/L]
        upper(a, bb, ts, w=0.95)
    B.rect(north[1][0], north[1][1], 0.45, 1.6, 1.0, 2.8, mullions=1)
    B.door(north[0][0], north[0][1], 0.18, w=1.2, h0=0.1, h1=2.6, transom=False)
    a, bb = north[0]; n, L = B.outward(a, bb); mid = lerp(a, bb, 0.18)
    yaw = math.atan2(-(bb[1]-a[1])/L, (bb[0]-a[0])/L)
    g.box("accent", [mid[0]+n[0]*0.6, 2.95, -(mid[1]+n[1]*0.6)], [2.6, 0.12, 1.3], yaw=yaw)
    B.rect(a, bb, 0.30, 1.8, 2.35, 3.15, mat="accent", trim=False, mullions=0)  # lounge sign
    # south (Alder) + west: detailing repeated (text), paired upper, infilled ground
    for a, bb in south:
        n, L = B.outward(a, bb); pairs = max(2, int(L/7.5)); ts = []
        for i in range(pairs):
            c = (i+0.5)/pairs; ts += [c-1.05/L, c+1.05/L]
        upper(a, bb, ts, w=0.95)
        for t in (0.3, 0.7):
            B.rect(a, bb, t, 2.0, 0.7, 2.9, mullions=1)
    upper(west[0], west[1], [0.25, 0.5, 0.75])
    for t in (0.35, 0.65):
        B.rect(west[0], west[1], t, 2.0, 0.7, 2.9, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Grand Pacific Hotel", GERS, B,
        [0.58, 0.42, 0.33, 1], [0.38, 0.36, 0.34, 1], [0.22, 0.26, 0.30, 1],
        EAVE, EAVE + 0.38,
        "Manual bespoke from S7+Photos p.1 viewed (caption looking southeast). Trapezoidal 3-story brick, chamfered NE corner cut into OSM polygon jog (flagged; photo caption direction treated as erroneous), diamond corbel band, stucco 3rd-story panels + brick quoining, stucco-infilled ground, canopy at lobby entrance, wide bracketed cornice w/ pressed-metal fascia, flat roof. Eave 9.6m Overture floors. No generator, no photo textures.",
        texture="brick")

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
        _repo / "models/montana/by-gers/31f895aa-dc58-45c5-9d8a-d600472146b5/model.gltf",
        _here.parent / "models-by-gers/31f895aa-dc58-45c5-9d8a-d600472146b5.gltf",
        _repo / "public/models/montana/83001072.gltf",
        _here / "model.gltf",
        _here / "83001072.gltf",
        _here / "31f895aa-dc58-45c5-9d8a-d600472146b5.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 83001072 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 83001072 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
