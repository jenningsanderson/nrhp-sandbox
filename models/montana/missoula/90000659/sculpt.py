#!/usr/bin/env python3
"""MANUAL bespoke model: Montgomery Ward, Missoula (90000659).

Read Section 7 + Photos PDF pp.1,3 (captions pp.2,4). Evidence:
"large, rectangular three-bay, three-story brick commercial building
with flat roof, quoined corners"; "cornice ... concrete coping and
short balustrades of cast concrete marking the side bays"; "clock with
cast concrete ornamentation ... center of the building just below the
cornice"; side bays of front (east) facade "two-story, vertical, wood
frame windows, each containing large eight-over-twelve, double-hung
windows ... hoods with corner brackets. Cast concrete balustrades ...
at the base of each set of windows"; "painted concrete belt course
over a corbelled brick belt course divides the upper two stories from
the first story"; two modern entryways, projecting multipane display
bays; south side three historic vertical double-hung windows, street
level multipane flush; north windows "smaller and nearly all square
modern, metal frame, multi-pane, awning style"; west side thin
styrofoam coating (1980). Photo p.1: long east front, side-bay tall
windows at both ends, clock plaque center, blank brick center bay.
Photo p.3: south short face, three tall windows.
Footprint: Overture parallelogram 39.3 x 17.8 m, height 10.31 m
(overture-height) kept. No mismatch. No generic generator, no photo
textures; windows/doors/clock/quoins/balustrades are geometry.
Plan x=east, y=north; glTF [x,height,-y]. Edges: 0 south, 1 east
front, 2 north, 3 west.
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
 {'gersId':'e9ba32db-bcbf-4d95-bf8d-41378e95181e','version':2,
  'outline':[[-113.9949506,46.8713961],[-113.9947366,46.8713319],[-113.9945279,46.8716568],[-113.9947419,46.871721],[-113.9949506,46.8713961]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder, footprint, plain_material, P, ROOT

REF, GERS = "90000659", "e9ba32db-bcbf-4d95-bf8d-41378e95181e"
H = 10.31          # Overture height, parapet top
BELT = 4.25        # belt course dividing upper two stories from first

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    E = [(pts[i], pts[(i + 1) % 4]) for i in range(4)]

    def grid_win(a, b, t, w, h0, h1, cols=2, rows=6):
        """Tall multipane window: trim surround, mullion grid, sill."""
        B.window(a, b, t, w, h0, h1, mullions=cols - 1)
        for i in range(1, rows):
            hh = h0 + (h1 - h0) * i / rows
            B.rect(a, b, t, w, hh - 0.03, hh + 0.03, "trim", 0.09)

    def balustrade(a, b, t0, t1, h0, h1):
        """Cast-concrete balustrade: rails + balusters along a face span."""
        n, L = B.outward(a, b)
        B.rect(a, b, (t0 + t1) / 2, (t1 - t0) * L, h1 - 0.09, h1, "trim", 0.16)
        B.rect(a, b, (t0 + t1) / 2, (t1 - t0) * L, h0, h0 + 0.09, "trim", 0.16)
        cnt = max(3, int((t1 - t0) * L / 0.28))
        for i in range(cnt):
            B.rect(a, b, t0 + (t1 - t0) * (i + 0.5) / cnt, 0.09,
                   h0 + 0.09, h1 - 0.09, "trim", 0.16)

    def quoins(a, b, t):
        """Alternating quoined corner blocks near a face end."""
        for i in range(9):
            hh = 0.55 + i * 1.08
            w = 0.85 if i % 2 == 0 else 0.6
            B.rect(a, b, t, w, hh, hh + 0.52, "trim", 0.09)

    def tall_bay_window(a, b, t):
        """Two-story 8-over-12 side-bay window with hood + balustrade base."""
        grid_win(a, b, t, 1.9, 4.75, 9.35, cols=2, rows=8)
        B.rect(a, b, t, 2.35, 9.42, 9.62, "trim", 0.22)          # hood
        n, L = B.outward(a, b)
        for s in (-0.95, 0.95):                                    # corner brackets
            B.rect(a, b, t + s / L, 0.18, 9.05, 9.42, "trim", 0.20)
        balustrade(a, b, t - 1.25 / L, t + 1.25 / L, 4.32, 4.72)  # base balustrade

    # --- massing: brick walls on footprint, flat asphalt roof, parapet ---
    for a, b in E:
        B.wall(a, b, H, "wall")
        B.strip(a, b, H - 0.22, H, "trim", 0.14)        # concrete coping
        B.strip(a, b, H - 0.62, H - 0.22, "wall", 0.10)  # cornice band
        B.strip(a, b, BELT, BELT + 0.28, "trim", 0.16)   # painted concrete belt
        B.dentils(a, b, BELT - 0.24, spacing=0.34)       # corbelled brick belt
        for k in range(3):                               # recessed belt courses
            B.strip(a, b, 3.72 - k * 0.22, 3.80 - k * 0.22, "trim", 0.05)
        B.strip(a, b, 0.0, 0.35, "trim", 0.06)           # concrete foundation
    B.roof_slab(pts, H - 0.28, "roof", inset=0.012)

    # --- east front (edge 1, south->north): three bays ---
    a, b = E[1]; n, L = B.outward(a, b)
    for tc in (0.105, 0.895):                            # slightly projecting side bays
        sub_a = [a[0] + (b[0] - a[0]) * (tc - 0.075), a[1] + (b[1] - a[1]) * (tc - 0.075)]
        sub_b = [a[0] + (b[0] - a[0]) * (tc + 0.075), a[1] + (b[1] - a[1]) * (tc + 0.075)]
        # projecting bay expressed as edge pilasters so window stays proud
        B.pilaster(a, b, tc - 0.075, 0.55, BELT + 0.28, H - 0.62, "wall", 0.20)
        B.pilaster(a, b, tc + 0.075, 0.55, BELT + 0.28, H - 0.62, "wall", 0.20)
        tall_bay_window(a, b, tc)
        balustrade(a, b, tc - 0.07, tc + 0.07, 9.68, 10.28)  # cornice balustrade
    quoins(a, b, 0.018); quoins(a, b, 0.982)
    # clock with cast-concrete ornament, center below cornice
    B.disc(a, b, 0.5, 1.85, 8.95, "trim", 0.10, seg=24)
    B.disc(a, b, 0.5, 1.5, 8.95, "accent", 0.14, seg=24)
    B.rect(a, b, 0.5, 0.09, 8.95, 9.55, "trim", 0.17)    # minute hand
    B.rect(a, b, 0.5 + 0.22 / L, 0.5, 8.90, 8.99, "trim", 0.17)  # hour hand
    for s in (-1.35, 1.35):                              # ornament blocks flanking
        B.rect(a, b, 0.5 + s / L, 0.55, 8.55, 9.35, "trim", 0.09)
    # ground floor: three projecting multipane display bays, two entryways
    for tc in (0.17, 0.5, 0.83):
        grid_win(a, b, tc, 7.6, 0.4, 3.55, cols=6, rows=3)
        B.rect(a, b, tc, 7.9, 3.55, 3.72, "trim", 0.18)  # display bay cap
    for tc in (0.335, 0.665):
        B.door(a, b, tc, w=2.1, h0=0.08, h1=3.15, transom_h=0.45)
        for s in (-1.55, 1.55):                          # flanking plate glass
            grid_win(a, b, tc + s / L, 0.95, 0.35, 3.3, cols=1, rows=2)
        for s in (-2.35, 2.35):                          # paired light fixtures
            cx = a[0] + (b[0] - a[0]) * (tc + s / L) + n[0] * 0.32
            cy = a[1] + (b[1] - a[1]) * (tc + s / L) + n[1] * 0.32
            g.box("accent", [cx, 3.35, -cy], [0.22, 0.85, 0.22])

    # --- south side (edge 0): three historic tall windows ---
    a, b = E[0]
    for tc in (0.24, 0.5, 0.76):
        tall_bay_window(a, b, tc)
        grid_win(a, b, tc, 3.4, 0.4, 3.5, cols=4, rows=3)  # flush multipane street level
    quoins(a, b, 0.03); quoins(a, b, 0.97)
    balustrade(a, b, 0.06, 0.94, 9.68, 10.28)

    # --- north side (edge 2): smaller square awning windows (count inferred) ---
    a, b = E[2]
    for tc in (0.18, 0.39, 0.61, 0.82):
        grid_win(a, b, tc, 1.25, 7.9, 9.15, cols=2, rows=2)
        grid_win(a, b, tc, 1.25, 5.15, 6.4, cols=2, rows=2)
    grid_win(a, b, 0.3, 3.2, 0.4, 3.4, cols=3, rows=2)
    B.door(a, b, 0.72, w=1.6, h0=0.08, h1=2.9, transom_h=0.4)
    quoins(a, b, 0.03); quoins(a, b, 0.97)

    # --- west side (edge 3): blank styrofoam-coated wall, sparse openings ---
    a, b = E[3]
    for tc in (0.25, 0.5, 0.75):
        grid_win(a, b, tc, 1.2, 7.9, 9.15, cols=2, rows=2)
    B.door(a, b, 0.5, w=1.5, h0=0.08, h1=2.9)
    return B

def main():
    B = build()
    bm.facade_texture = plain_material
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Montgomery Ward", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "East and south elevations",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.56, 0.37, 0.29, 1],   # brick (text; photo B/W)
             "roofColor": [0.24, 0.23, 0.22, 1],   # asphalt flat roof
             "accentColor": [0.13, 0.17, 0.21, 1], # dark glazing/doors
             "eaveHeightM": H, "totalHeightM": H,
             "heightNote": "Manual bespoke model from nomination Section 7 + Photos PDF pp.1,3 viewed. Overture footprint 39.3x17.8m and height 10.31m kept; three-bay east front with clock, side-bay two-story 8-over-12 windows, quoined corners, cast-concrete balustrades, belt courses, display bays/entryways; south three tall windows; north square awning windows (count inferred); west blank coated wall. No generic generator, no photo textures."}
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
        _repo / "models/montana/by-gers/e9ba32db-bcbf-4d95-bf8d-41378e95181e/model.gltf",
        _here.parent / "models-by-gers/e9ba32db-bcbf-4d95-bf8d-41378e95181e.gltf",
        _repo / "public/models/montana/90000659.gltf",
        _here / "model.gltf",
        _here / "90000659.gltf",
        _here / "e9ba32db-bcbf-4d95-bf8d-41378e95181e.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000659 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000659 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
