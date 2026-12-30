#!/usr/bin/env python3
"""MANUAL bespoke: Carnegie Public Library / Missoula Museum of the Arts (82003174).
Read nomination S7 + Photos p.1 (caption p.2, view looking southwest).
Evidence: small neoclassical masonry, tripartite 3-bay principal (east) facade,
flanking bays paired windows, central pedimented entry, granite stair, pair of
doors, bas-relief panel, granite Doric columns paired with square pilasters,
dentilated raking cornice; buff/grey brick base on rock-faced granite ashlar,
granite water table, principal story red brick, granite/buff-grey architraves,
buff-grey entablature, galvanized cornice; second story (1913) dark grey
textured stucco, large smooth white stucco quoins; 1/1 windows w/ transoms;
hip roof; open fire-escape stair at back.
FOOTPRINT FLAG: Overture OSM polygon (28.5x37m bbox, irregular, SW jog) is the
present museum complex incl. later expansion/annex, not the 1903/1913 block
alone. Model = historic block only, 20.0m front x 14.5m deep, front rooted on
the polygon's long ESE edge (21.7m), depth inward WNW; SW jog left empty.
Heights: eave 9.0m = Overture ML height; hip ridge 11.2m by photo proportion
(manifest total 12.2m is generic pitched allowance, superseded, flagged).
Local: u SE->NE along east front, v inward WNW. Origin = front centre.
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
 {'gersId':'63e5741f-55b1-490e-9f64-642b0470e12b','version':2,
  'outline':[[-113.9925696,46.8724119],[-113.9926339,46.8723092],[-113.9924235,46.8722477],[-113.9923891,46.8723025],[-113.9924196,46.8723115],[-113.992394,46.8723524],[-113.9923726,46.8723462],[-113.9922594,46.8725268],[-113.9924502,46.8725827],[-113.992559,46.8724088],[-113.9925696,46.8724119]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82003174", "63e5741f-55b1-490e-9f64-642b0470e12b"
EU = (0.396, 0.918); EV = (-0.918, 0.396); ORIGIN = (9.8, 2.3)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, D, EAVE, RIDGE = 10.0, 14.5, 9.0, 11.2
YAW = math.atan2(-EU[1], EU[0])
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, D / 2))
    faces = {"front": S(-U, 0, U, 0), "north": S(U, 0, U, D),
             "rear": S(U, D, -U, D), "south": S(-U, D, -U, 0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)                 # red brick principal
        B.strip(seg[0], seg[1], 0, 1.35, "trim", 0.07)             # buff/grey base+granite
        B.strip(seg[0], seg[1], 1.35, 1.55, "trim", 0.13)          # water table
        B.strip(seg[0], seg[1], 5.15, 5.85, "trim", 0.16)          # buff-grey entablature
        B.strip(seg[0], seg[1], 5.85, 8.65, "accent", 0.10)       # dark grey stucco 2nd
        B.strip(seg[0], seg[1], 8.65, EAVE, "trim", 0.16)          # cornice/soffit
        # white stucco quoins: stacked blocks at both ends of each face
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for t in (0.55 / L, 1 - 0.55 / L):
            for i in range(5):
                h0 = 5.95 + i * 0.54
                B.rect(seg[0], seg[1], t, 0.95, h0, h0 + (0.34 if i % 2 else 0.44),
                       mat="trim", trim=False, mullions=0)
    f = faces["front"]
    def at(u): return (u + U) / (2 * U)
    # principal-story paired windows in flanking bays + transoms + keystones
    for u in (-7.4, -5.4, 5.4, 7.4):
        B.rect(f[0], f[1], at(u), 1.25, 2.15, 4.75, mullions=1)
        B.rect(f[0], f[1], at(u), 1.25, 4.82, 5.08, mat="accent", trim=False, mullions=1)
        B.rect(f[0], f[1], at(u), 0.3, 4.95, 5.3, mat="trim", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 0.95, 0.35, 1.1, mullions=1)    # basement
    # second-story windows (paired over flanks, one centre over pediment)
    for u in (-7.4, -5.4, 0, 5.4, 7.4):
        B.rect(f[0], f[1], at(u), 1.15, 6.35, 8.25, mat="accent", mullions=1)
    # --- pedimented entry portico projecting ESE ---
    for u in (-1.75, 1.75):                                        # granite Doric columns
        c = T(u, -1.25); B.column(c[0], c[1], 1.55, 5.15, r=0.24, mat="trim")
        B.rect(f[0], f[1], at(u), 0.55, 1.55, 5.15, mat="trim", trim=False, mullions=0)  # pilasters
    # portico entablature slab + pediment triangle (dentil row under raking cornice)
    c = T(0, -0.62); g.box("trim", [c[0], 5.5, -c[1]], [4.7, 0.7, 1.5], yaw=YAW)
    for i in range(13):
        u = -2.1 + i * 0.35
        B.rect(S(-2.35, -1.38, 2.35, -1.38)[0], S(-2.35, -1.38, 2.35, -1.38)[1],
               (u + 2.35) / 4.7, 0.16, 5.18, 5.42, mat="trim", trim=False, mullions=0)
    a, bb, apex = T(-2.35, -1.38), T(2.35, -1.38), T(0, -1.38)
    g.triangle("trim", P(a, 5.85), P(bb, 5.85), P(apex, 6.95))
    a2, b2, ap2 = T(-2.35, -0.1), T(2.35, -0.1), T(0, -0.1)
    g.triangle("trim", P(b2, 5.85), P(a2, 5.85), P(ap2, 6.95))
    B.roof_quad("roof", (a, 5.9), (apex, 7.0), (ap2, 7.0), (a2, 5.9))
    B.roof_quad("roof", (apex, 7.0), (bb, 5.9), (b2, 5.9), (ap2, 7.0))
    B.door(f[0], f[1], 0.5, w=1.9, h0=1.55, h1=4.35, double=True, transom=False)
    B.rect(f[0], f[1], 0.5, 1.9, 4.5, 5.05, mat="trim", trim=False, mullions=2)  # bas-relief
    B.steps(f[0], f[1], 0.5, w=3.4, top=1.55, n=6)
    # north + south sides: 2 principal + 2 second + basement (photo p.1 north)
    for name in ("north", "south"):
        seg = faces[name]
        for v in (4.2, 9.3):
            t = v / D if name == "north" else 1 - v / D
            B.rect(seg[0], seg[1], t, 1.2, 2.15, 4.75, mullions=1)
            B.rect(seg[0], seg[1], t, 1.1, 6.35, 8.25, mat="accent", mullions=1)
            B.rect(seg[0], seg[1], t, 0.9, 0.35, 1.1, mullions=1)
    # rear (west): windows, door, open fire-escape stair (text)
    r = faces["rear"]
    for u in (-6.5, -2.2, 2.2, 6.5):
        t = (U - u) / (2 * U)
        B.rect(r[0], r[1], t, 1.15, 2.15, 4.6, mullions=1)
        B.rect(r[0], r[1], t, 1.05, 6.35, 8.1, mat="accent", mullions=1)
    B.door(r[0], r[1], 0.5, w=1.1, h0=0.2, h1=2.6, transom=False)
    for i in range(10):                                            # fire escape flight
        c = T(-4.5 + i * 0.42, D + 0.75)
        g.box("accent", [c[0], 5.3 - i * 0.42, -c[1]], [0.45, 0.09, 0.95], yaw=YAW)
    c = T(0.2, D + 0.75); g.box("accent", [c[0], 5.55, -c[1]], [2.2, 0.1, 0.95], yaw=YAW)
    # hip roof: eave rect -> ridge along u
    e = [T(-U - 0.3, -0.3), T(U + 0.3, -0.3), T(U + 0.3, D + 0.3), T(-U - 0.3, D + 0.3)]
    r0, r1 = T(-4.8, D / 2), T(4.8, D / 2)
    B.roof_quad("roof", (e[0], EAVE), (e[1], EAVE), (r1, RIDGE), (r0, RIDGE))
    B.roof_quad("roof", (e[2], EAVE), (e[3], EAVE), (r0, RIDGE), (r1, RIDGE))
    g.triangle("roof", P(e[1], EAVE), P(e[2], EAVE), P(r1, RIDGE))
    g.triangle("roof", P(e[3], EAVE), P(e[0], EAVE), P(r0, RIDGE))
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Carnegie Public Library", GERS, B,
      [0.52, 0.26, 0.20, 1], [0.30, 0.29, 0.28, 1], [0.23, 0.24, 0.26, 1], EAVE, RIDGE,
      "Manual bespoke from S7+Photo p.1 viewed (looking SW). Red-brick principal story, dark-grey stucco 1913 second story with white quoins, pedimented Doric entry, hip roof eave 9.0m (Overture ML) ridge 11.2m photo proportion. Footprint is present museum complex incl later expansion - model is 20x14.5m historic block on ESE edge, SW jog empty (flagged). No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/63e5741f-55b1-490e-9f64-642b0470e12b/model.gltf",
        _here.parent / "models-by-gers/63e5741f-55b1-490e-9f64-642b0470e12b.gltf",
        _repo / "public/models/montana/82003174.gltf",
        _here / "model.gltf",
        _here / "82003174.gltf",
        _here / "63e5741f-55b1-490e-9f64-642b0470e12b.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 82003174 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 82003174 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
