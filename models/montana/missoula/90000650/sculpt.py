#!/usr/bin/env python3
"""MANUAL bespoke model: Labor Temple, Missoula (90000650).

Read nomination Section 7 (.cache-nrhp-text/90000650.txt) and viewed
Photos PDF pp.1 (front, view NE), 3 (west side, view ESE, service station
in front) (cache-first, no NPS fetch). No generic generator, no photo
textures.
Evidence: rectangular three-story brick Prairie Commercial building, five
front bays, projecting molded metal cornice with large modillions, brick
pilasters with terra-cotta/molded-metal capitals between upstairs bays,
street-level brick pilasters, remodeled street bays infilled glass block
+ narrow brick with header sills/aprons, anodized metal doors/windows,
perpendicular "Union Hall" sign; upstairs front openings glass-block
infilled; west side stepped parapet, low-fire stretcher-bond brick,
second/third-floor 1-over-1 (west upstairs also 1-over-4) double-hung
windows with three-tiered header relief arches, painted "Labor Temple"
sign at top of west wall over faded Murphy Motors sign; rear brick,
second-floor header-arch windows brick-filled, first-floor centered
recessed wood entry flanked by large paneled entry (east) and recessed
door + two grated 1-over-1 windows (west).
Photos add: front upper glass-block panels narrow-wide-wide-wide-narrow
each with small square window low-center, capitals as light blocks under
cornice, parapet above cornice; ground glass panels, center door, right
entry with canopy + storefront, far-right tall glazed door; west wall
long, stepped parapet falling to rear, arched upper windows.
FOOTPRINT MISMATCH (major, flagged): Overture polygon is a merged
commercial block ~98 x 63 m (28 vertices), not this building. Model is
the inferred Labor Temple segment only: 14 m frontage on the block's
south (E. Main) edge centered where the NRHP point (-113.992399,
46.870781) projects onto that edge (~17 m behind facade, mid-depth),
30 m deep to the rear. Segment position/depth are inference from NRHP
point + photo proportions, coordinator review needed. Local u=SE along
Main, v=NE depth, u -7..7, v 0..30; origin at front-center projection.
Overture height 7.76 m is below cornice/parapet; cornice 8.2 m, parapet
9.2 m by photo proportion (front width:height ~1.55:1 in p.1).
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'7fe9e72a-ebcb-4df1-970c-3d5316e13663','version':2,
  'outline':[[-113.9917572,46.8707386],[-113.9917321,46.8707777],[-113.9917789,46.8707917],[-113.9917669,46.8708105],[-113.9918063,46.8708222],[-113.9917966,46.8708373],[-113.9919077,46.8708705],[-113.9921287,46.8709366],[-113.992228,46.8709663],[-113.9924743,46.8710399],[-113.9925113,46.8709821],[-113.9925646,46.8709981],[-113.9926233,46.8710156],[-113.992726,46.8710463],[-113.9928404,46.8710805],[-113.9929312,46.8709385],[-113.9929917,46.8708438],[-113.9930148,46.8708078],[-113.9929756,46.8707961],[-113.9927977,46.8707429],[-113.9926857,46.8707095],[-113.9923401,46.8706061],[-113.9921191,46.8705401],[-113.9920069,46.8705065],[-113.9919982,46.8705187],[-113.9918624,46.8707326],[-113.9918241,46.8707211],[-113.991804,46.8707525],[-113.9917572,46.8707386]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "90000650", "7fe9e72a-ebcb-4df1-970c-3d5316e13663"
CORNICE, PARAPET = 8.2, 9.2
U = (0.921, -0.390)    # SE along E. Main (block south edge, -23 deg)
V = (0.390, 0.921)     # NE into block
ORIGIN = (-8.7, -17.2)  # NRHP point projected to south edge, plan metres

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i + 1], -a[i + 2]
                if key == "positions":
                    a[i] = ORIGIN[0] + u * U[0] + v * V[0]
                    a[i + 2] = -(ORIGIN[1] + u * U[1] + v * V[1])
                else:
                    a[i] = u * U[0] + v * V[0]
                    a[i + 2] = -(u * U[1] + v * V[1]); a[i + 1] = h

def glass_panel(B, a, b, t, w, h0, h1):
    """Glass-block infill panel (trim) with small square window (p.1)."""
    B.rect(a, b, t, w, h0, h1, mat="trim", trim=False, mullions=0)
    n, L = B.outward(a, b)
    for i in range(1, 4):
        hh = h0 + (h1 - h0) * i / 4
        B.poly(a, b, t, w, [(-0.5, hh), (0.5, hh), (0.5, hh + 0.04),
                             (-0.5, hh + 0.04)], "accent", 0.085)
    B.rect(a, b, t, 0.72, h0 + 0.5, h0 + 1.15, mat="accent")

def build():
    pts, _b = footprint(GERS)   # merged block; segment inferred (docstring)
    loc = [[-7, 0], [7, 0], [7, 30], [-7, 30]]
    B = Builder(loc); g = B.g
    front = (loc[0], loc[1]); east = (loc[1], loc[2])
    rear = (loc[2], loc[3]); west = (loc[3], loc[0])
    B.wall(front[0], front[1], PARAPET, "wall")
    B.wall(east[0], east[1], 8.65, "wall")
    B.wall(rear[0], rear[1], 8.1, "wall")
    for (v0, v1, h) in ((0, 10, PARAPET), (10, 20, 8.65), (20, 30, 8.1)):
        B.wall([-7, v1], [-7, v0], h, "wall")
    B.box("roof", -6.8, 6.8, 0.2, 29.8, PARAPET - 0.55, PARAPET - 0.45)
    # stepped parapet caps: front full, west stepping down to rear (p.3)
    B.strip(front[0], front[1], PARAPET - 0.35, PARAPET, "wall", 0.12)
    for (v0, v1, h) in ((0, 10, PARAPET), (10, 20, 8.65), (20, 30, 8.1)):
        a, b = [-7, v1], [-7, v0]
        B.strip(a, b, h - 0.3, h, "wall", 0.12)
    # projecting metal cornice + modillions, front (text + p.1)
    B.strip(front[0], front[1], CORNICE - 0.42, CORNICE, "trim", 0.34)
    for i in range(22):
        B.rect(front[0], front[1], (i + 0.5) / 22, 0.22, CORNICE - 0.72,
               CORNICE - 0.42, mat="trim", trim=False, mullions=0)
    # front five bays: pilasters + terra-cotta capitals, glass panels
    bays = [(-5.6, 1.7), (-2.8, 2.3), (0.0, 2.3), (2.8, 2.3), (5.6, 1.7)]
    for u in (-6.85, -4.2, -1.4, 1.4, 4.2, 6.85):
        t = (u + 7) / 14
        B.rect(front[0], front[1], t, 0.62, 0.0, CORNICE - 0.42,
               mat="wall", trim=False, mullions=0)
        B.poly(front[0], front[1], t, 0.9,
               [(-0.5, CORNICE - 1.05), (0.5, CORNICE - 1.05),
                (0.5, CORNICE - 0.68), (-0.5, CORNICE - 0.68)], "trim", 0.14)
    for u, w in bays:
        glass_panel(B, front[0], front[1], (u + 7) / 14, w, 4.35, 7.55)
    # ground floor: glass panels + brick aprons, center door, right entry
    for u, w in bays[:2]:
        glass_panel(B, front[0], front[1], (u + 7) / 14, w, 1.15, 3.75)
        B.rect(front[0], front[1], (u + 7) / 14, w, 0.0, 1.15,
               mat="accent", trim=False, mullions=0)
    B.door(front[0], front[1], 0.5, w=1.05, h0=0.05, h1=2.9, transom=True)
    B.rect(front[0], front[1], 0.70, 2.3, 3.05, 3.75, mat="trim",
           trim=False, mullions=0)
    B.door(front[0], front[1], 0.68, w=1.15, h0=0.05, h1=2.85, transom=False)
    B.rect(front[0], front[1], 0.80, 1.0, 0.4, 2.85, mat="accent")
    B.box("trim", 2.2, 5.6, -0.95, 0.0, 2.95, 3.12)          # entry canopy
    B.rect(front[0], front[1], 0.90, 1.35, 0.05, 3.75, mat="accent", mullions=1)
    # perpendicular Union Hall blade sign (no lettering geometry)
    B.box("trim", 4.85, 5.0, -1.15, -0.15, 3.6, 4.7)
    # west side: two rows header-arch windows, some brick-filled; sign panel
    for i, v in enumerate((4.5, 9.5, 14.5, 19.5, 24.5)):
        t = (30 - v) / 30
        for h0 in (4.15, 6.35):
            if (i + int(h0)) % 3 == 0:
                B.arch(west[0], west[1], t, 0.95, h0, h0 + 1.65, mat="wall")
            else:
                B.arch(west[0], west[1], t, 0.95, h0, h0 + 1.65)
    B.rect(west[0], west[1], 0.905, 4.6, 7.95, 8.95, mat="accent",
           trim=False, mullions=0)                            # painted sign
    B.rect(west[0], west[1], 0.905, 4.6, 7.35, 7.9, mat="wall",
           trim=False, mullions=0)                            # faded sign
    for v in (6.0, 16.0, 26.0):
        B.rect(west[0], west[1], (30 - v) / 30, 0.9, 1.3, 2.9, mat="accent")
    # east party wall: sparse rear windows
    for v in (20.0, 26.0):
        B.rect(east[0], east[1], v / 30, 0.9, 4.4, 6.0, mat="accent")
    # rear: brick-filled arched windows, three entries (text)
    for t in (0.22, 0.5, 0.78):
        B.arch(rear[0], rear[1], t, 1.0, 5.6, 7.35, mat="wall")
    B.door(rear[0], rear[1], 0.5, w=1.0, h0=0.1, h1=2.7, transom=False)
    B.rect(rear[0], rear[1], 0.24, 2.0, 0.1, 3.1, mat="accent", trim=False,
           mullions=0)
    B.door(rear[0], rear[1], 0.78, w=0.95, h0=0.1, h1=2.7, transom=False)
    for t in (0.88, 0.96):
        B.rect(rear[0], rear[1], t, 0.7, 1.2, 2.7, mat="accent")
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Labor Temple", GERS, B,
                wall=[0.46, 0.29, 0.22, 1],       # low-fire stretcher brick
                roof=[0.38, 0.37, 0.35, 1],
                accent=[0.17, 0.20, 0.23, 1],
                eave=CORNICE, total=PARAPET,
                note="Manual model from nomination Section 7 + Photos pp.1,3; "
                     "cornice 8.2m/parapet 9.2m by photo proportion (Overture "
                     "7.76m below cornice). MAJOR footprint mismatch: Overture "
                     "polygon is merged 98x63m block; model is inferred 14x30m "
                     "Labor Temple segment at NRHP-point projection on south edge.",
                texture="brick")

if __name__ == "__main__":
    main()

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
        _repo / "models/montana/by-gers/7fe9e72a-ebcb-4df1-970c-3d5316e13663/model.gltf",
        _here.parent / "models-by-gers/7fe9e72a-ebcb-4df1-970c-3d5316e13663.gltf",
        _repo / "public/models/montana/90000650.gltf",
        _here / "model.gltf",
        _here / "90000650.gltf",
        _here / "7fe9e72a-ebcb-4df1-970c-3d5316e13663.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000650 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000650 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
