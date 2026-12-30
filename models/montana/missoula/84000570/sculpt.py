#!/usr/bin/env python3
"""MANUAL bespoke model: Forkenbrock Funeral Home (84000570).

Read nomination Section 7 (.cache-nrhp-text/84000570.txt) + viewed Photos
PDF pp.1,3,5,7, caption p.2 'south (front) facade'. NOT generic; no
photo textures.
Evidence: 2.5-story hipped-roof brick Colonial Revival, soldier-coursed
watertable, belt course at 2nd floor, large east exterior chimney through
eave with sloped pent, four hipped dormers with geometric-paned windows,
flared eaves, modillion brackets + dentilled frieze, symmetrical front:
central glass entry + sidelights under flat portico on wrought-iron posts
with iron railing above, multi-paned doors opening to portico balcony,
large fixed windows flanked by double-hung cross-paned top sash either
side, arched chapel windows at ground outer bays (photos pp.1,3),
1/1 and 3/1 double-hung elsewhere, attached porte-cochere east on iron
posts, flat roof flared eave, double full-glass doors beneath, attached
1-story rear garage 2 bays wood paneled overhead doors, truncated hipped
roof flared eave (photo p.7).
Footprint Overture GERS 3f145eac...: 14.4 x 22.0 m rotated rectangle;
front = south short edge, east = long edge. Main block modeled front
14.5 m of depth, rear garage wing behind (inference from photos/text;
OSM rectangle is the union). Height: Overture ML 6.5 m ~ eave; photo
front width/height => eave 6.8 m, ridge 9.25 m (estimate).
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
from manual_common import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'3f145eac-e391-4033-9428-f022738131cf','version':2,
  'outline':[[-113.9904328,46.8726862],[-113.9906088,46.8727358],[-113.9907188,46.8725523],[-113.9905438,46.8725028],[-113.9904328,46.8726862]]},
]
footprints.use(FOOTPRINTS)

REF = "84000570"
GERS = "3f145eac-e391-4033-9428-f022738131cf"
EAVE, RIDGE = 6.8, 9.25
WING_H = 3.6

def build():
    pts, _ = footprint(GERS)
    # pts2 SW, pts3 SE (front), pts0 NE, pts1 NW (see footprint printout)
    sw, se, ne = pts[2], pts[3], pts[0]
    ux = [se[0] - sw[0], se[1] - sw[1]]; ul = math.hypot(*ux)
    U = [ux[0] / ul, ux[1] / ul]                    # west -> east (front)
    vx = [ne[0] - se[0], ne[1] - se[1]]; vl = math.hypot(*vx)
    V = [vx[0] / vl, vx[1] / vl]                    # south -> north (depth)
    def pt(u, v):   # u across front [-7.2,7.2], v depth [-11,11]
        return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
    yaw = math.atan2(-U[1], U[0])
    main = [pt(-7.2, -11), pt(7.2, -11), pt(7.2, 3.5), pt(-7.2, 3.5)]
    wing = [pt(-7.2, 3.5), pt(7.2, 3.5), pt(7.2, 11), pt(-7.2, 11)]
    B = Builder(main + wing)
    # --- main block walls, watertable, belt course, frieze ---
    for i in range(4):
        a, b = main[i], main[(i + 1) % 4]
        B.wall(a, b, 0.95, "roof", 0.0, 0.04)       # soldier watertable base
        B.wall(a, b, EAVE, "wall", 0.95, 0.0)
        B.strip(a, b, 0.88, 1.02, "trim", 0.10)
        B.strip(a, b, 3.48, 3.66, "trim", 0.09)     # belt course 2nd floor
        B.strip(a, b, 6.28, 6.52, "trim", 0.14)     # dentilled frieze
        B.dentils(a, b, 6.02, spacing=0.55)         # modillion brackets
    # --- rear garage wing walls ---
    for i in range(4):
        a, b = wing[i], wing[(i + 1) % 4]
        if i == 0:
            continue                                # shared with main
        B.wall(a, b, WING_H, "wall", 0.0, 0.0)
        B.strip(a, b, WING_H - 0.28, WING_H - 0.06, "trim", 0.16)
    # truncated hip roof on wing
    we = [pt(-7.7, 3.2), pt(7.7, 3.2), pt(7.7, 11.5), pt(-7.7, 11.5)]
    wt = [pt(-4.6, 5.6), pt(4.6, 5.6), pt(4.6, 9.2), pt(-4.6, 9.2)]
    for i in range(4):
        a, b = we[i], we[(i + 1) % 4]; c, d = wt[(i + 1) % 4], wt[i]
        B.g.quad("roof", P(a, WING_H), P(b, WING_H), P(c, WING_H + 1.15),
                 P(d, WING_H + 1.15))
    B.roof_slab(wt, WING_H + 1.15)
    # --- main hipped roof, flared eave overhang ---
    eave = [pt(-7.95, -11.75), pt(7.95, -11.75), pt(7.95, 4.25), pt(-7.95, 4.25)]
    r1, r2 = pt(0, -6.2), pt(0, -1.2)               # ridge segment
    quads = [(eave[0], eave[1], r1), (eave[1], eave[2], r2),
             (eave[2], eave[3], r2), (eave[3], eave[0], r1)]
    # front/back slopes are triangles to ridge ends; sides trapezoids
    B.g.triangle("roof", P(eave[0], EAVE), P(eave[1], EAVE), P(r1, RIDGE))
    B.g.quad("roof", P(eave[1], EAVE), P(eave[2], EAVE), P(r2, RIDGE), P(r1, RIDGE))
    B.g.triangle("roof", P(eave[2], EAVE), P(eave[3], EAVE), P(r2, RIDGE))
    B.g.quad("roof", P(eave[3], EAVE), P(eave[0], EAVE), P(r1, RIDGE), P(r2, RIDGE))
    B.box_at(pt(0, -3.7), [0.35, 0.18, 5.2], RIDGE + 0.05, mat="roof", yaw=yaw)
    # --- four hipped dormers (front, east, west, rear) ---
    def dormer(u, v, face):
        c = pt(u, v)
        B.box_at(c, [2.15, 1.45, 1.45], EAVE + 0.88, mat="trim", yaw=yaw)
        B.g.cone("roof", [c[0], EAVE + 1.58, -c[1]], 1.35, 0.65, segments=4)
        B.window(face[0], face[1], 0.5, 1.45, EAVE + 0.32, EAVE + 1.42,
                 mullions=2, ref=[0, 0])
    dormer(0, -9.7, (pt(-1.08, -10.45), pt(1.08, -10.45)))   # front
    dormer(5.7, -3.7, (pt(6.45, -4.8), pt(6.45, -2.6)))     # east
    dormer(-5.7, -3.7, (pt(-6.45, -2.6), pt(-6.45, -4.8)))  # west
    dormer(0, 2.3, (pt(1.08, 3.05), pt(-1.08, 3.05)))        # rear
    # --- east exterior chimney through eave, sloped pent ---
    ch = pt(7.55, -8.2)
    B.box_at(ch, [0.85, 10.0, 1.45], 5.0, mat="wall", yaw=yaw)
    B.box_at(pt(7.55, -8.2), [1.1, 0.32, 1.75], 10.15, mat="trim", yaw=yaw)
    B.box_at(pt(7.9, -8.2), [0.8, 0.18, 1.9], 6.15, mat="roof", yaw=yaw)

    front = (main[0], main[1])          # t 0 west -> 1 east
    east = (main[1], main[2])           # t 0 south -> 1 north
    rear = (main[2], main[3])
    west = (main[3], main[0])           # t 0 north -> 1 south
    # --- front facade (photo p.1) ---
    B.door(*front, 0.5, w=1.7, h0=0.25, h1=2.75)
    for dt in (-0.115, 0.115):
        B.window(*front, 0.5 + dt, 0.5, 0.45, 2.75)
    B.door(*front, 0.5, w=1.5, h0=3.72, h1=5.85)   # balcony doors
    for t in (0.24, 0.76):                          # tripartite windows
        B.window(*front, t, 2.5, 1.25, 3.05, mullions=2, transom=True)
        B.window(*front, t, 2.5, 4.15, 5.95, mullions=2, transom=True)
    for t in (0.055, 0.945):                        # arched chapel windows
        B.arch(*front, t, 1.05, 0.95, 3.15, mullion=True)
        B.rect(*front, t, 1.05, 2.15, 2.24, "trim", 0.09)
    # flat portico on iron posts + railing above
    pc = pt(0, -11.95)
    B.box_at(pc, [5.6, 0.32, 2.1], 3.42, mat="trim", yaw=yaw)
    B.box_at(pc, [5.9, 0.14, 2.35], 3.62, mat="roof", yaw=yaw)
    for du in (-2.55, 2.55):
        post = pt(du, -12.75)
        B.column(post, 0.085, 0.2, 3.3, mat="accent", seg=8)
    for h in (4.15, 4.62):                          # railing rails
        B.box_at(pt(0, -12.8), [5.5, 0.06, 0.06], h, mat="accent", yaw=yaw)
    for i in range(13):
        B.column(pt(-2.6 + i * 0.433, -12.8), 0.025, 3.7, 4.62,
                 mat="accent", seg=6)
    B.steps(*front, 0.5, w=2.4, top=0.25, nsteps=2)
    # --- east facade + porte-cochere ---
    for t in (0.22, 0.48, 0.74):
        B.window(*east, t, 1.25, 4.15, 5.95, transom=True)
    for t in (0.30, 0.62):
        B.window(*east, t, 1.5, 1.25, 3.05, mullions=1)
    # porte-cochere slab projecting east at main/wing junction
    pcc = pt(9.15, 2.2)
    B.box_at(pcc, [3.9, 0.28, 5.6], 3.35, mat="trim", yaw=yaw)
    B.box_at(pcc, [4.15, 0.13, 5.85], 3.55, mat="roof", yaw=yaw)
    for dv in (-0.2, 4.6):
        B.column(pt(10.85, dv), 0.06, 0.1, 3.25, mat="accent", seg=8)
    B.door(*east, 0.93, w=1.6, h0=0.15, h1=2.6)     # doors beneath
    # --- west facade ---
    for t in (0.30, 0.58, 0.84):
        B.window(*west, t, 1.05, 4.15, 5.95)
    for t in (0.42, 0.72):
        B.window(*west, t, 1.25, 1.25, 3.05)
    # --- rear main + garage wing ---
    for t in (0.3, 0.7):
        B.window(*rear, t, 1.15, 4.15, 5.95)
    wing_east = (wing[1], wing[2])
    wing_rear = (wing[2], wing[3])
    wing_west = (wing[3], wing[0])
    for t in (0.30, 0.72):                          # 2 garage bays east
        B.door(*wing_east, t, w=2.5, h0=0.08, h1=2.55, mat="trim")
        for k in range(4):
            B.rect(*wing_east, t, 2.3, 0.55 + k * 0.5, 0.62 + k * 0.5,
                   "accent", 0.09)
    for t in (0.3, 0.7):
        B.window(*wing_rear, t, 1.4, 1.7, 2.85, mullions=3)
        B.window(*wing_west, t, 1.15, 1.5, 2.85)
    return B

def main():
    model = {"slug": REF, "name": "Forkenbrock Funeral Home",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.52, 0.33, 0.26, 1],    # brick masonry (photos)
             "roofColor": [0.36, 0.33, 0.30, 1],    # shingle hip roof
             "accentColor": [0.16, 0.19, 0.23, 1],  # glass / ironwork
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from nomination text+photos; Overture footprint 14.4x22.0m, eave 6.8m (Overture ML 6.5 approx), ridge 9.7m photo-ratio estimate, rear garage wing split inferred."}
    return write_model(model, build())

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
        _repo / "models/montana/by-gers/3f145eac-e391-4033-9428-f022738131cf/model.gltf",
        _here.parent / "models-by-gers/3f145eac-e391-4033-9428-f022738131cf.gltf",
        _repo / "public/models/montana/84000570.gltf",
        _here / "model.gltf",
        _here / "84000570.gltf",
        _here / "3f145eac-e391-4033-9428-f022738131cf.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 84000570 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 84000570 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
