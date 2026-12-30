#!/usr/bin/env python3
"""MANUAL bespoke: Hammond Arcade (90000646), Missoula, 101 S. Higgins Ave.
Read S7 + Photos pp.1,3,5 (captions 2,4,6). Evidence: one-story irregular
Art Deco brick commercial, SE corner Higgins/Front, five front bays + five
north-side bays demarcated by stepped polychrome brick battlements (six north
side, nine east side), flat header cornice interrupted by battlements,
vertical header/stretcher detailing above doors/windows to battlement tops,
cream horizontal headers, red/green/brown/caramel brick, brick-veneered
concrete pilasters dividing lower north bays w/ ceramic tile at ~6.5ft,
fixed metal wrap-around awning ~12in thick on iron rods dividing upper/lower
halves, metal-frame windows/doors w/ aprons, NE corner shop remodeled tile
apron, rear two floors on slope (multi-pane metal windows, header cornice,
gutter, fire escape, lower fixed windows). Photos: p.1 corner view curved
corner canopy/entrance pavilion, battlement rows both street facades, long
awning; p.3 straight facade battlements+pilaster strips+awning+storefronts;
p.5 rear two-story brick, tall windows, fire-escape ladder, lower windows.
Footprint: irregular Overture polygon used as-is (matches 'irregular shaped');
NE long edge = east/Higgins frontage (9 battlements), NW edge = north/Front
frontage (6 battlements), junction = corner entrance. SW notch = arcade/
neighbour indentation, modeled as polygon. HEIGHT FLAG: manifest 9.0m is
class-default, incompatible with one story in photos; parapet 6.8m,
battlements 7.6m by photo proportion (awning ~3.4m divides halves).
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
 {'gersId':'4cf85307-0b21-49ee-83a7-12d1b1944590','version':1,
  'outline':[[-113.9960061,46.8697603],[-113.9957309,46.8696187],[-113.9954924,46.8700326],[-113.9957697,46.8701548],[-113.9960222,46.8699063],[-113.9960501,46.8698789],[-113.9959392,46.869822],[-113.9960061,46.8697603]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000646", "4cf85307-0b21-49ee-83a7-12d1b1944590"
PARAPET, BATT = 6.8, 7.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    n = len(pts)
    edges = [(pts[i], pts[(i+1) % n]) for i in range(n)]
    # edges: 0 SE rear, 1 east/Higgins street, 2 north/Front street,
    #        3 SW rear, 4-6 SW notch/rear
    for i, (a, bb) in enumerate(edges):
        B.wall(a, bb, PARAPET, "wall", 0, 0)
        B.strip(a, bb, 0, 0.45, "trim", 0.06)                    # concrete foundation
        B.strip(a, bb, PARAPET-0.32, PARAPET, "trim", 0.14)      # flat header cornice (cream)
        B.strip(a, bb, 3.55, 3.78, "trim", 0.09)                 # cream header band above awning
    # flat asphalt roof slab behind parapet (ear-clip via fan to centroid)
    cx = sum(p[0] for p in pts)/n; cy = sum(p[1] for p in pts)/n
    for i in range(n):
        g.triangle("roof", P([cx,cy], PARAPET-0.25), P(pts[i], PARAPET-0.25),
                   P(pts[(i+1) % n], PARAPET-0.25), normal=[0,1,0])
    # skylights over interior arcade (text) - low roof boxes, no lettering
    for (x, y) in [(-6,-4),(2,4),(-12,2)]:
        B.box("accent", x-1.6, x+1.6, y-1.0, y+1.0, PARAPET-0.25, PARAPET+0.05)

    def battlements(a, bb, count):
        """Stepped polychrome battlements + vertical cream detailing strips."""
        nn, L = B.outward(a, bb)
        for i in range(count):
            t = (i+0.5)/count
            # stepped block: wide base + narrower cap, projecting 3D boxes
            cxp = a[0]+(bb[0]-a[0])*t+nn[0]*0.12; cyp = a[1]+(bb[1]-a[1])*t+nn[1]*0.12
            yaw = math.atan2(-(bb[1]-a[1])/L, (bb[0]-a[0])/L)
            g.box("wall", [cxp, (PARAPET+BATT-0.45)/2, -cyp], [1.35, BATT-0.45-PARAPET+0.15, 0.6], yaw=yaw)
            g.box("wall", [cxp, (BATT-0.45+BATT)/2, -cyp], [0.85, 0.45, 0.6], yaw=yaw)
            g.box("trim", [cxp, BATT+0.03, -cyp], [0.95, 0.1, 0.68], yaw=yaw)
            # vertical header/stretcher strip from awning to battlement
            B.rect(a, bb, t, 0.34, 3.78, PARAPET-0.1, mat="trim", trim=False, mullions=0)
            B.rect(a, bb, t, 0.16, 3.78, PARAPET-0.1, mat="accent", trim=False, mullions=0)
    battlements(*edges[1], 9)    # east side nine (text)
    battlements(*edges[2], 6)    # north side six (text)

    def street_front(a, bb, bays=5):
        """Pilasters, storefront glass+aprons+doors, wrap-around awning."""
        nn, L = B.outward(a, bb)
        # awning: flat metal canopy slab projecting 1.35m at 3.35m + fascia
        a2 = [a[0]+nn[0]*1.35, a[1]+nn[1]*1.35]; b2 = [bb[0]+nn[0]*1.35, bb[1]+nn[1]*1.35]
        g.quad("accent", P(a,3.5), P(bb,3.5), P(b2,3.32), P(a2,3.32), u=8, v=1, normal=[0,1,0])
        B.wall(a2, b2, 3.32, "accent", 3.02, 0)                  # fascia (no lettering)
        for i in range(bays+1):                                  # pilasters at bay divisions
            t = min(0.985, max(0.015, i/bays))
            B.rect(a, bb, t, 0.62, 0.45, 3.02, mat="wall", trim=False, mullions=0)
            B.rect(a, bb, t, 0.34, 1.85, 2.2, mat="trim", trim=False, mullions=0)  # ceramic tile ~6.5ft
        for i in range(bays):
            t = (i+0.5)/bays
            if i == 2:                                           # arcade/shop entry bay
                B.door(a, bb, t, w=1.7, h0=0.12, h1=2.6, double=True, transom=True)
            else:
                B.rect(a, bb, t, L/bays-1.5, 0.85, 2.95, mullions=2)   # plate glass
                B.rect(a, bb, t, L/bays-1.5, 0.45, 0.82, mat="trim", trim=False, mullions=0)  # apron
            # glass/masonite panel above awning between battlements
            B.rect(a, bb, t, min(2.2,L/bays-2.2), 4.35, 5.35, mat="accent", mullions=1)
    street_front(*edges[1])      # east/Higgins, 5 wider bays
    street_front(*edges[2])      # north/Front, 5 bays

    # corner entrance pavilion: curved canopy drum at street corner (photo p.1)
    corner = pts[2]  # junction of edges 1 and 2
    nn1, _ = B.outward(*edges[1]); nn2, _ = B.outward(*edges[2])
    bis = [nn1[0]+nn2[0], nn1[1]+nn2[1]]; bl = math.hypot(*bis); bis = [bis[0]/bl, bis[1]/bl]
    cc = [corner[0]-bis[0]*0.6, corner[1]-bis[1]*0.6]
    g.cylinder("accent", [cc[0], 3.05, -cc[1]], 3.1, 1.55, segments=20)   # curved canopy band
    g.cylinder("roof", [cc[0], 4.6, -cc[1]], 3.25, 0.22, segments=20)
    # corner doors on both faces near corner
    B.door(edges[1][0], edges[1][1], 0.94, w=1.6, h0=0.12, h1=2.6, double=True, transom=False)
    B.door(edges[2][0], edges[2][1], 0.08, w=1.6, h0=0.12, h1=2.6, double=True, transom=False)

    # rear elevations (photo p.5): two floors on slope, multi-pane windows
    for ei in (0, 3, 5):
        a, bb = edges[ei]; nn, L = B.outward(a, bb)
        cnt = max(2, int(L//6))
        for i in range(cnt):
            t = (i+0.5)/cnt
            B.rect(a, bb, t, 1.25, 3.9, 6.0, mullions=1)         # upper multi-pane
            if i % 2 == 0:
                B.rect(a, bb, t, 1.4, 0.7, 2.2, mullions=2)      # lower fixed windows
        B.strip(a, bb, 3.35, 3.55, "trim", 0.1)                  # rear floor band/gutter line
    # steel fire escape on SE rear edge: platforms + diagonal stair steps
    a, bb = edges[0]; nn, L = B.outward(a, bb)
    yaw = math.atan2(-(bb[1]-a[1])/L, (bb[0]-a[0])/L)
    for k, t in enumerate((0.35, 0.65)):
        cxp = a[0]+(bb[0]-a[0])*t+nn[0]*0.75; cyp = a[1]+(bb[1]-a[1])*t+nn[1]*0.75
        g.box("accent", [cxp, 3.45, -cyp], [2.6, 0.12, 1.1], yaw=yaw)
        for s in range(7):
            tt = t + (s-3)*0.028
            sx = a[0]+(bb[0]-a[0])*tt+nn[0]*0.75; sy = a[1]+(bb[1]-a[1])*tt+nn[1]*0.75
            g.box("accent", [sx, 3.3-s*0.42, -sy], [0.75, 0.09, 0.95], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hammond Arcade", GERS, B,
        [0.52,0.30,0.22,1],[0.30,0.29,0.28,1],[0.16,0.20,0.22,1], PARAPET, BATT,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Irregular 1-story Art Deco polychrome brick on Overture polygon, 9 east + 6 north stepped battlements, cream header cornice/strips, pilasters w/ tile, 5+5 storefront bays w/ aprons, wrap-around metal awning, curved corner canopy, rear 2 floors on slope w/ fire escape. Parapet 6.8m/battlements 7.6m by photo proportion; manifest 9.0m class-default rejected (flagged). No generator, no photo textures, no sign lettering.",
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
        _repo / "models/montana/by-gers/4cf85307-0b21-49ee-83a7-12d1b1944590/model.gltf",
        _here.parent / "models-by-gers/4cf85307-0b21-49ee-83a7-12d1b1944590.gltf",
        _repo / "public/models/montana/90000646.gltf",
        _here / "model.gltf",
        _here / "90000646.gltf",
        _here / "4cf85307-0b21-49ee-83a7-12d1b1944590.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000646 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000646 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
