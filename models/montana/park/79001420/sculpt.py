#!/usr/bin/env python3
"""MANUAL bespoke: Urbach Cabin (79001420), 9th Street Island, Livingston, c.1889.
Read nomination text + Photos pp.1,3 (captions pp.2,4: front elevation
looking southeast Photo #51; side elevation looking southwest Photo #52).
Evidence: '1-1/2-story log structure built of hand-hewn timbers laid
horizontally and chinked with cement', 'rectangular building (about
16' x 24')', 'simple gable roof out of which projects a single, central
brick chimney', 'central door (on the long side) and four-over-four sash
windows on either side of the door', dovetail end notching, low undressed
fieldstone foundation, milled-lumber casings/soffits, 'at the back is a
1-story addition, covered in tar-paper'. Photos: steep shingle gable,
log courses with light chinking, gable-end window, flat/shed-roof rear
addition extending beyond NE gable in side view.
Principal facade = NW long side (front elevation looking SE, caption),
so long axis runs NE-SW, gable ends NE/SW, rear addition SE.
FOOTPRINT FLAG (MAJOR): Overture/Esri polygon is 4.9 x 21.8m - width
matches 16ft but length is ~3x the 24ft cabin and its long axis runs
NNW-SSE, conflicting with the captioned front. Model is the evidence
form (7.3 x 4.9m + rear addition) centered on the footprint centroid;
match was already low-confidence/provisional in manifest.
Heights: eave 2.7m, ridge 5.0m (steep ~43deg over 4.9m width, photo),
chimney to 5.9m. Overture ML 3.70m / manifest total 7.16m not used.
Local: u NE along front, v NW toward front.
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
 {'gersId':'1349eb8c-1ff2-4a8a-966f-6e05a39e82fd','version':5,
  'outline':[[-110.562825,45.646691],[-110.562764,45.646701],[-110.562831,45.646893],[-110.562892,45.646883],[-110.562825,45.646691]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001420", "1349eb8c-1ff2-4a8a-966f-6e05a39e82fd"
EAVE, RIDGE, CHIM = 2.7, 5.0, 5.9
EU = (0.7071, 0.7071); EV = (-0.7071, 0.7071)  # u NE, v NW
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    U, V = 3.66, 2.44  # half length 24ft, half width 16ft
    front = (T(-U, V), T(U, V)); back = (T(U, -V), T(-U, -V))
    ne = (T(U, V), T(U, -V)); sw = (T(-U, -V), T(-U, V))
    for seg in (front, back, ne, sw):
        B.wall(seg[0], seg[1], EAVE, "wall", 0.35, 0)       # log walls
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.07)      # fieldstone foundation
        # cement chinking lines between log courses (geometry strips)
        h = 0.62
        while h < EAVE - 0.1:
            B.strip(seg[0], seg[1], h, h+0.055, "trim", 0.025)
            h += 0.34
    # dovetail corner notching: alternating protruding log ends
    for cu, cv in [(-U, V), (U, V), (U, -V), (-U, -V)]:
        for i in range(6):
            c = T(cu, cv)
            g.box("wall", [c[0], 0.55+i*0.37, -c[1]],
                  [0.42, 0.24, 0.42] if i % 2 else [0.34, 0.24, 0.5], yaw=yaw)
    # steep shingle gable, ridge NE-SW, overhanging eaves/soffits
    B.roof_quad("roof", (T(-U-0.35, V+0.45), EAVE), (T(U+0.35, V+0.45), EAVE),
                (T(U+0.35, 0), RIDGE), (T(-U-0.35, 0), RIDGE))
    B.roof_quad("roof", (T(U+0.35, -V-0.45), EAVE), (T(-U-0.35, -V-0.45), EAVE),
                (T(-U-0.35, 0), RIDGE), (T(U+0.35, 0), RIDGE))
    for u in (-U, U):  # log gable triangles
        g.triangle("wall", P(T(u, -V), EAVE), P(T(u, V), EAVE), P(T(u, 0), RIDGE))
        # chinking lines in gable
        seg = (T(u, -V), T(u, V))
        for h, w in [(3.15, 3.4), (3.65, 2.3), (4.15, 1.2)]:
            B.rect(seg[0], seg[1], 0.5, w, h, h+0.055, mat="trim", trim=False, mullions=0)
    # central brick chimney at ridge
    c = T(0, 0)
    g.box("accent", [c[0], (RIDGE-0.6+CHIM)/2, -c[1]], [0.72, CHIM-RIDGE+0.6, 0.72], yaw=yaw)
    g.box("trim", [c[0], CHIM-0.08, -c[1]], [0.9, 0.16, 0.9], yaw=yaw)
    # front (NW): central door, 4/4 sash either side (text + photo #51)
    B.door(front[0], front[1], 0.5, w=0.95, h0=0.38, h1=2.35, transom=False)
    B.rect(front[0], front[1], 0.5, 0.62, 1.55, 2.2, mat="accent", trim=False, mullions=0)
    B.strip(front[0], front[1], EAVE-0.12, EAVE+0.04, "trim", 0.30)  # milled soffit/fascia
    B.strip(back[0], back[1], EAVE-0.12, EAVE+0.04, "trim", 0.30)
    B.steps(front[0], front[1], 0.5, w=1.5, top=0.38, n=2)
    for t in (0.22, 0.78):
        B.rect(front[0], front[1], t, 0.85, 1.05, 2.25, mullions=1)
    # gable ends: NE window (photo #52), SW window inferred, small loft lights
    B.rect(ne[0], ne[1], 0.5, 0.8, 1.0, 2.15, mullions=1)
    B.rect(ne[0], ne[1], 0.5, 0.55, 3.3, 4.1, mullions=0)
    B.rect(sw[0], sw[1], 0.5, 0.8, 1.0, 2.15, mullions=1)
    B.rect(sw[0], sw[1], 0.5, 0.55, 3.3, 4.1, mullions=0)
    # back (SE): two sash windows flanking rear addition
    for t in (0.16, 0.84):
        B.rect(back[0], back[1], t, 0.8, 1.05, 2.2, mullions=1)
    # rear 1-story tar-paper addition (SE), shed roof sloping down to back
    au0, au1, av = -2.5, 2.5, -V-2.3
    add_faces = [(T(au0, av), T(au1, av)), (T(au1, av), T(au1, -V)),
                 (T(au0, -V), T(au0, av))]
    for seg in add_faces:
        B.wall(seg[0], seg[1], 2.15, "accent", 0, 0)   # dark tar-paper
        B.strip(seg[0], seg[1], 0, 0.3, "trim", 0.05)
    B.roof_quad("roof", (T(au0-0.2, av-0.2), 2.15), (T(au1+0.2, av-0.2), 2.15),
                (T(au1+0.2, -V+0.1), 2.55), (T(au0-0.2, -V+0.1), 2.55))
    B.rect(add_faces[0][0], add_faces[0][1], 0.3, 0.75, 0.95, 1.9, mullions=1)
    B.door(add_faces[0][0], add_faces[0][1], 0.72, w=0.9, h0=0.15, h1=2.0, transom=False)
    B.rect(add_faces[1][0], add_faces[1][1], 0.5, 0.7, 0.95, 1.85, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Urbach Cabin", GERS, B,
        [0.42, 0.32, 0.22, 1], [0.45, 0.40, 0.35, 1], [0.30, 0.20, 0.16, 1],
        EAVE, CHIM,
        "Manual bespoke from nomination text + Photos #51/#52 viewed. 1.5-story hand-hewn log "
        "cabin 24x16ft evidence form centered on footprint centroid (Overture polygon 4.9x21.8m "
        "is ~3x too long and axis conflicts captioned NW front - major mismatch flagged), steep "
        "shingle gable ridge 5.0m, central brick chimney 5.9m, cement chinking, dovetail corners, "
        "fieldstone foundation, central NW door with 4/4 sash either side, rear tar-paper addition. "
        "No generator, no photo textures.",
        texture="clapboard")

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
        _repo / "models/montana/by-gers/1349eb8c-1ff2-4a8a-966f-6e05a39e82fd/model.gltf",
        _here.parent / "models-by-gers/1349eb8c-1ff2-4a8a-966f-6e05a39e82fd.gltf",
        _repo / "public/models/montana/79001420.gltf",
        _here / "model.gltf",
        _here / "79001420.gltf",
        _here / "1349eb8c-1ff2-4a8a-966f-6e05a39e82fd.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001420 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001420 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
