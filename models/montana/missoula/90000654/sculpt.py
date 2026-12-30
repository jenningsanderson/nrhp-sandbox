#!/usr/bin/env python3
"""MANUAL bespoke model: Dixon--Duncan Block (90000654), Missoula.

Hand-sculpted from nomination Section 7 + Photos PDF pp.1,3,5 viewed
(cache-first), NOT the generic generator. No photo textures.
Evidence: 1897 two-story vernacular Romanesque brick commercial block,
east side of N. Higgins Ave. (facade faces WNW along Missoula's diagonal
grid); three unequal bays separated by brick/granite pilasters -- narrow
north bay with ONE round-arched upstairs window + 240 stair entry in
black carrera glass, middle and south bays with THREE arched 1/1 windows
each (7 total in photos, contra photo-synthesis count of 6); raised
header crowns, belt course at arch bases, stone belt course with brick
dentilation between floors, tapered dentil band + belt course below a
projecting molded metal cornice, brick parapet with three capped
battlements; street level two recessed hardwood/glass storefront entries
flanked by metal-frame commercial windows, transom banding (multi-pane
north store, ribbon south store), retractable canvas awnings, sign
bands; rear painted low-fire brick, centered 2nd-floor door with
sidelights/transom opening to a two-story steel fire escape, two
windows each side above, two sheet-metal doors + two large grated 4/4
windows below.
FOOTPRINT MISMATCH: GERS footprint is a merged block polygon (west edge
30.0m, depth ~35.6m, notch SE) spanning neighbours on Higgins; the
evidence facade is ~17m wide (7 arches at ~2.3m centres, photo
width:height ~2:1 at ~8.6m). Sculpted evidence form: 17.0m frontage
centred on the footprint's west (Higgins) edge, 22m depth eastward
(rear addition 1912-21 included; depth is inference, flagged), rotated
to the footprint's diagonal street alignment. Segment position along
the merged frontage is inference.
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
Local frame: u = along facade toward NNE, v = depth toward ESE.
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'83c9d970-6bea-4d05-993f-9fba135d09c7','version':1,
  'outline':[[-113.9936377,46.8715901],[-113.9940666,46.871718],[-113.9942175,46.8714677],[-113.9937859,46.8713431],[-113.9937375,46.871424],[-113.9937909,46.8714386],[-113.9937573,46.8714908],[-113.9937043,46.8714753],[-113.9936377,46.8715901]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "90000654", "83c9d970-6bea-4d05-993f-9fba135d09c7"
EAVE, PARAPET = 8.15, 8.75   # cornice / parapet top, photo proportion
W2, DEPTH = 8.5, 22.0        # half frontage, depth (see mismatch note)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    # west (Higgins) edge of merged footprint: pts[2] (SSW) -> pts[1] (NNE)
    a, b = pts[2], pts[1]
    ux, uy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(ux, uy); ux, uy = ux / L, uy / L      # u: NNE along facade
    vx, vy = uy, -ux                                     # v: ESE into block
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2        # facade centre
    def Q(u, v):  # local (u along facade, +NNE; v depth) -> plan
        return [cx + ux * u + vx * v, cy + uy * u + vy * v]
    CTR = Q(0, DEPTH / 2)
    # corners: front u=-W2..W2 at v=0, rear v=DEPTH
    FL, FR, RR, RL = Q(-W2, 0), Q(W2, 0), Q(W2, DEPTH), Q(-W2, DEPTH)
    # --- main brick mass (party walls N/S plain, front/rear detailed)
    for p, q in [(FL, FR), (FR, RR), (RR, RL), (RL, FL)]:
        B.wall(p, q, EAVE, "wall", 0.0, 0.0, CTR)
    # flat asphalt roof slab set behind parapet + parapet walls
    B.roof_slab([FL, FR, RR, RL], EAVE - 0.25, "roof", inset=0.012)
    for p, q in [(FL, FR), (FR, RR), (RR, RL), (RL, FL)]:
        B.wall(p, q, PARAPET, "wall", EAVE - 0.25, 0.0, CTR)
    # projecting molded metal cornice (trim) + dentil band + belt course, front
    B.strip(FL, FR, EAVE - 0.32, EAVE, "trim", 0.30, CTR)
    B.dentils(FL, FR, EAVE - 0.62, ref=CTR, spacing=0.38)
    B.strip(FL, FR, EAVE - 0.95, EAVE - 0.72, "wall", 0.16, CTR)
    # three capped battlements over pilaster lines (photo pp.1,3)
    for u in (-3.9, 1.3, 7.6):
        c = Q(u, 0.18)
        g.box("wall", [c[0], PARAPET + 0.22, -c[1]], [1.15, 0.45, 0.5],
              yaw=math.atan2(-uy, ux))
        g.box("trim", [c[0], PARAPET + 0.50, -c[1]], [1.35, 0.14, 0.66],
              yaw=math.atan2(-uy, ux))
    # --- front facade (v=0): pilasters at bay divisions u=-8.5,-5.2,2.6,8.5
    # north bay u[5.2..8.5] is at +u (NNE) end: 1 arch + 240 entry.
    for u in (-8.25, -2.6, 5.2, 8.25):
        t = (u + W2) / (2 * W2)
        B.pilaster(FL, FR, t, 0.62, 0.0, EAVE - 0.95, mat="wall", off=0.20, ref=CTR)
    # stone belt course between floors + brick dentilation under it
    B.strip(FL, FR, 3.95, 4.22, "trim", 0.18, CTR)
    B.dentils(FL, FR, 3.68, ref=CTR, spacing=0.38)
    # belt course at arch bases
    B.strip(FL, FR, 4.72, 4.90, "trim", 0.14, CTR)
    # seven round-arched 1/1 upstairs windows: south 3, middle 3, north 1
    for u in (-6.9, -5.35, -3.8, -1.05, 0.5, 2.05, 6.85):
        t = (u + W2) / (2 * W2)
        B.arch(FL, FR, t, 1.18, 4.90, 7.32, mat="accent", ref=CTR, mullion=True)
    # --- street level: north 240 stair entry in black carrera glass
    t240 = (6.85 + W2) / (2 * W2)
    B.rect(FL, FR, t240, 1.9, 0.0, 3.65, "accent", 0.10, CTR)      # carrera surround
    B.door(FL, FR, t240, w=1.05, h0=0.05, h1=2.6, ref=CTR, transom_h=0.7)
    # two recessed storefronts: middle u[-2.6..5.2], south u[-8.5..-2.6]
    for uc, transom_mull in ((1.3, 7), (-5.55, 4)):
        t = (uc + W2) / (2 * W2)
        # sign band + transom banding above storefront
        B.rect(FL, FR, t, 5.5, 3.02, 3.62, "accent", 0.16, CTR)
        B.window(FL, FR, t, 5.5, 2.55, 3.02, mullions=transom_mull, ref=CTR)
        # recessed entry (dark reveal + paired glazed doors) centre
        B.rect(FL, FR, t, 2.0, 0.0, 2.55, "accent", 0.05, CTR)
        B.door(FL, FR, t, w=1.7, h0=0.05, h1=2.45, ref=CTR)
        # flanking commercial display windows
        for du in (-2.05, 2.05):
            tt = (uc + du + W2) / (2 * W2)
            B.window(FL, FR, tt, 1.85, 0.45, 2.5, mullions=1, ref=CTR)
            B.rect(FL, FR, tt, 1.95, 0.0, 0.45, "trim", 0.10, CTR)  # bulkhead
        # retractable canvas awning: sloped slab over storefront
        p0, p1 = Q(uc - 2.95, -0.05), Q(uc + 2.95, -0.05)
        q0, q1 = Q(uc - 2.95, -1.0), Q(uc + 2.95, -1.0)
        g.quad("roof", P(p0, 2.52), P(p1, 2.52), P(q1, 2.12), P(q0, 2.12), u=4, v=1)
    # --- rear facade (v=DEPTH, painted brick = trim-toned overlay panel)
    B.strip(RR, RL, 0.0, EAVE - 0.25, "trim", 0.04, CTR)
    # centered 2nd-floor door + sidelights + transom, fire-escape balcony
    B.door(RR, RL, 0.5, w=1.0, h0=4.35, h1=6.55, ref=CTR, transom_h=0.5)
    for dt in (-0.075, 0.075):
        B.window(RR, RL, 0.5 + dt, 0.55, 4.5, 6.55, ref=CTR)
    for t in (0.13, 0.30, 0.70, 0.87):   # two windows each side, concrete sills
        B.window(RR, RL, t, 1.0, 4.9, 6.9, mullions=1, ref=CTR)
    # fire escape: balcony platform + rails + diagonal stair to north (+u)
    bc = Q(0, DEPTH + 0.65)
    g.box("accent", [bc[0], 4.28, -bc[1]], [3.4, 0.12, 1.3], yaw=math.atan2(-uy, ux))
    for du in (-1.65, -0.85, 0.0, 0.85, 1.65):
        c = Q(du, DEPTH + 1.25)
        g.box("accent", [c[0], 4.85, -c[1]], [0.07, 1.05, 0.07])
    rc = Q(0, DEPTH + 1.25)
    g.box("accent", [rc[0], 5.38, -rc[1]], [3.4, 0.07, 0.07], yaw=math.atan2(-uy, ux))
    for i in range(9):  # stair descending toward north end of rear
        c = Q(1.9 + i * 0.42, DEPTH + 0.85)
        g.box("accent", [c[0], 4.05 - i * 0.44, -c[1]], [0.44, 0.08, 0.85],
              yaw=math.atan2(-uy, ux))
    # ground rear: two sheet-metal doors, transoms, two grated 4/4 windows
    for t in (0.16, 0.84):
        B.door(RR, RL, t, w=1.05, h0=0.1, h1=2.5, ref=CTR, transom_h=0.55)
    for t in (0.40, 0.60):
        B.window(RR, RL, t, 1.35, 0.9, 3.1, mullions=3, ref=CTR)
    # small roof chimney/vent near rear (photo p.5 stub)
    c = Q(-5.5, DEPTH - 3.0)
    g.box("wall", [c[0], EAVE + 0.35, -c[1]], [0.55, 1.15, 0.55])
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("brick")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Dixon--Duncan Block", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.48, 0.27, 0.20, 1],    # red-brown brick (B&W photos; tone inference)
             "roofColor": [0.30, 0.28, 0.27, 1],    # asphalt / awning canvas
             "accentColor": [0.10, 0.11, 0.13, 1],  # carrera glass / storefront
             "eaveHeightM": EAVE, "totalHeightM": PARAPET + 0.57,
             "heightNote": "Manual model from nomination S7+photos pp.1,3,5; merged GERS footprint rejected (30m frontage vs 17m evidence facade), evidence form centred on Higgins edge; parapet 8.75m by photo proportion."}
    print(bm.write_gltf(model, B.g, b""))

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
        _repo / "models/montana/by-gers/83c9d970-6bea-4d05-993f-9fba135d09c7/model.gltf",
        _here.parent / "models-by-gers/83c9d970-6bea-4d05-993f-9fba135d09c7.gltf",
        _repo / "public/models/montana/90000654.gltf",
        _here / "model.gltf",
        _here / "90000654.gltf",
        _here / "83c9d970-6bea-4d05-993f-9fba135d09c7.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000654 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000654 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
