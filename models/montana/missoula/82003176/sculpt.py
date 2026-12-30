#!/usr/bin/env python3
"""MANUAL bespoke: St. Francis Xavier Church (82003176), 1892, 420 W Pine, Missoula.
Read S7 + Photos p.1 (exterior looking NNW: central square tower, clock,
open belfry, polygonal tent spire + cross, arched main door, round window +
small arch on front flank, granite steps/platform, stone base) and p.3
(interior, not modeled; captions pp.2,4). Text: monumental Romanesque
Revival, central square tower at entrance, cruciform plan 54x122 ft, brick
7-course English bond, 7-ft random stone base w/ sandstone band, granite
stairs/platform, tower brick to gable intersection then wood slightly
higher than gable peak, wooden steeple+cross, tower height 144 ft, six
side bays, transepts in fifth bay (side entrances), polygonal apsidal end,
side wall height 33.5 ft, angle/engaged buttresses, tall rounded-arch
leaded windows, dentils + blind arcading below fascia, steeply pitched
gable roof, metal shingles.
Footprint (u NE 66.6deg = nave axis, v NW): nave u[-17.35,14.35]
v[-8.72,8.74] (35.3 x 17.5 m vs text 37.2 x 16.5 m), transept projections
u[-0.8,5.65] v to +-11.24, polygonal apse to u17.9. Entrance/tower at SW
(u-) end, apse NE. Principal facade = SW tower front (Orange/Pine corner).
Heights NRHP override Overture: eave 33.5 ft = 10.21 m, total to cross
144 ft = 43.89 m; nave peak 18.6 m by photo proportion. Tower projects
1.25 m beyond footprint SW end (interpretation, flagged); transept
projection position in footprint sits mid-nave rather than fifth bay
(flagged, footprint kept).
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
 {'gersId':'46100107-784d-4f9c-9c44-b05b20a202ea','version':2,
  'outline':[[-113.9978945,46.8749235],[-113.9979812,46.874786],[-113.9978779,46.8747556],[-113.99777,46.8747238],[-113.9976834,46.8748613],[-113.9976531,46.8748524],[-113.9976355,46.8748804],[-113.9976197,46.8749054],[-113.99765,46.8749143],[-113.9976049,46.8749859],[-113.997633,46.8750304],[-113.9977442,46.8750631],[-113.9978149,46.8750498],[-113.9978611,46.8749765],[-113.997891,46.8749853],[-113.9979086,46.8749573],[-113.9979244,46.8749323],[-113.9978945,46.8749235]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82003176", "46100107-784d-4f9c-9c44-b05b20a202ea"
A = math.radians(66.6); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, PEAK, TOTAL = 10.21, 18.6, 43.89
# footprint perimeter in uv (from WKB, rounded)
PERIM = [(-0.82, 8.74), (-17.39, 8.76), (-17.35, 0.22), (-17.31, -8.71),
         (-0.75, -8.72), (-0.74, -11.24), (2.64, -11.24), (5.65, -11.24),
         (5.63, -8.74), (14.27, -8.74), (17.93, -4.83), (17.88, 4.37),
         (14.4, 8.73), (5.57, 8.74), (5.56, 11.21), (2.19, 11.21), (-0.84, 11.22)]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [abs(u1 - u0), h1 - h0, abs(v1 - v0)], yaw=-A)
    # perimeter walls + stone base + sandstone band + dentil/arcade strip
    for i in range(len(PERIM)):
        (u0, v0), (u1, v1) = PERIM[i], PERIM[(i + 1) % len(PERIM)]
        seg = S(u0, v0, u1, v1)
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 2.13, "trim", 0.07)
        B.strip(seg[0], seg[1], 2.13, 2.38, "trim", 0.11)
        B.strip(seg[0], seg[1], 9.25, 9.95, "trim", 0.09)
    # nave roof: steep gable ridge along u
    B.roof_quad("roof", (T(-17.7, -9.05), EAVE), (T(14.7, -9.05), EAVE),
                (T(14.7, 0), PEAK), (T(-17.7, 0), PEAK))
    B.roof_quad("roof", (T(14.7, 9.05), EAVE), (T(-17.7, 9.05), EAVE),
                (T(-17.7, 0), PEAK), (T(14.7, 0), PEAK))
    # front (SW) gable triangle + apse half-cone roof fan
    g.triangle("wall", P(T(-17.35, -8.72), EAVE), P(T(-17.35, 8.74), EAVE), P(T(-17.35, 0), PEAK))
    apse = [(14.27, -8.74), (17.93, -4.83), (17.88, 4.37), (14.4, 8.73)]
    for (u0, v0), (u1, v1) in zip(apse, apse[1:]):
        g.triangle("roof", P(T(u0, v0), EAVE), P(T(u1, v1), EAVE), P(T(14.7, 0), PEAK - 0.4))
    # transept roofs: gables ridge along v at u=2.45
    for sgn in (1, -1):
        v_out, v_in = sgn * 11.55, sgn * 6.5
        B.roof_quad("roof", (T(-1.05, v_out), EAVE), (T(-1.05, v_in), EAVE + 1.2),
                    (T(2.45, v_in), 13.6), (T(2.45, v_out), 13.6))
        B.roof_quad("roof", (T(5.95, v_in), EAVE + 1.2), (T(5.95, v_out), EAVE),
                    (T(2.45, v_out), 13.6), (T(2.45, v_in), 13.6))
        g.triangle("wall", P(T(-0.8, sgn * 11.24), EAVE), P(T(5.65, sgn * 11.24), EAVE),
                   P(T(2.45, sgn * 11.24), 13.6))
    # side bays: buttresses + tall arched windows, both sides
    for sgn in (1, -1):
        seg = S(-17.35, sgn * 8.73, 14.35, sgn * 8.73)
        t = lambda u: (u + 17.35) / 31.7
        for u in (-14.6, -9.2, -3.8, 8.6, 12.6):
            B.arch(seg[0], seg[1], t(u), 1.7, 3.4, 8.7)
        for u in (-16.9, -11.9, -6.5, -1.4, 6.4, 10.6, 14.0):
            box_uv("wall", u - 0.45, u + 0.45, sgn * 8.55, sgn * 9.25, 0, 9.25)
            box_uv("trim", u - 0.5, u + 0.5, sgn * 8.55, sgn * 9.3, 9.25, 9.6)
        # transept end: arched side door + round window above
        tseg = S(-0.8, sgn * 11.24, 5.65, sgn * 11.24)
        B.arch(tseg[0], tseg[1], 0.5, 1.9, 0.4, 4.6, mat="accent")
        B.disc(tseg[0], tseg[1], 0.5, 1.15, 7.6, "accent", 0.08, ring=True)
        B.arch(tseg[0], tseg[1], 0.5, 1.1, 5.3, 6.7)
    # apse windows
    for (u0, v0, u1, v1) in [(14.27, -8.74, 17.93, -4.83), (17.93, -4.83, 17.88, 4.37),
                             (17.88, 4.37, 14.4, 8.73)]:
        seg = S(u0, v0, u1, v1)
        B.arch(seg[0], seg[1], 0.5, 1.3, 3.6, 8.4)
    # front facade flanks: arched window + round window + small arch (photo p.1)
    front = S(-17.35, -8.72, -17.35, 8.74)
    tf = lambda v: (v + 8.72) / 17.46
    for v in (-5.9, 5.9):
        B.arch(front[0], front[1], tf(v), 1.6, 3.4, 8.2)
        B.disc(front[0], front[1], tf(v), 1.05, 10.9, "accent", 0.08, ring=True)
    # central tower: brick stage, wood stage, clock, belfry, tent spire, cross
    box_uv("wall", -18.6, -14.8, -2.6, 2.6, 0, 15.5)
    box_uv("trim", -18.72, -14.68, -2.72, 2.72, 0, 2.13)          # stone base
    box_uv("trim", -18.75, -14.65, -2.75, 2.75, 15.5, 15.85)      # cornice
    box_uv("trim", -18.35, -15.05, -2.35, 2.35, 15.85, 20.5)      # wood stage
    tfront = S(-18.6, -2.6, -18.6, 2.6)
    B.arch(tfront[0], tfront[1], 0.5, 2.2, 2.13, 6.6, mat="accent")   # main door
    B.arch(tfront[0], tfront[1], 0.5, 1.5, 8.6, 13.2)                 # tower window
    wfront = S(-18.35, -2.35, -18.35, 2.35)
    B.disc(wfront[0], wfront[1], 0.5, 1.9, 18.3, "trim", 0.09, ring=True)  # clock
    for sgn in (1, -1):
        tside = S(-18.6, sgn * 2.6, -14.8, sgn * 2.6)
        B.arch(tside[0], tside[1], 0.5, 1.2, 8.6, 12.4)
    # granite platform + steps
    box_uv("trim", -20.1, -18.6, -2.9, 2.9, 0, 2.13)
    for i in range(4):
        box_uv("trim", -20.1 - (i + 1) * 0.42, -20.1 - i * 0.42, -1.7, 1.7, 0, 1.7 - i * 0.42)
    # open belfry: corner columns, railing, entablature
    box_uv("trim", -18.6, -14.8, -2.6, 2.6, 20.5, 20.85)
    for (u, v) in [(-18.25, -2.25), (-18.25, 2.25), (-15.15, -2.25), (-15.15, 2.25),
                   (-18.25, 0), (-15.15, 0), (-16.7, -2.25), (-16.7, 2.25)]:
        c = T(u, v); g.cylinder("accent", [c[0], 20.85, -c[1]], 0.17, 4.15, segments=8)
    box_uv("accent", -18.45, -14.95, -2.45, 2.45, 21.55, 21.75)   # railing band
    box_uv("trim", -18.85, -14.55, -2.85, 2.85, 25.0, 25.55)      # entablature
    # polygonal tent spire + cross to 144 ft
    c = T(-16.7, 0)
    g.cylinder("roof", [c[0], 25.55, -c[1]], 3.55, 15.45, segments=8, radius_top=0.06)
    box_uv("accent", -16.82, -16.58, -0.12, 0.12, 40.6, TOTAL)
    box_uv("accent", -16.82, -16.58, -0.85, 0.85, 42.35, 42.6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Francis Xavier Church", GERS, B,
      [0.52, 0.30, 0.24, 1], [0.28, 0.28, 0.30, 1], [0.16, 0.20, 0.26, 1], EAVE, TOTAL,
      "Manual bespoke from S7 + Photos p.1 exterior / p.3 interior viewed. Romanesque Revival cruciform brick church: 7ft stone base, six bays with buttresses + tall arched leaded windows, dentil/blind-arcade strip, transept side entrances, polygonal apse, steep metal-shingle gable (peak 18.6m), central square tower brick+wood stages, clock, open belfry, polygonal tent spire + cross. NRHP heights override Overture: eave 10.21m (33.5ft), total 43.89m (144ft). Tower projects 1.25m beyond footprint SW end; transept position per footprint. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/46100107-784d-4f9c-9c44-b05b20a202ea/model.gltf",
        _here.parent / "models-by-gers/46100107-784d-4f9c-9c44-b05b20a202ea.gltf",
        _repo / "public/models/montana/82003176.gltf",
        _here / "model.gltf",
        _here / "82003176.gltf",
        _here / "46100107-784d-4f9c-9c44-b05b20a202ea.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 82003176 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 82003176 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
