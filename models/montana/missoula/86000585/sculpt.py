#!/usr/bin/env python3
"""MANUAL bespoke: Saint John the Baptist Catholic Church, Frenchtown (86000585).
Read Section 7 + significance description, viewed Photos p.1 SE elevation,
p.3 NW elevation, p.5 NW corner extension, captions pp.2,4,6 (cache-first).
Evidence: 2-story Greek Revival wood-frame church, stone foundation,
beveled lap siding, whitewashed; central wooden double doors + smaller
flanking wooden doors, each semi-circular stained-glass transom; rose
stained-glass window above main entrance at eave height; east+west five
tall fixed 32-light stained-glass arched windows w/ storm windows; west
basement entrance in wood-frame gabled vestibule; rear 1-story gable-roofed
lap-sided extension (west 8-light fixed + door w/ transom, north two small
square single-light, corbeled brick chimney at ridgeline); Doric pilaster
corner boards every corner main+extension; three-tiered wooden bell tower
above gabled roof: square lap-sided base, belfry tripled square columns at
corners + arched openings + Mission trim + octagonal metal roof, smaller
wooden tower w/ supports + arched openings + hexagonal metal roof, wooden
cross cap; brick chimney rear west slope, cinder-block chimney against
east wall; gable front cornice returns, wide trim band beneath cornice,
three bays wide, no entry/apse/transept projections; 4 concrete steps +
wheelchair ramp (1980).
Footprint Overture/OSM w958728992 local u=SE across front, v=NE to rear
(rot -34.4deg): main u -8.38..8.29, v -14.01..12.37; rear extension
u -3.80..3.89, v 11.64..16.01. Front v=-14.01 (SW gable). Overture ML
7.08m ~eave; eave 6.6, ridge 11.0, tower tiers to 16.9, cross 17.7 by
photo proportion (placeholder total 15.06 low, flagged)."""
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
 {'gersId':'3b276a44-7028-44b6-b52f-e7554942e27f','version':2,
  'outline':[[-114.2285341,47.0131377],[-114.2287266,47.012947],[-114.2285471,47.0128627],[-114.2283491,47.0130588],[-114.2283972,47.0130814],[-114.2283698,47.0131084],[-114.2284533,47.0131476],[-114.228486,47.0131151],[-114.2285341,47.0131377]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000585", "3b276a44-7028-44b6-b52f-e7554942e27f"
ANG = math.radians(-34.4); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
U0, U1, V0, V1 = -8.38, 8.29, -14.01, 12.37
EAVE, RIDGE = 6.60, 11.00

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def C(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-ANG)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]), P(T(c[0], c[1]), c[2]))
    def walls(u0, u1, v0, v1, h, sides="SENW", h0=0.0):
        C((u0+u1)/2, (v0+v1)/2)
        E = {"S": seg(u0, v0, u1, v0), "E": seg(u1, v0, u1, v1),
             "N": seg(u1, v1, u0, v1), "W": seg(u0, v1, u0, v0)}
        for s in sides: B.wall(*E[s], h, "wall", h0)
        return E
    def pilasters(E, u0, u1, v0, v1, h):
        # Doric corner boards: trim strips at each corner on both faces
        C((u0+u1)/2, (v0+v1)/2)
        for face, ts in [(E["S"], (0.025, 0.975)), (E["N"], (0.025, 0.975)),
                         (E["E"], (0.02, 0.98)), (E["W"], (0.02, 0.98))]:
            for t in ts:
                B.poly(*face, t, 0.42, [(-.5, 0.8), (.5, 0.8), (.5, h), (-.5, h)], "trim", 0.10)
                B.poly(*face, t, 0.56, [(-.5, h-0.42), (.5, h-0.42), (.5, h), (-.5, h)], "trim", 0.14)
    E = walls(U0, U1, V0, V1, EAVE)
    C(0, -0.8)
    for s in "SENW":
        B.strip(*E[s], 0, 0.80, "trim", 0.10)           # stone foundation
        B.strip(*E[s], EAVE-0.58, EAVE-0.12, "trim", 0.14)  # wide trim band under cornice
        B.strip(*E[s], EAVE-0.12, EAVE+0.10, "trim", 0.30)  # cornice
    pilasters(E, U0, U1, V0, V1, EAVE-0.72)
    # cornice returns on front gable
    for u in (U0+0.7, U1-0.7):
        B.poly(*E["S"], (u-U0)/(U1-U0), 1.5, [(-.5, EAVE-0.12), (.5, EAVE-0.12), (.5, EAVE+0.28), (-.5, EAVE+0.28)], "trim", 0.20)
    # main gable roof ridge along v
    quad("roof", (U0-0.42, V0-0.42, EAVE+0.08), (U0-0.42, V1+0.42, EAVE+0.08), (0, V1+0.42, RIDGE), (0, V0-0.42, RIDGE))
    quad("roof", (U1+0.42, V1+0.42, EAVE+0.08), (U1+0.42, V0-0.42, EAVE+0.08), (0, V0-0.42, RIDGE), (0, V1+0.42, RIDGE))
    tri("wall", (U0, V0, EAVE), (U1, V0, EAVE), (0, V0, RIDGE))
    tri("wall", (U1, V1, EAVE), (U0, V1, EAVE), (0, V1, RIDGE))
    # --- rear extension ---
    X = walls(-3.80, 3.89, 11.64, 16.01, 4.15, sides="ENW")
    C(0, 13.8)
    for s in "ENW": B.strip(*X[s], 0, 0.70, "trim", 0.10)
    pilasters(X, -3.80, 3.89, 11.64, 16.01, 4.15)
    quad("roof", (-4.15, 11.45, 4.22), (-4.15, 16.35, 4.22), (0.05, 16.35, 6.05), (0.05, 11.45, 6.05))
    quad("roof", (4.24, 16.35, 4.22), (4.24, 11.45, 4.22), (0.05, 11.45, 6.05), (0.05, 16.35, 6.05))
    tri("wall", (3.89, 16.01, 4.15), (-3.80, 16.01, 4.15), (0.05, 16.01, 6.05))
    # extension fenestration: N 2 small square, W 8-light + door, E 1 (inferred)
    C(0, 13.8)
    for u in (-1.7, 1.7):
        B.rect(*X["N"], (u-3.89)/(-7.69), 0.72, 2.55, 3.30, "accent", True, 0)
    B.rect(*X["W"], (14.6-16.01)/(11.64-16.01), 0.95, 1.75, 3.35, "accent", True, 1)
    B.door(*X["W"], (12.7-16.01)/(11.64-16.01), w=0.92, h0=0.12, h1=2.45, transom=True)
    B.rect(*X["E"], (14.2-11.64)/(16.01-11.64), 0.95, 1.75, 3.35, "accent", True, 1)
    box("wall", -0.32, 0.42, 14.9, 15.64, 5.2, 7.35)    # corbeled brick chimney, extension ridge
    box("trim", -0.42, 0.52, 14.8, 15.74, 7.18, 7.42)
    # main chimneys: brick rear west slope, cinder against east wall
    box("wall", -3.4, -2.65, 9.6, 10.35, 8.2, 11.85)
    box("trim", -3.5, -2.55, 9.5, 10.45, 11.68, 11.92)
    box("trim", U1-0.05, U1+0.52, 11.25, 11.95, 0, 8.6)   # cinder-block, east wall
    # --- front: 3 doors w/ semicircular transoms, rose at eave ---
    C(0, -0.8); F = E["S"]
    def ft(u): return (u-U0)/(U1-U0)
    B.door(*F, ft(0), w=1.85, h0=0.80, h1=3.15, double=True, transom=False)
    B.disc(*F, ft(0), 1.62, 3.30, "accent", 0.10, seg=16)
    for u in (-4.9, 4.9):
        B.door(*F, ft(u), w=1.02, h0=0.80, h1=3.00, transom=False)
        B.disc(*F, ft(u), 0.92, 3.18, "accent", 0.10, seg=14)
    B.disc(*F, ft(0), 1.95, 7.60, "trim", 0.10, seg=20)
    B.disc(*F, ft(0), 1.62, 7.60, "accent", 0.14, seg=20)
    for k in range(4):
        a = k*math.pi/4
        B.poly(*F, ft(0), 1.36, [(-0.5*math.cos(a), 7.55-0.66*math.sin(a)), (0.5*math.cos(a), 7.55+0.66*math.sin(a)),
                                 (0.5*math.cos(a), 7.61+0.66*math.sin(a)), (-0.5*math.cos(a), 7.61-0.66*math.sin(a))], "trim", 0.17)
    B.steps(*seg(-1.65, V0, 1.65, V0), 0.5, w=3.3, top=0.80, n=4)
    quad("trim", (1.9, V0-2.6, 0.06), (3.1, V0-2.6, 0.06), (3.1, V0, 0.80), (1.9, V0, 0.80))  # wheelchair ramp
    # --- sides: five tall arched 32-light each ---
    for face, v0, v1 in [(E["W"], V1, V0), (E["E"], V0, V1)]:
        for i in range(5):
            v = -9.2 + i*4.85
            t = (v-v0)/(v1-v0)
            B.arch(*face, t, 1.12, 2.05, 5.55, "accent")
            for k in range(3):  # light divisions
                B.poly(*face, t, 1.08, [(-.5, 2.85+k*0.85), (.5, 2.85+k*0.85), (.5, 2.93+k*0.85), (-.5, 2.93+k*0.85)], "trim", 0.11)
    # west basement vestibule, gabled (photo p.3)
    VB = walls(U0-1.25, U0, 1.55, 3.85, 2.65, sides="SWN")
    C(U0-0.6, 2.7)
    quad("roof", (U0-1.45, 1.35, 2.72), (U0+0.15, 1.35, 2.72), (U0+0.15, 2.70, 3.55), (U0-1.45, 2.70, 3.55))
    quad("roof", (U0+0.15, 4.05, 2.72), (U0-1.45, 4.05, 2.72), (U0-1.45, 2.70, 3.55), (U0+0.15, 2.70, 3.55))
    tri("wall", (U0-1.25, 3.85, 2.65), (U0-1.25, 1.55, 2.65), (U0-1.25, 2.70, 3.55))
    B.door(*VB["W"], 0.5, w=0.92, h0=0.08, h1=2.15, transom=False)
    # --- three-tiered bell tower over front gable ---
    # tier 1 square base through roof
    walls(-1.95, 1.95, V0, -10.15, 11.85, sides="SEW", h0=6.2)
    C(0, -12.1)
    box("trim", -2.18, 2.18, V0-0.23, -9.92, 11.62, 11.92)  # Mission trim cap
    # tier 2 belfry: corner triple columns + arched openings, open
    box("trim", -1.72, 1.72, -13.80, -10.35, 11.92, 12.18)
    for cu in (-1.55, 1.55):
        for cv in (-13.62, -10.52):
            for du, dv in [(0, 0), (-0.24 if cu < 0 else 0.24, 0), (0, -0.24 if cv < -12 else 0.24)]:
                box("trim", cu+du-0.10, cu+du+0.10, cv+dv-0.10, cv+dv+0.10, 12.18, 14.05)
    C(0, -12.1)
    for face in [seg(-1.72, -13.80, 1.72, -13.80), seg(-1.72, -10.35, 1.72, -10.35),
                 seg(-1.72, -10.35, -1.72, -13.80), seg(1.72, -13.80, 1.72, -10.35)]:
        B.arch(*face, 0.5, 1.30, 12.35, 13.95, "accent")
    box("trim", -1.95, 1.95, -14.02, -10.13, 14.05, 14.32)  # belfry entablature
    p = T(0, -12.07); g.cylinder("roof", [p[0], 14.32, -p[1]], 2.55, 1.55, segments=8, radius_top=0.55)  # octagonal roof
    # tier 3 smaller tower: supports + arched openings + hexagonal roof
    box("trim", -0.85, 0.85, -12.92, -11.22, 15.55, 15.78)
    for cu in (-0.72, 0.72):
        for cv in (-12.79, -11.35):
            box("trim", cu-0.09, cu+0.09, cv-0.09, cv+0.09, 15.78, 16.55)
    C(0, -12.1)
    for face in [seg(-0.85, -12.92, 0.85, -12.92), seg(-0.85, -11.22, -0.85, -12.92),
                 seg(0.85, -12.92, 0.85, -11.22)]:
        B.arch(*face, 0.5, 0.85, 15.85, 16.50, "accent")
    p = T(0, -12.07); g.cylinder("roof", [p[0], 16.55, -p[1]], 1.28, 0.95, segments=6, radius_top=0.08)  # hexagonal roof
    box("trim", -0.05, 0.05, -12.12, -12.02, 17.42, 18.05)  # wooden cross
    box("trim", -0.28, 0.28, -12.12, -12.02, 17.78, 17.88)
    return B

def main():
    B = build()
    write_model(REF, "Saint John the Baptist Catholic Church", GERS, B,
                [0.94, 0.93, 0.89, 1], [0.60, 0.61, 0.60, 1], [0.20, 0.24, 0.30, 1],
                EAVE, 18.05,
                "Manual bespoke from NRHP Section 7 and Photos pp.1,3,5 viewed; eave 6.6m ridge 11.0m, "
                "three-tier tower+cross 18.05m photo proportion (Overture ML 7.08m ~eave, placeholder total low). "
                "No generic generator, no photo textures.",
                texture="clapboard")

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
        _repo / "models/montana/by-gers/3b276a44-7028-44b6-b52f-e7554942e27f/model.gltf",
        _here.parent / "models-by-gers/3b276a44-7028-44b6-b52f-e7554942e27f.gltf",
        _repo / "public/models/montana/86000585.gltf",
        _here / "model.gltf",
        _here / "86000585.gltf",
        _here / "3b276a44-7028-44b6-b52f-e7554942e27f.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 86000585 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 86000585 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
