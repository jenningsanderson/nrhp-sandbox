#!/usr/bin/env python3
"""MANUAL bespoke: Model Laundry and Apartments (90000657), 1909/1915,
131 W. Alder St., Missoula (Dorothy Apartments). Read S7 + Photos pp.1,3.
Evidence: rectangular two-story stretcher-bond brick Western Commercial,
flat roof, wooden cornice; wood double-hung 8-over-1 and 1-over-1;
projecting two-story rear stairway added 1931; overhanging wooden cornice
with brick dentilation under eaves; horizontal brick frieze, inset
ornamentation over two raised stretcher belt courses; upstairs 1-over-1
with continuous rusticated sandstone sill; first floor two major bays --
east bay four 8-over-1 windows in a band (early-1930s storefront infill),
entry bay wood casements + wood door full-length window, flanking
multi-light panels, screened fixed transom, fixed canopy (wood 1x10,
moulded metal cornice) suspended by chains anchored in facade.
Side: full-length brick pilasters toward north/south ends, 1-over-1
windows sandstone sills, frieze runs length of west side, three basement
window wells in sidewalk (front well concrete stair, alternating header/
stretcher arches; glass blocks between wells).
Rear: exterior three-story square brick chimney above roofline, 3-tier
header relief arches over 1-over-1 windows flanking central wood door,
two-story porch with Z-shaped wooden stair enclosed by stucco walls
projecting from rear, outside concrete stair to rear basement entry.
Photos: p.1 front -- 3 upstairs windows, continuous sill, frieze/cornice,
entry+canopy left, 4-window band right under plain light panel, brick
below band, 1-story neighbour left (not subject); p.3 rear/side -- very
tall square chimney, stucco rear porch/stair right, long side with regular
windows receding left, street along side.
FOOTPRINT: Overture polygon 9.0 m front (SSW) x 34 m deep -- narrow
frontage matches 3-bay front; used as-is. Join confidence low/provisional
in manifest, name 'The Dorothy' matches Dorothy Apartments. Rear porch
projects beyond footprint as described, flagged. Orientation note: text
places entry west / 4-window bay east and detailed side west; modelled so.
HEIGHTS: Overture area-default 5.0 m rejected for two stories + cornice;
eave/cornice 7.6 m by photo proportion, parapet 7.9 m, chimney 11.6 m
(three-story, photo p.3). Flagged estimate.
Local frame: u along front W->E, v inward NNE, origin front SW corner.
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
 {'gersId':'5f6333bc-6954-41cc-b0b6-948d376a9793','version':1,
  'outline':[[-113.9938486,46.8750257],[-113.9937406,46.874993],[-113.9935596,46.875273],[-113.9936676,46.8753057],[-113.9938486,46.8750257]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "90000657", "5f6333bc-6954-41cc-b0b6-948d376a9793"
EAVE, TOTAL = 7.6, 7.9

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    # pts: front-W, front-E, rear-E, rear-W (rotated rectangle)
    O, C = pts[0], pts[1]
    L = math.hypot(C[0]-O[0], C[1]-O[1])
    EU = ((C[0]-O[0])/L, (C[1]-O[1])/L); EV = (-EU[1], EU[0])
    W = L
    DEP = (pts[3][0]-O[0])*EV[0] + (pts[3][1]-O[1])*EV[1]
    def T(u, v): return [O[0]+u*EU[0]+v*EV[0], O[1]+u*EU[1]+v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    yaw = math.atan2(-EU[1], EU[0])
    faces = {"front": S(0, 0, W, 0), "east": S(W, 0, W, DEP),
             "rear": S(W, DEP, 0, DEP), "west": S(0, DEP, 0, 0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], TOTAL, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)          # concrete foundation
        B.strip(seg[0], seg[1], 3.55, 3.78, "wall", 0.09)       # floor belt course
    # flat asphalt roof behind parapet
    a, bb, cc, d = T(0.35, 0.35), T(W-0.35, 0.35), T(W-0.35, DEP-0.35), T(0.35, DEP-0.35)
    g.quad("roof", P(a, TOTAL-0.18), P(bb, TOTAL-0.18), P(cc, TOTAL-0.18), P(d, TOTAL-0.18),
           u=3, v=10, normal=[0, 1, 0])
    # overhanging wooden cornice (front + west, plainer elsewhere) + dentils
    for name in ("front", "west"):
        seg = faces[name]
        B.strip(seg[0], seg[1], EAVE-0.42, EAVE-0.10, "wall", 0.16)   # dentil band backing
        n = max(6, int(math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])/0.45))
        for i in range(n):                                             # brick dentilation
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.20, EAVE-0.40, EAVE-0.14,
                   mat="wall", trim=False, mullions=0)
        # cornice slab
        if name == "front":
            a, bb, cc, d = T(-0.45, -0.55), T(W+0.45, -0.55), T(W+0.45, 0.25), T(-0.45, 0.25)
        else:
            a, bb, cc, d = T(-0.55, -0.2), T(0.25, -0.2), T(0.25, DEP+0.2), T(-0.55, DEP+0.2)
        g.quad("trim", P(a, EAVE), P(bb, EAVE), P(cc, EAVE), P(d, EAVE), u=4, v=1, normal=[0, 1, 0])
        g.quad("trim", P(a, EAVE-0.14), P(bb, EAVE-0.14), P(cc, EAVE-0.14), P(d, EAVE-0.14), u=4, v=1)
    for name in ("east", "rear"):
        B.strip(faces[name][0], faces[name][1], EAVE-0.35, EAVE, "wall", 0.12)
    # inset frieze over two belt courses: front + west
    for name in ("front", "west"):
        seg = faces[name]
        B.strip(seg[0], seg[1], 6.55, 6.72, "wall", 0.10)
        B.strip(seg[0], seg[1], 6.72, 7.12, "wall", 0.05)
        B.strip(seg[0], seg[1], 7.12, 7.28, "wall", 0.10)
        length = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        n = max(3, int(length/2.6))
        for i in range(n):                      # inset ornament panels
            B.poly(seg[0], seg[1], (i+0.5)/n, 1.5,
                   [(-.5, 6.78), (.5, 6.78), (.5, 7.06), (-.5, 7.06)], "trim", 0.075)
    f = faces["front"]
    def at(u): return u/W
    # upstairs front: 3 one-over-one, continuous rusticated sill
    B.strip(f[0], f[1], 4.62, 4.82, "trim", 0.11)
    for u in (1.7, 4.5, 7.3):
        B.rect(f[0], f[1], at(u), 1.18, 4.82, 6.42, mullions=0)
        B.poly(f[0], f[1], at(u), 1.25, [(-.5, 6.42), (.5, 6.42), (.5, 6.62), (-.5, 6.62)], "wall", 0.09)
    # ground east bay: four 8-over-1 in a band, light panel above, brick below
    B.poly(f[0], f[1], at(6.55), 4.7, [(-.5, 3.02), (.5, 3.02), (.5, 3.52), (-.5, 3.52)], "trim", 0.08)
    for i in range(4):
        u = 4.85 + i*1.14
        B.rect(f[0], f[1], at(u), 0.98, 1.05, 2.95, mullions=1)
        for k in (1, 2, 3):                    # 8-light upper sash hint
            h = 2.05 + k*0.22
            B.poly(f[0], f[1], at(u), 0.98, [(-.5, h-.025), (.5, h-.025), (.5, h+.025), (-.5, h+.025)], "trim", 0.09)
    B.strip(f[0], f[1], 0.55, 0.92, "wall", 0.07)
    # entry bay (west): door, sidelights, multi-light transom, chain canopy
    B.door(f[0], f[1], at(1.75), w=1.05, h0=0.12, h1=2.55, transom=False)
    for du in (-0.95, 0.95):
        B.rect(f[0], f[1], at(1.75+du), 0.62, 0.35, 2.55, mullions=1)
    B.rect(f[0], f[1], at(1.75), 2.7, 3.02, 3.52, mullions=5)   # screened transom
    # canopy slab + moulded edge + chains (segmented diagonals)
    a, bb, cc, d = T(0.05, -1.65), T(3.60, -1.65), T(3.60, 0.05), T(0.05, 0.05)
    g.quad("trim", P(a, 2.82), P(bb, 2.82), P(cc, 2.92), P(d, 2.92), u=3, v=1)
    g.quad("accent", P(a, 2.70), P(bb, 2.70), P(cc, 2.80), P(d, 2.80), u=3, v=1)
    for u in (0.45, 3.15):
        for i in range(5):
            p = T(u, -1.25 + i*0.30)
            g.box("accent", [p[0], 2.95+i*0.22, -p[1]], [0.09, 0.09, 0.36], yaw=yaw)
    # ---- WEST side: pilasters, frieze (above), regular windows, wells ----
    west = faces["west"]                        # rear -> front
    def atv(v): return 1 - v/DEP                # v from front
    for v in (2.2, DEP-2.2):                    # full-length pilasters
        B.poly(west[0], west[1], atv(v), 0.95,
               [(-.5, 0.4), (.5, 0.4), (.5, 6.55), (-.5, 6.55)], "wall", 0.15)
    for v in (4.8, 8.6, 12.4, 16.2, 20, 23.8, 27.6, 31.2):
        B.rect(west[0], west[1], atv(v), 1.12, 4.80, 6.42, mullions=0)
    for v in (6.5, 11, 15.5, 20, 24.5, 29):
        B.rect(west[0], west[1], atv(v), 1.12, 1.25, 3.05, mullions=0)
    for v in (4.5, 9.5, 14.5):                  # basement window wells (hint)
        B.rect(west[0], west[1], atv(v), 0.9, 0.18, 0.95, mullions=0)
    # ---- EAST side: party wall, sparse rear windows ----
    east = faces["east"]
    for v in (20, 26, 31):
        B.rect(east[0], east[1], v/DEP, 1.0, 4.85, 6.35, mullions=0)
    for v in (24, 30):
        B.rect(east[0], east[1], v/DEP, 1.0, 1.35, 2.95, mullions=0)
    # ---- REAR: chimney, porch/stair, door + arched windows ----
    r = faces["rear"]                           # east -> west
    def atr(u): return 1 - u/W
    B.door(r[0], r[1], atr(4.5), w=1.1, h0=0.35, h1=2.7, transom=False)
    for u in (1.8, 7.2):
        for (h0, h1) in [(1.35, 2.95), (4.85, 6.35)]:
            B.rect(r[0], r[1], atr(u), 1.0, h0, h1, mullions=0)
            for k in range(3):                  # 3-tier header relief arch
                h = h1 + 0.08 + k*0.16
                B.poly(r[0], r[1], atr(u), 1.35-k*0.2,
                       [(-.5, h), (.5, h), (.5, h+0.12), (-.5, h+0.12)], "wall", 0.09)
    B.steps(r[0], r[1], atr(4.5), w=1.6, top=0.35, n=2)
    # three-story square brick chimney, exterior rear (photo p.3)
    cp = T(6.1, DEP+0.45)
    g.box("wall", [cp[0], 5.8, -cp[1]], [1.35, 11.6, 1.15], yaw=yaw)
    g.box("trim", [cp[0], 11.72, -cp[1]], [1.3, 0.24, 1.2], yaw=yaw)
    g.box("accent", [cp[0], 11.95, -cp[1]], [0.7, 0.25, 0.6], yaw=yaw)
    # two-story stucco rear porch / Z stair enclosure (1931), east half rear
    for seg in [S(4.9, DEP+2.6, 8.9, DEP+2.6), S(8.9, DEP+2.6, 8.9, DEP),
                S(4.9, DEP, 4.9, DEP+2.6)]:
        B.wall(seg[0], seg[1], 6.3, "trim", 0, 0)
    a, bb, cc, d = T(4.65, DEP+2.85), T(9.15, DEP+2.85), T(9.15, DEP-0.1), T(4.65, DEP-0.1)
    g.quad("roof", P(a, 6.55), P(bb, 6.55), P(cc, 6.85), P(d, 6.85), u=3, v=2)
    seg = S(4.9, DEP+2.6, 8.9, DEP+2.6)
    B.arch(seg[0], seg[1], 0.32, 1.5, 3.7, 5.9)             # upper porch opening
    B.rect(seg[0], seg[1], 0.75, 1.5, 3.9, 5.8, mullions=2)
    B.rect(seg[0], seg[1], 0.32, 1.4, 0.7, 2.7, mullions=3)  # screened lower
    B.door(seg[0], seg[1], 0.78, w=1.0, h0=0.1, h1=2.5, transom=False)
    segw = S(4.9, DEP+2.6, 4.9, DEP)
    B.arch(segw[0], segw[1], 0.5, 1.45, 3.7, 5.9)          # porch opening, west face (p.3)
    B.rect(segw[0], segw[1], 0.5, 1.35, 0.7, 2.7, mullions=3)
    # Z-stair hint: stepped boxes inside porch silhouette, west face
    for i in range(6):
        p = T(5.25, DEP+0.45+i*0.36)
        g.box("accent", [p[0], 0.45+i*0.48, -p[1]], [0.75, 0.12, 0.38], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Model Laundry and Apartments", GERS, B,
                [0.50, 0.29, 0.22, 1], [0.32, 0.30, 0.29, 1], [0.15, 0.18, 0.20, 1],
                EAVE, TOTAL,
                "Manual bespoke from S7 + Photos pp.1,3 viewed. Two-story brick Western "
                "Commercial, flat roof, overhanging wooden cornice + brick dentils, inset "
                "frieze, 3 upstairs windows continuous sill, entry + chain canopy + transom, "
                "4-window ground band, west pilasters/frieze/windows, rear tall chimney + "
                "stucco porch/Z-stair. Footprint 9x34m used as-is (provisional join); rear "
                "porch projects beyond footprint. Heights estimated (Overture 5m default "
                "rejected). No generator, no photo textures.", texture="brick")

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
        _repo / "models/montana/by-gers/5f6333bc-6954-41cc-b0b6-948d376a9793/model.gltf",
        _here.parent / "models-by-gers/5f6333bc-6954-41cc-b0b6-948d376a9793.gltf",
        _repo / "public/models/montana/90000657.gltf",
        _here / "model.gltf",
        _here / "90000657.gltf",
        _here / "5f6333bc-6954-41cc-b0b6-948d376a9793.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000657 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000657 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
