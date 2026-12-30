#!/usr/bin/env python3
"""MANUAL bespoke: Christ Episcopal Church and Rectory (86003672), Sheridan.
Read S7 + Photos pp.1,3,5,7,9,11,13 (odd=photo, even=caption; interiors
pp.11,13). Cache-first, no NPS fetch. NOT generic generator, no photo tex.
Local u=east along Poppleton (14deg), v=north along Main. Footprint
(Overture ML, low/provisional) local u[-10.75,9.14] v[-6.27,8.30], L-shape:
east block 8.2x14.6 = church (fits text/photo), west lobe = c.1960
noncontributing parish hall MERGED by ML (text: ~20ft gaps each side,
not in polygon). Rectory (west, separate footprint ~20m W) excluded,
flagged. Church: uncoursed granite to eaves, steep gable ridge N-S,
2 east gable projections (SE double doors, NE narrow door projecting
further), triple lancets between, N gable 3 lancets in cedar-shingle
gable, S gable triple+rose, W 2 window sets+cellar door, open bell
tower slotted balustrade+hipped roof, tall corbeled brick chimney on
east pitch, wide eaves. Heights photo-ratio (ML 5.29 is merged mean)."""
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
 {'gersId':'4532be32-6bd9-4c41-ac13-f45660d4b4e3','version':4,
  'outline':[[-112.196914,45.453528],[-112.196881,45.453436],[-112.196634,45.453479],[-112.196679,45.453607],[-112.196781,45.453589],[-112.196769,45.453553],[-112.196914,45.453528]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86003672", "4532be32-6bd9-4c41-ac13-f45660d4b4e3"
ANG = math.radians(14)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)
    def gable_v(u0, u1, v0, v1, eave, ridge, mat="roof", tri="trim", over=0.45):
        # ridge along v (N-S), gable triangles N/S
        um = (u0+u1)/2
        B.roof_quad(mat, (T(u1+over, v0-over), eave), (T(u1+over, v1+over), eave),
                    (T(um, v1+over), ridge), (T(um, v0-over), ridge))
        B.roof_quad(mat, (T(u0-over, v1+over), eave), (T(u0-over, v0-over), eave),
                    (T(um, v0-over), ridge), (T(um, v1+over), ridge))
        for v in (v0, v1):
            g.triangle(tri, P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge))
    def gable_u(u0, u1, v0, v1, eave, ridge, mat="roof", tri="trim", over=0.4):
        vm = (v0+v1)/2
        B.roof_quad(mat, (T(u0-over, v0-over), eave), (T(u1+over, v0-over), eave),
                    (T(u1+over, vm), ridge), (T(u0-over, vm), ridge))
        B.roof_quad(mat, (T(u1+over, v1+over), eave), (T(u0-over, v1+over), eave),
                    (T(u0-over, vm), ridge), (T(u1+over, vm), ridge))
        for u in (u0, u1):
            g.triangle(tri, P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))

    # ---- parish hall (noncontributing, west ML lobe, inset for gap) ----
    walls(-10.4, -0.4, -4.9, 3.7, 3.0, "trim")
    gable_u(-10.4, -0.4, -4.9, 3.7, 3.0, 4.55, tri="trim")
    centre(-5.4, -0.6)
    a, bb = S(-10.4, 3.7, -0.4, 3.7)   # north: small windows (p.5)
    for t in (0.25, 0.55, 0.82): B.rect(a, bb, t, 1.0, 1.2, 2.3, mullions=1)
    a, bb = S(-0.4, -4.9, -10.4, -4.9)  # south inferred
    for t in (0.3, 0.6): B.rect(a, bb, t, 1.0, 1.2, 2.3, mullions=1)
    a, bb = S(-10.4, -4.9, -10.4, 3.7)  # west gable door+window
    B.door(a, bb, 0.5, w=0.95, h0=0.1, h1=2.2, transom=False)
    B.rect(a, bb, 0.5, 0.8, 3.3, 4.0, mullions=0)

    # ---- church nave: granite, u[1.0,7.6] v[-6.2,8.25], eave4.0 ridge8.6
    walls(1.0, 7.6, -6.2, 8.25, 4.0, "wall")
    # foundation plinth strip
    centre(4.3, 1.0)
    for a, bb in [S(1.0, -6.2, 7.6, -6.2), S(7.6, -6.2, 7.6, 8.25),
                  S(7.6, 8.25, 1.0, 8.25), S(1.0, 8.25, 1.0, -6.2)]:
        B.strip(a, bb, 0, 0.45, "roof", 0.06)
    gable_v(1.0, 7.6, -6.2, 8.25, 4.0, 8.6, tri="trim")  # shingle gables
    # shingle band lines on N/S gables (square+hex bands, simplified)
    centre(4.3, 1.0)
    for seg in [S(1.0, 8.25, 7.6, 8.25), S(7.6, -6.2, 1.0, -6.2)]:
        for h, w in [(5.0, 5.2), (6.1, 3.6), (7.1, 2.1)]:
            B.poly(seg[0], seg[1], 0.5, w, [(-.5, h), (.5, h), (.5, h+0.09), (-.5, h+0.09)], "roof", 0.06)

    # east projections: SE (double doors) + NE (further, narrow door)
    for (v0, v1, ue) in [(-6.2, -1.8, 9.05), (3.9, 8.25, 9.35)]:
        walls(7.4, ue, v0, v1, 3.45, "wall")
        gable_u(7.4, ue, v0, v1, 3.45, 6.15, tri="trim")
    centre(8.2, -4.0)
    a, bb = S(9.05, -6.2, 9.05, -1.8)  # SE east face: carved double doors
    B.door(a, bb, 0.5, w=1.7, h0=0.35, h1=2.65, double=True, transom=False)
    B.steps(a, bb, 0.5, w=2.2, top=0.35, n=2)
    B.gothic(a, bb, 0.5, 0.55, 4.35, 5.45)  # small gable light (inferred)
    centre(8.4, 6.1)
    a, bb = S(9.35, 3.9, 9.35, 8.25)   # NE east face: narrow door+transom
    B.door(a, bb, 0.5, w=0.95, h0=0.3, h1=2.5, transom=True)
    B.steps(a, bb, 0.5, w=1.6, top=0.3, n=2)
    a, bb = S(9.35, 3.9, 7.4, 3.9)     # NE south-facing stained window
    B.gothic(a, bb, 0.5, 0.75, 1.5, 3.1)
    a, bb = S(7.4, -1.8, 9.05, -1.8)   # SE north return small window inferred
    B.gothic(a, bb, 0.5, 0.65, 1.6, 3.0)

    # between projections: tripled lancets on nave east wall
    centre(4.3, 1.0)
    a, bb = S(7.6, -1.8, 7.6, 3.9)
    for t, hh in [(0.32, 3.45), (0.5, 3.75), (0.68, 3.45)]:
        B.gothic(a, bb, t, 0.62, 1.55, hh)
    # north gable: 3 tall lancets in shingle gable (p.3), stone blank below
    a, bb = S(1.0, 8.25, 7.6, 8.25)
    for t, hh in [(0.36, 6.15), (0.5, 6.7), (0.64, 6.15)]:
        B.gothic(a, bb, t, 0.68, 3.55, hh)
    # south gable: tripled leaded + large circular rose above
    a, bb = S(7.6, -6.2, 1.0, -6.2)
    for t, hh in [(0.36, 4.7), (0.5, 5.15), (0.64, 4.7)]:
        B.gothic(a, bb, t, 0.72, 2.0, hh)
    B.disc(a, bb, 0.5, 1.45, 6.55, "accent", 0.09, ring=True)
    # west wall: two sets stained windows + cellar entrance
    a, bb = S(1.0, 8.25, 1.0, -6.2)
    for vc in (4.6, -2.6):
        for dv in (-0.55, 0.55):
            t = (8.25-(vc+dv))/14.45
            B.gothic(a, bb, t, 0.62, 1.7, 3.55)
    B.door(a, bb, (8.25-0.6)/14.45, w=0.9, h0=0.05, h1=1.9, transom=False)

    # open bell tower on ridge, south-of-centre (p.1 left=south):
    # slotted balustrade box, 4 posts, hipped (pyramidal) roof, bell
    bu, bv = 4.3, -3.9
    p = T(bu, bv)
    g.box("wall", [p[0], 8.55, -p[1]], [1.5, 0.35, 1.5], yaw=-ANG)   # tower base on ridge
    for du, dv in [(-0.68, -0.68), (0.68, -0.68), (0.68, 0.68), (-0.68, 0.68)]:
        q = T(bu+du, bv+dv); B.column(q[0], q[1], 9.1, 10.25, r=0.09, mat="trim", square=True)
    for du, dv, su, sv in [(0, -0.68, 1.45, 0.09), (0, 0.68, 1.45, 0.09),
                           (-0.68, 0, 0.09, 1.45), (0.68, 0, 0.09, 1.45)]:
        q = T(bu+du, bv+dv); g.box("trim", [q[0], 9.45, -q[1]], [su, 0.55, sv], yaw=-ANG)
    g.box("accent", [p[0], 9.8, -p[1]], [0.68, 0.85, 0.68], yaw=-ANG)  # bell
    g.box("trim", [p[0], 10.32, -p[1]], [1.85, 0.16, 1.85], yaw=-ANG)  # cap plate
    apex = P(T(bu, bv), 11.35)
    corners = [T(bu-0.95, bv-0.95), T(bu+0.95, bv-0.95), T(bu+0.95, bv+0.95), T(bu-0.95, bv+0.95)]
    for i in range(4):
        g.triangle("roof", P(corners[i], 10.4), P(corners[(i+1) % 4], 10.4), apex)
    g.cylinder("accent", [p[0], 11.3, -p[1]], 0.035, 0.55, segments=6)  # cross stem approx

    # tall corbeled brick chimney on east pitch (p.1)
    p = T(6.3, 0.9)
    g.box("wall", [p[0], 8.0, -p[1]], [0.78, 3.4, 0.78], yaw=-ANG)
    g.box("trim", [p[0], 9.62, -p[1]], [0.98, 0.24, 0.98], yaw=-ANG)
    g.box("accent", [p[0], 9.82, -p[1]], [0.6, 0.18, 0.6], yaw=-ANG)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Christ Episcopal Church and Rectory", GERS, B,
        [0.58, 0.54, 0.48, 1], [0.38, 0.36, 0.34, 1], [0.20, 0.28, 0.34, 1],
        4.0, 11.9,
        "Manual bespoke S7+Photos pp.1,3,5,7,9: granite church eave4.0 ridge8.6 bell11.35 chimney9.9 photo-ratio (ML5.29 merged mean superseded); parish hall west lobe noncontributing; rectory separate footprint excluded. No generator/photo textures.",
        texture="stone")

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
        _repo / "models/montana/by-gers/4532be32-6bd9-4c41-ac13-f45660d4b4e3/model.gltf",
        _here.parent / "models-by-gers/4532be32-6bd9-4c41-ac13-f45660d4b4e3.gltf",
        _repo / "public/models/montana/86003672.gltf",
        _here / "model.gltf",
        _here / "86003672.gltf",
        _here / "4532be32-6bd9-4c41-ac13-f45660d4b4e3.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 86003672 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 86003672 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
