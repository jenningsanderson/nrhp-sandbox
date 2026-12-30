#!/usr/bin/env python3
"""Bestwick's Market, Alberton (96001600) — manual bespoke model.
Evidence (nomination Text): "two-story, wooden, falsefront commercial building";
"finished in clapboard"; "central, recessed storefront entry flanked by chamfered
piers"; "Windows above the storefront ... original 2-over-2, double hung";
"roof over the original market is gabled ... over the middle and eastern portions,
the roof is a shed. The entire building is covered with metal roofing";
"Two brick interior chimneys"; materials wood walls/metal roof/concrete foundation.
Photos pp.1,3 viewed: white clapboard false front, 2 shuttered upper windows,
full-width flat awning on posts, plate-glass storefront, lower 1-story additions
stepping down to the east, gable roof visible behind false front on west side.
Footprint (5.9x12.4m) matches only the original 2-story western block; the
eastern additions are absent from the Overture polygon -> footprintMismatch.
Overture height 4.61m contradicts 2 stories; eave set from stories."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, json
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'840fedb8-684a-4b15-bf1b-0986a3533ff1','version':4,
  'outline':[[-114.4779513,47.0036632],[-114.477997,47.0035559],[-114.4779228,47.0035412],[-114.477877,47.0036485],[-114.4779513,47.0036632]]},
]
footprints.use(FOOTPRINTS, name="Bestwick's Market")
ROOT = _REPO
REF = "96001600"; rec = record(REF)
b = B(REF, wall=(0.92,0.90,0.85), roof=(0.58,0.58,0.55), trim=(0.92,0.90,0.84), accent=(0.25,0.32,0.28))
FRONT = 3  # short NE edge
b.walls(0.5, 0, "stone")                 # concrete foundation band
b.walls(6.3, 0.4)                        # two-story clapboard block
b.colors["brick"]=(0.52,0.32,0.24)
b.gable_roof(6.3, 7.15)  # ridge below false-front cornice (photo pp.1,3); was 7.9 poking through parapet                   # gabled metal roof behind false front
# false-front parapet panel rising above eave on front edge
a, c = b.edges()[FRONT]; n, L = b.outward(a, c)
p = lambda t, off: [a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off]
b.quad("wall", b.P(p(0,0.05),5.6), b.P(p(1,0.05),5.6), b.P(p(1,0.05),7.45), b.P(p(0,0.05),7.45))
b.quad("trim", b.P(p(0,0.12),7.45), b.P(p(1,0.12),7.45), b.P(p(1,0.12),7.68), b.P(p(0,0.12),7.68))  # bracketed cornice cap
b.face_openings(FRONT, 3, 0.5, 2.7, w=1.5, door_at=1)   # plate-glass storefront + recessed entry
b.face_openings(FRONT, 2, 3.9, 5.6, w=0.95)             # 2 shuttered upper windows (photo)
b.porch(FRONT, width_frac=0.98, h=3.05, depth=1.7)      # flat metal awning on posts (photo)
for e in (0, 2):                                        # side elevations: 2-over-2 windows
    b.face_openings(e, 3, 3.9, 5.5, w=0.9)
    b.face_openings(e, 2, 1.0, 2.5, w=0.9)
b.box("brick",b.cx-1.5,b.cy-2.0,6.6,8.0,0.5,0.5); b.box("brick",b.cx+1.0,b.cy+1.5,6.6,8.0,0.5,0.5)  # slim brick chimneys  # two brick chimneys
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": (rec["match"].get("addr") or [None,None,None])[2], "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/mineral/96001600/sculpt.py", "iterations": 3,
   "gaps": ["Overture footprint covers only original 2-story western block; lower eastern false-front additions (photos) absent from polygon, not modeled",
            "shutters/signage not modeled", "awning is non-historic per nomination, modeled as seen in photos"],
   "footprintMismatch": True},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["two-story, wooden, falsefront commercial building", "finished in clapboard with vertical board corner trim",
     "central, recessed storefront entry flanked by chamfered piers", "roof over the original market is gabled",
     "entire building is covered with metal roofing", "Two brick interior chimneys are visible"]},
 "form": {"stories": 2, "roof": "gable behind false-front parapet, metal", "material": "white clapboard wood frame"},
 "heights": {"eaveM": 6.3, "totalM": 7.68, "overtureHeightM": rec["match"]["heightM"], "heightSource": "nomination stories (Overture 4.61m contradicts 2-story false front)"},
 **stats}
meta["independentReview"] = {"verdict": "fixed", "held": False, "footprintMismatch": True, "footprintAssessment": "Honest/incomplete, not wrong building: 5.9x12.4m polygon is original 2-story western block only; lower eastern false-front additions in photos absent, so model is partial building.", "fixes": ["ridge lowered 7.9->7.15m below raised false-front cornice (gable triangle poked through parapet in render2)", "lighter clapboard/metal roof", "brick chimneys colored (were wall-cream)"], "remaining": ["eastern additions unmodeled (no polygon)", "shutters/signage unmodeled"]}
(out.parent/"metadata.json").write_text(json.dumps(meta, indent=1))
print(REF, stats)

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
        _repo / "models/montana/by-gers/840fedb8-684a-4b15-bf1b-0986a3533ff1/model.gltf",
        _here.parent / "models-by-gers/840fedb8-684a-4b15-bf1b-0986a3533ff1.gltf",
        _repo / "public/models/montana/96001600.gltf",
        _here / "model.gltf",
        _here / "96001600.gltf",
        _here / "840fedb8-684a-4b15-bf1b-0986a3533ff1.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96001600 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96001600 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
