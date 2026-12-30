#!/usr/bin/env python3
"""MANUAL bespoke: Zip Auto (90000658), Missoula, 1937, H.E. Kirkemo, Art Moderne.
Read S7 + Photos pp.1,3 (captions 2,4: looking SSW / NE). Evidence: one-story
poured concrete L-shaped repair shop, flat roof, four Main Street (north) bays,
large multipane garage doors/windows, decorative inset stripping, two primary
facades (W Main + W Front), slightly projecting sheet-metal-covered concrete
cornice, easternmost north bay ~1.5 ft taller with ZIP over vertical AUTO SHOP
letters separated by inset chevrons (modeled as blank sign panels + chevron
geometry, NO lettering), entry door + plate glass under horizontal transom band,
three west garage bays divided by concrete piers w/ vertical inset stripping +
plinths, horizontal stripping above doors, projecting neon sign at right angles
(blank pylon, no lettering), south ZIP AUTO SERVICE over garage doors (blank
band), L ell on south side w/ south-facing multipane garage door, west-facing
metal multipane window, rounded ell corners, painted white (once unpainted).
Footprint: 12-pt polygon used as-is for walls; NE edge is Main St facade,
SW edge is south facade, narrow SE strip is the ell (only ~3.4 m wide in
polygon - garage door width constrained, flagged). West jogs in polygon kept.
Heights: manifest 9.0 m class-default rejected (one story, photo proportion):
parapet 5.2 m, ZIP bay 5.65 (1.5 ft taller), sign pylon top 6.3."""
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
 {'gersId':'877d2b5b-07b8-4c02-aa34-40942c532c8e','version':1,
  'outline':[[-113.9977496,46.871692],[-113.9976234,46.8718919],[-113.9978168,46.871949],[-113.997828,46.8719313],[-113.9979311,46.8719618],[-113.9979714,46.871898],[-113.9980032,46.8719074],[-113.9980199,46.8718809],[-113.9979875,46.8718578],[-113.9979814,46.8718135],[-113.997764,46.8717494],[-113.9977923,46.8717046],[-113.9977496,46.871692]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
REF, GERS = "90000658", "877d2b5b-07b8-4c02-aa34-40942c532c8e"
PARAPET = 5.2

def garage(B, a, b, t, w=4.3, h0=0.25, h1=3.55):
    """Multipane overhead garage door: glass grid geometry."""
    B.rect(a, b, t, w, h0, h1, mat="accent", trim=True, mullions=3)
    n, L = B.outward(a, b)
    for h in (h0 + (h1 - h0) * f for f in (0.25, 0.5, 0.75)):
        B.rect(a, b, t, w, h - 0.04, h + 0.04, mat="trim", trim=False, mullions=0)
    B.rect(a, b, t, w, h0, h0 + 0.35, mat="trim", trim=False, mullions=0)  # panelled base

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    # NE polygon bulge/notch (pts[2],pts[3]) straightened to photo facade plane
    pts = [pts[0], pts[1], pts[4], pts[5], pts[6], pts[7], pts[8], pts[9], pts[10], pts[11]]
    # reindex: 0 ell SE,1 facade E,2 facade W,3.. west jogs,7 south W,8 south E,9 ell SW
    # walls follow footprint polygon; parapet + cornice strips; flat roof
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i + 1) % len(pts)]
        B.wall(a, bb, PARAPET, "wall", 0, 0)
        B.strip(a, bb, 0, 0.45, "trim", 0.06)                    # plinth
        B.strip(a, bb, PARAPET - 0.32, PARAPET - 0.08, "trim", 0.16)  # cornice
        B.strip(a, bb, PARAPET - 0.08, PARAPET, "wall", 0.10)
    for i, j, k in bm.ear_clip([list(p) for p in pts]):
        g.triangle("roof", P(pts[i], PARAPET - 0.18), P(pts[j], PARAPET - 0.18),
                   P(pts[k], PARAPET - 0.18), normal=[0, 1, 0])
    # --- north (Main St) facade: straight plane pts[2] (W) -> pts[1] (E) ---
    A, Bb = pts[2], pts[1]
    B.rect(A, Bb, 0.905, 4.6, PARAPET - 0.1, 5.65, mat="wall", trim=False, mullions=0)
    B.rect(A, Bb, 0.905, 4.6, 5.55, 5.68, mat="trim", trim=False, mullions=0)
    B.rect(A, Bb, 0.905, 3.9, 3.95, 5.5, mat="trim", trim=False, mullions=0)
    for t in (0.862, 0.905, 0.948):
        for j in range(3):
            h = 4.15 + j * 0.42
            B.poly(A, Bb, t, 0.62, [(-0.5, h), (0, h + 0.3), (0.5, h),
                   (0.5, h + 0.14), (0, h + 0.44), (-0.5, h + 0.14)], "accent", 0.11)
    B.rect(A, Bb, 0.905, 4.3, 3.35, 3.85, mat="accent", trim=True, mullions=2)
    B.door(A, Bb, 0.875, w=1.1, h0=0.2, h1=3.25, transom=False)
    B.rect(A, Bb, 0.94, 1.7, 0.55, 3.25, mat="accent", trim=True, mullions=1)
    B.rect(A, Bb, 0.40, 17.5, 3.95, 4.62, mat="trim", trim=False, mullions=0)
    for h in (4.78, 4.98):
        B.rect(A, Bb, 0.40, 17.5, h, h + 0.07, mat="accent", trim=False, mullions=0)
    for t in (0.14, 0.40, 0.66):
        garage(B, A, Bb, t)
    for t in (0.015, 0.27, 0.53, 0.79):
        B.rect(A, Bb, t, 0.85, 0.45, 4.62, mat="wall", trim=False, mullions=0)
        for dt in (-0.012, 0.0, 0.012):
            B.rect(A, Bb, t + dt, 0.09, 0.6, 4.5, mat="accent", trim=False, mullions=0)
        B.rect(A, Bb, t, 1.0, 0.0, 0.5, mat="trim", trim=False, mullions=0)
    n, L = B.outward(A, Bb)
    cx = A[0] + (Bb[0] - A[0]) * 0.72; cy = A[1] + (Bb[1] - A[1]) * 0.72
    yaw = math.atan2(-(Bb[1] - A[1]) / L, (Bb[0] - A[0]) / L)
    g.box("accent", [cx + n[0] * 0.85, 5.05, -(cy + n[1] * 0.85)], [0.28, 2.5, 1.9], yaw=yaw)
    g.box("trim", [cx + n[0] * 0.85, 6.32, -(cy + n[1] * 0.85)], [0.34, 0.12, 1.98], yaw=yaw)
    # --- south facade: pts[9] -> pts[10], garage doors + blank sign band ---
    C, D = pts[7], pts[8]
    B.rect(C, D, 0.5, 16.5, 4.05, 4.85, mat="trim", trim=False, mullions=0)
    for h in (4.95, 5.1):
        B.rect(C, D, 0.5, 16.5, h, h + 0.07, mat="accent", trim=False, mullions=0)
    for t in (0.16, 0.42, 0.68):
        garage(B, C, D, t, w=3.9)
    B.door(C, D, 0.90, w=1.1, h0=0.2, h1=2.9, transom=False)
    for t in (0.03, 0.29, 0.55, 0.80):
        B.rect(C, D, t, 0.8, 0.45, 4.85, mat="wall", trim=False, mullions=0)
        B.rect(C, D, t, 0.09, 0.6, 4.7, mat="accent", trim=False, mullions=0)
    # --- ell: south garage door (pts[11]->pts[0]), west multipane window ---
    garage(B, pts[9], pts[0], 0.5, w=2.6, h1=3.3)
    B.rect(pts[8], pts[9], 0.5, 3.4, 1.0, 3.4, mat="accent", trim=True, mullions=3)
    for h in (1.8, 2.6):
        B.rect(pts[8], pts[9], 0.5, 3.4, h, h + 0.07, mat="trim", trim=False, mullions=0)
    # rounded ell corner: cylinder at pts[0]
    g.cylinder("wall", [pts[0][0], 0, -pts[0][1]], 0.55, PARAPET, segments=12)
    # west side windows (pts[8]->pts[9])
    for t in (0.3, 0.7):
        B.rect(pts[6], pts[7], t, 1.4, 1.2, 3.2, mat="accent", trim=True, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Zip Auto", GERS, B,
                [0.90, 0.89, 0.86, 1], [0.38, 0.37, 0.36, 1], [0.14, 0.17, 0.20, 1],
                PARAPET, 6.38,
                "Manual bespoke from S7+Photos pp.1,3 viewed. White painted concrete Art Moderne, "
                "flat roof parapet 5.2m (manifest 9.0 class-default rejected), ZIP bay 5.65m w/ "
                "chevron sign field (no lettering), 3 multipane garage bays N + 3 S, inset "
                "stripping piers, projecting blank sign pylon 6.38m, south ell rounded corner. "
                "Footprint NE bulge/notch straightened to photo facade; ell strip narrow (flagged). No generator, no photo textures.",
                texture="ashlar")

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
        _repo / "models/montana/by-gers/877d2b5b-07b8-4c02-aa34-40942c532c8e/model.gltf",
        _here.parent / "models-by-gers/877d2b5b-07b8-4c02-aa34-40942c532c8e.gltf",
        _repo / "public/models/montana/90000658.gltf",
        _here / "model.gltf",
        _here / "90000658.gltf",
        _here / "877d2b5b-07b8-4c02-aa34-40942c532c8e.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000658 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000658 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
