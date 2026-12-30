#!/usr/bin/env python3
"""MANUAL bespoke: Lucy Building (90000656), Missoula, 1909, A.J. Gibson.
Read S7 + Photos pp.1,3 (captions 2,4; p.1 view SE, p.3 view W).
Evidence: rectangular two-story commercial, flat roof, projecting
welded metal cornice with molded fascia, modillions and dentils;
stretcher-bond high-fire brick, raised brick belt courses above and
below upstairs windows with polychroming, quoined corners, alternating
polychrome courses at upstairs window edges; wood double-hung 1/1
side windows, front mixed 1/1 + fixed; first floor remodeled ribbon
plate glass, metal alloy frames, corrugated metal band between upper
front facade and street level; large green canvas awning along front
and north side (photo: deep curved canopy wrapping NW corner);
recessed entry, double wood doors with large vertical windows; square
polychrome inset section at rear of north side with centred window,
flanking 4/4 windows, 1/4 window above; rear common brick facing
parking lot (photo p.3: east end nearly blank, one small upper
window, south long facade upper windows over plain ground floor).
SE corner of Higgins Ave (west front) and E. Pine St (north side).
Footprint rectangle 23.8 x 37.0 m fits: north 12 upper bays, west 8.
Overture height 9.27 m kept (tall 2-storey commercial + cornice).
Overture name 'Wyckman Building' is a later tenant name (photo sign),
not a join error. Plan x=east y=north, centroid origin.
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
from manual_lib import footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'90b88dba-335d-4ffd-9f0a-5f57b906081d','version':2,
  'outline':[[-113.9932997,46.8729317],[-113.9934289,46.8727356],[-113.9929842,46.8726],[-113.9928575,46.8727953],[-113.9932997,46.8729317]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder

REF, GERS = "90000656", "90b88dba-335d-4ffd-9f0a-5f57b906081d"
TOP = 9.27

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    NWc, SWc, SEc, NEc = pts[0], pts[1], pts[2], pts[3]
    C = [0.0, 0.0]
    west, north, east, south = (SWc, NWc), (NWc, NEc), (NEc, SEc), (SEc, SWc)
    for a, b in (west, north, east, south):
        B.wall(a, b, TOP, "wall", 0, 0, C)
        B.strip(a, b, 0, 0.45, "trim", 0.06, C)            # concrete foundation
        B.strip(a, b, 4.62, 4.88, "wall", 0.12, C)         # belt course below upper windows
        B.strip(a, b, 8.02, 8.28, "wall", 0.12, C)         # belt course above
        B.strip(a, b, 8.52, 8.82, "trim", 0.20, C)         # metal cornice fascia
        B.strip(a, b, 8.82, TOP, "trim", 0.34, C)          # projecting cornice cap
    B.roof_slab([SWc, NWc, NEc, SEc], 8.95, "roof")
    # dentils under cornice on street facades (north + west)
    for a, b in (north, west):
        n_f, L_f = B.outward(a, b, C)
        count = int(L_f / 0.55)
        for i in range(count):
            B.rect(a, b, (i + 0.5) / count, 0.22, 8.28, 8.52, "trim", 0.16, C)
    # quoined corners: alternating light blocks at NW/NE/SW corners
    for a, b, t0 in [(north[0], north[1], 0.012), (north[0], north[1], 0.988),
                     (west[0], west[1], 0.02), (west[0], west[1], 0.98),
                     (south[0], south[1], 0.988)]:
        for i in range(7):
            if i % 2 == 0:
                B.rect(a, b, t0, 0.85, 4.95 + i * 0.52, 5.42 + i * 0.52, "trim", 0.09, C)
    # upper windows: north 12, west 8, south 12 (1/1 double-hung, polychrome edge)
    for a, b, n_bays in [(north[0], north[1], 12), (west[0], west[1], 8),
                         (south[0], south[1], 12)]:
        for i in range(n_bays):
            t = (i + 0.5) / n_bays
            B.window(a, b, t, 1.08, 5.12, 7.92, mullions=0, transom=True, ref=C)
            B.rect(a, b, t, 1.34, 5.02, 5.16, "trim", 0.10, C)   # polychrome sill course
    # east end: nearly blank (p.3), one small upper window + door
    B.window(east[0], east[1], 0.30, 0.85, 5.6, 7.2, ref=C)
    B.door(east[0], east[1], 0.72, w=1.1, h0=0.12, h1=2.7, ref=C)
    # polychrome inset section, rear of north side (east end of north face)
    B.rect(north[0], north[1], 0.955, 3.1, 3.4, 8.3, "trim", 0.05, C)
    B.window(north[0], north[1], 0.955, 0.95, 5.2, 7.4, ref=C)
    B.window(north[0], north[1], 0.955, 0.8, 7.55, 8.2, ref=C)
    # ground street facades: ribbon plate glass + corrugated band
    for a, b, n_bays in [(north[0], north[1], 12), (west[0], west[1], 8)]:
        B.rect(a, b, 0.5, 999, 0, 0, "accent", 0.0, C) if False else None
        n_f, L_f = B.outward(a, b, C)
        B.strip(a, b, 0.55, 3.35, "accent", 0.07, C)             # ribbon plate glass
        B.strip(a, b, 3.42, 4.58, "roof", 0.10, C)               # corrugated metal band
        for i in range(n_bays + 1):                              # alloy mullions + ribs
            t = i / n_bays
            B.rect(a, b, t, 0.14, 0.55, 3.35, "trim", 0.10, C)
            B.rect(a, b, t, 0.10, 3.42, 4.58, "trim", 0.13, C)
        B.strip(a, b, 0.10, 0.55, "trim", 0.09, C)               # bulkhead
    # recessed corner entry: double wood doors on west face near NW corner
    B.door(west[0], west[1], 0.93, w=1.9, h0=0.12, h1=3.05, ref=C, transom_h=0.4)
    B.door(north[0], north[1], 0.045, w=1.4, h0=0.12, h1=3.0, ref=C)
    # south ground: plain service elevation, sparse doors/windows (p.3)
    for t in (0.18, 0.5, 0.82):
        B.window(south[0], south[1], t, 1.2, 1.1, 3.0, mullions=1, ref=C)
    for t in (0.34, 0.66):
        B.door(south[0], south[1], t, w=1.15, h0=0.12, h1=2.8, ref=C)
    # large canvas awning wrapping west front + north side, curved profile
    def awning(a, b):
        n_f, L_f = B.outward(a, b, C)
        # three-segment curved canopy: inner high, belly, outer fascia
        prof = [(0.05, 4.42), (0.95, 4.08), (1.75, 3.72), (2.0, 3.62)]
        for (o0, h0), (o1, h1) in zip(prof, prof[1:]):
            g.quad("accent",
                   P([a[0] + n_f[0] * o0, a[1] + n_f[1] * o0], h0),
                   P([b[0] + n_f[0] * o0, b[1] + n_f[1] * o0], h0),
                   P([b[0] + n_f[0] * o1, b[1] + n_f[1] * o1], h1),
                   P([a[0] + n_f[0] * o1, a[1] + n_f[1] * o1], h1), u=8, v=1)
        # outer fascia band
        B.strip([a[0] + n_f[0] * 2.0, a[1] + n_f[1] * 2.0],
                [b[0] + n_f[0] * 2.0, b[1] + n_f[1] * 2.0], 3.28, 3.62, "accent", 0.0, C)
    awning(west[0], west[1])
    awning(north[0], north[1])
    # small roof vent/chimney (photo p.1)
    g.box("wall", [6.0, 9.45, -2.0], [0.9, 1.1, 0.9])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lucy Building", GERS, B,
                [0.62, 0.45, 0.34, 1], [0.38, 0.36, 0.34, 1], [0.13, 0.19, 0.16, 1],
                8.82, TOP,
                "Manual bespoke from S7+Photos pp.1,3 viewed. 2-storey high-fire brick 23.8x37m, "
                "projecting dentilled metal cornice 9.27m (Overture kept), belt courses, quoined "
                "corners, 12/8/12 upper 1/1 windows, ribbon plate glass + corrugated band, curved "
                "canvas awning wrapping west+north, blank east end, polychrome inset. "
                "No generator, no photo textures.", texture="brick")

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
        _repo / "models/montana/by-gers/90b88dba-335d-4ffd-9f0a-5f57b906081d/model.gltf",
        _here.parent / "models-by-gers/90b88dba-335d-4ffd-9f0a-5f57b906081d.gltf",
        _repo / "public/models/montana/90000656.gltf",
        _here / "model.gltf",
        _here / "90000656.gltf",
        _here / "90b88dba-335d-4ffd-9f0a-5f57b906081d.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000656 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000656 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
