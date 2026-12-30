#!/usr/bin/env python3
"""MANUAL bespoke model: Harvat Ranch main house (79001413), Livingston.

Sculpted from nomination description (.cache-nrhp-text/79001413.txt,
Livingston MRA continuation sheet p.65) and Photos PDF pp.1,3 viewed
from cache (p.1 barn foreground with main house background right;
p.3/#62 front elevation looking southeast), NOT the generic generator.
No photo textures. The red gambrel-roof barn in p.1 is a separate
resource and is NOT modeled here (footprint is the house).
Evidence: 1914-17 Craftsman bungalow, large 1-1/2-story, approximately
square in plan, sandstone foundations with red mortar joints, brick
walls of the first floor, shingles cover gables under the low roof and
those of large front and rear dormers, solid carved brackets support
rake of main roof and dormer eaves, full front porch supported by
heavy piers (altered 1959 after earthquake; photo shows brick piers
with light caps/bases flanking central steps, paired front doors),
two bays, one angled, one square, project to the sides, six-over-one
windows throughout most of the house. Front dormer in photo: wide,
left pair + right triple of windows under a gabled dormer roof with
exposed brackets, porch roof below.
Footprint: Overture/OSM w893901568 is a 10.4 m square rotated ~45 deg
(front = NW edge, per caption front looking southeast); main walls
inset behind the full-width porch, side bays project slightly beyond
the square (minor mismatch flagged). Provisional/low-confidence match
in manifest. Heights: Overture ML 4.17 m rejected (below dormer
roof); eave 3.7 m, ridge 6.4 m by photo proportion. Local frame
u = NE along front, v = SE front-to-rear.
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
 {'gersId':'d05d5dfb-e81f-40d7-9031-006eb850658c','version':2,
  'outline':[[-110.5338342,45.6680414],[-110.5339327,45.6679782],[-110.5338428,45.6679097],[-110.5337442,45.667973],[-110.5338342,45.6680414]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "79001413", "d05d5dfb-e81f-40d7-9031-006eb850658c"
U = (0.7071, 0.7071); V = (0.7071, -0.7071)
YAW = -math.atan2(U[1], U[0])
def T(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
EAVE, RIDGE = 3.7, 6.4

def build():
    pts, _ = footprint(GERS)
    corners = [T(-5, -3.1), T(5, -3.1), T(5, 5), T(-5, 5)]
    B = Builder(corners); g = B.g
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, uc, vc, du, dv, h0, h1):
        c = T(uc, vc)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [du, h1 - h0, dv], yaw=YAW)
    def quad(mat, a, b, c, d):  # (u,v,h) corners
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]), P(T(c[0], c[1]), c[2]))

    # main brick block: u -5..5, v -3.1..5 ; sandstone foundation
    edges = {"front": seg(-5, -3.1, 5, -3.1), "rear": seg(5, 5, -5, 5),
             "ne": seg(5, -3.1, 5, 5), "sw": seg(-5, 5, -5, -3.1)}
    for a, b in edges.values():
        B.wall(a, b, EAVE, "wall", 0.0)
        B.strip(a, b, 0.0, 0.62, "trim", 0.07)
    # low hip roof over main block (shingle), wide eaves + brackets
    quad("roof", (-5.55, -3.65, EAVE), (5.55, -3.65, EAVE), (2.6, 0.95, RIDGE), (-2.6, 0.95, RIDGE))
    quad("roof", (5.55, 5.55, EAVE), (-5.55, 5.55, EAVE), (-2.6, 0.95, RIDGE), (2.6, 0.95, RIDGE))
    tri("roof", (5.55, -3.65, EAVE), (5.55, 5.55, EAVE), (2.6, 0.95, RIDGE))
    tri("roof", (-5.55, 5.55, EAVE), (-5.55, -3.65, EAVE), (-2.6, 0.95, RIDGE))
    for name in ("front", "rear", "ne", "sw"):
        a, b = edges[name]
        n, L = B.outward(a, b)
        for i in range(9):  # carved eave brackets
            B.rect(a, b, (i + 0.5) / 9, 0.14, EAVE - 0.38, EAVE - 0.02, "roof")

    # ---- full front porch: heavy brick piers, shed/hip roof, steps ----
    box("trim", 0, -4.15, 10.3, 2.3, 0.0, 0.55)          # porch deck/foundation
    quad("roof", (-5.45, -3.0, 3.9), (5.45, -3.0, 3.9),
         (5.45, -5.55, 3.22), (-5.45, -5.55, 3.22))          # porch roof slope
    tri("roof", (5.45, -3.0, 4.05), (5.0, -5.55, 3.3), (5.45, -5.55, 3.3))
    tri("roof", (-5.45, -5.55, 3.3), (-5.0, -5.55, 3.3), (-5.45, -3.0, 4.05))
    for u in (-4.75, -1.35, 1.35, 4.75):                  # heavy piers (photo)
        box("wall", u, -5.15, 0.72, 0.72, 0.0, 3.32)
        box("trim", u, -5.15, 0.88, 0.88, 3.05, 3.32)     # light cap
        box("trim", u, -5.15, 0.88, 0.88, 0.45, 0.72)     # light base band
    for u0, u1 in ((-4.75, -1.35), (1.35, 4.75)):         # porch rails/walls
        box("wall", (u0 + u1) / 2, -5.15, abs(u1 - u0) - 0.7, 0.28, 0.55, 1.12)
        box("trim", (u0 + u1) / 2, -5.15, abs(u1 - u0) - 0.6, 0.36, 1.12, 1.24)
    a, b = edges["front"]
    B.door(a, b, 0.5, w=1.7, h0=0.55, h1=2.85, double=True, transom=True)
    for t in (0.16, 0.84):
        B.rect(a, b, t, 1.35, 1.05, 2.75, "accent", mullions=2)
    for i in range(4):                                     # central steps
        box("trim", 0, -5.75 - i * 0.34, 2.3, 0.36, 0.0, 0.55 * (4 - i) / 4)

    # ---- large front dormer: shingle face, 2+3 windows, gable ----
    box("roof", 0.1, -2.55, 7.4, 1.5, 3.95, 5.35)         # dormer body (shingle)
    da, db = seg(-3.6, -3.32, 3.8, -3.32)
    for t in (0.14, 0.28, 0.42, 0.72, 0.86):  # triple SW (photo right), pair NE
        B.rect(da, db, t, 0.78, 4.25, 5.2, "accent", mullions=1)
    # dormer gable roof over right group + shed cap over left (photo)
    quad("roof", (-4.15, -3.75, 5.35), (0.2, -3.75, 5.35), (0.2, -1.6, 6.05), (-4.15, -1.6, 6.05))
    tri("roof", (-4.15, -3.75, 5.35), (0.2, -3.75, 5.35), (-1.98, -3.75, 6.15))
    quad("roof", (0.2, -3.7, 5.3), (3.95, -3.7, 5.3), (3.95, -1.7, 5.85), (0.2, -1.7, 5.85))
    for u in (-3.2, -1.6, 0.2, 1.9, 3.6):                  # dormer brackets
        B.rect(da, db, (u + 3.6) / 7.4, 0.14, 5.02, 5.35, "trim")
    # ---- large rear dormer (text; unseen in photos) ----
    box("roof", 0, 4.35, 5.6, 1.4, 3.95, 5.25)
    ra, rb = seg(2.8, 5.07, -2.8, 5.07)
    for t in (0.25, 0.5, 0.75):
        B.rect(ra, rb, t, 0.85, 4.2, 5.1, "accent", mullions=1)
    quad("roof", (3.15, 5.45, 5.25), (-3.15, 5.45, 5.25), (-3.15, 3.6, 5.95), (3.15, 3.6, 5.95))
    tri("roof", (3.15, 5.45, 5.25), (-3.15, 5.45, 5.25), (0, 5.45, 6.05))

    # ---- side bays: square NE, angled SW (text) ----
    box("wall", 5.35, 1.1, 0.85, 2.7, 0.0, 3.05)           # square bay NE
    box("trim", 5.35, 1.1, 0.95, 2.85, 0.0, 0.62)
    quad("roof", (5.95, -0.45, 3.05), (5.95, 2.65, 3.05), (4.85, 1.1, 3.75), (4.85, 1.1, 3.75))
    ba, bb = seg(5.79, -0.2, 5.79, 2.4)
    B.rect(ba, bb, 0.5, 1.5, 1.0, 2.7, "accent", mullions=2)
    # angled bay SW: chamfered box approximated by rotated box + face
    c = T(-5.3, 0.6)
    g.box("wall", [c[0], 1.52, -c[1]], [0.85, 3.05, 2.5], yaw=YAW)
    ba, bb = seg(-5.74, -0.55, -5.74, 1.75)
    B.rect(ba, bb, 0.5, 1.35, 1.0, 2.7, "accent", mullions=2)
    quad("roof", (-5.95, -0.75, 3.05), (-5.95, 1.95, 3.05), (-4.85, 0.6, 3.75), (-4.85, 0.6, 3.75))
    # side + rear first-floor 6/1 windows
    for name, ts in (("ne", (0.18, 0.82)), ("sw", (0.18, 0.85)), ("rear", (0.16, 0.84))):
        a, b = edges[name]
        for t in ts:
            B.rect(a, b, t, 1.05, 1.05, 2.75, "accent", mullions=2)
    a, b = edges["rear"]
    B.door(a, b, 0.5, w=1.0, h0=0.35, h1=2.6, transom=True)
    B.steps(a, b, 0.5, w=1.6, top=0.35, n=2)
    return B

def main():
    B = build()
    write_model(REF, "Harvat Ranch", GERS, B,
                [0.52, 0.30, 0.24, 1],   # brick first floor
                [0.30, 0.24, 0.20, 1],   # dark shingles (roof/dormers/gables)
                [0.18, 0.22, 0.26, 1],   # dark glass / doors
                EAVE, RIDGE,
                "Manual model of main house from nomination description + "
                "Photos PDF pp.1,3; 1.5-story Craftsman bungalow, eave 3.7m, "
                "ridge 6.4m by photo proportion, Overture ML 4.17m rejected; "
                "barn in photo p.1 not modeled. Footprint 10.4m rotated square, "
                "side bays project slightly beyond. No generic generator, "
                "no photo textures.",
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
        _repo / "models/montana/by-gers/d05d5dfb-e81f-40d7-9031-006eb850658c/model.gltf",
        _here.parent / "models-by-gers/d05d5dfb-e81f-40d7-9031-006eb850658c.gltf",
        _repo / "public/models/montana/79001413.gltf",
        _here / "model.gltf",
        _here / "79001413.gltf",
        _here / "d05d5dfb-e81f-40d7-9031-006eb850658c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001413 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001413 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
