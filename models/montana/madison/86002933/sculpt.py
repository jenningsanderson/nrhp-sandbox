# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'0201efa5-d48f-4488-9b5f-489ce544e9c5','version':4,
  'outline':[[-112.195117,45.454548],[-112.195079,45.454484],[-112.194957,45.454519],[-112.194995,45.454584],[-112.195117,45.454548]]},
]
footprints.use(FOOTPRINTS, name="O'Brien, William, House")
from _t4_helpers import F, finish
# William O'Brien House, Sheridan. Text: Italianate brick, hip roof, 2st
# square front section + 1st hip rear wing w/ enclosed porch, south 3-bay
# facade entry eastern bay double doors segmental arch, small hip entry
# porch square bracketed posts, 1/1 sash segmental arches stone lintels,
# west 1st angled bay 3 openings, 1st brick rear extension + shed enclosed
# porch west, east projection 2 windows/floor, corbeled rear chimney,
# rubblestone foundation, overhanging eaves wide fascia, standing-seam
# metal roof. Photos SW/S/W/NE/SE: red brick, light metal hips, bay, porch.
# Footprint rect 10.3x7.7/80m2 rotated grid; front=-v (south), rear=+v.
b = B("86002933", wall=(0.52,0.32,0.26), roof=(0.48,0.48,0.46),
      trim=(0.88,0.85,0.78), accent=(0.40,0.22,0.18))
b.colors["brick"] = (0.52,0.32,0.26)
f = F(b, 22)
# 2st front (south) block + 1st rear wing, inside footprint envelope
f.walls(0.2, -0.95, 8.6, 5.9, 0.6, mat="stone")  # indep: squarer 2st front block
f.walls(0.2, -0.95, 8.6, 5.9, 6.35, 0.55)
f.walls(0.2, -0.95, 8.85, 6.15, 6.38, 6.02, mat="trim")  # indep: fascia band walls-only (box top read as pediment)
f.hip(0.2, -0.95, 8.6, 5.9, 6.35, 8.20, over=0.55, ridge_frac=0.38)
f.walls(-0.7, 2.95, 6.4, 2.1, 3.45, mat="wall")          # rear wing/extension
f.hip(-0.7, 2.95, 6.4, 2.1, 3.45, 4.70, over=0.45, ridge_frac=0.5)
# south 3-bay facade: entry eastern bay (+u), 2 windows, 3 above, arched
f.panels(0.2, -0.95, 8.6, 5.9, "-v", 3, 1.0, 2.9, w=0.82, arch=True, door_at=2)  # indep: tall narrow 1/1 sash
f.panels(0.2, -0.95, 8.6, 5.9, "-v", 3, 3.9, 5.75, w=0.82, arch=True)
# small hip entry porch, square posts
f.porch(2.35, -0.95, 2.4, 5.9, "-v", h=3.05, depth=1.30, posts=2, frac=0.95, rail=False)  # indep: porch aligned to eastern entry bay
f.hip(2.35, -4.55, 2.6, 1.5, 3.3, 4.0, over=0.25, ridge_frac=0.35)
# indep render3 iterate: duplicate porch posts removed (helper posts remain)  # square entry posts, thickened after render1
# west angled bay 1st, 3 segmental openings
f.walls(-4.55, -2.0, 1.05, 3.0, 3.15)
f.hip(-4.55, -2.0, 1.05, 3.0, 3.15, 3.85, over=0.3, ridge_frac=0.3)
f.panels(-4.55, -2.0, 1.05, 3.0, "-u", 1, 1.0, 2.7, w=0.82, arch=True)
f.panels(-4.55, -2.0, 1.05, 3.0, "-v", 1, 1.0, 2.7, w=0.72, arch=True)
f.panels(-4.55, -2.0, 1.05, 3.0, "+v", 1, 1.0, 2.7, w=0.72, arch=True)
f.panels(0.2, -0.95, 8.6, 5.9, "-u", 2, 3.9, 5.75, w=0.82, arch=True, ts=[0.35, 0.75])
# east projection: 2 windows each floor + narrow south wall window/floor
f.panels(0.2, -0.95, 8.6, 5.9, "+u", 2, 1.0, 2.9, w=0.82, arch=True, ts=[0.3, 0.72])
f.panels(0.2, -0.95, 8.6, 5.9, "+u", 2, 3.9, 5.75, w=0.82, arch=True, ts=[0.3, 0.72])
# rear wing: west door+window, east door flanked windows, enclosed porch W
f.panels(-0.7, 2.95, 6.4, 2.1, "-u", 2, 1.0, 2.65, w=0.82, arch=True, door_at=0)
f.panels(-0.7, 2.95, 6.4, 2.1, "+u", 3, 1.0, 2.65, w=0.78, arch=True, door_at=1)
f.walls(-4.55, 2.5, 1.15, 2.7, 2.8, mat="trim")          # shed enclosed porch
f.box("roof", -4.6, 2.5, 2.8, 3.02, 1.45, 3.0)
f.panels(-4.55, 2.5, 1.15, 2.7, "-u", 2, 1.15, 2.5, w=0.8)
f.panels(0.2, -0.95, 8.6, 5.9, "+v", 1, 3.9, 5.75, w=0.82, arch=True, ts=[0.72])  # north 2nd
f.chimney(1.8, 2.9, 5.9, s=0.8)                          # corbeled rear chimney
finish(b, eave=6.35, total=8.20,
  height_source="2st front + hip from text/photos; Overture height 5.27m approx eave, ridge estimated from photos",
  quotes=["Text: Italianate brick hip, 2st square front + 1st hip rear wing, south 3-bay entry east bay, hip entry porch square posts, segmental-arch 1/1 sash stone lintels, west angled bay, rear extension+enclosed porch, east projection, corbeled chimney, rubblestone foundation, standing-seam metal roof",
          "Photos SW/S/W/NE/SE viewed: red brick, light metal hips, west bay, entry porch, rear wing"],
  gaps=["Contributing NW garage outside footprint, omitted",
        "Segmental arches/brackets simplified to trim panels"],
  mismatch="Footprint 80m2 rect; composed front block+rear wing+bay inside envelope",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '80m2 rect; front square-ish + rear wing compressed inside envelope, address/road fit, not clearly wrong', 'changes': ['Fascia box top removed (read as cream pediment under hip)', 'Front block deepened toward square per text; entry porch realigned to eastern bay (was offset)', 'Sash narrowed/tall, segmental arches slimmed, brick muted'], 'gaps': ['Footprint 80m2 compresses front+rear wing; rear wing depth understated inside envelope']},
  held=False,
  photo_pages="Photos PDF pp.1,3,5,7,9 (SW,S,W,NE,SE)")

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
        _repo / "models/montana/by-gers/0201efa5-d48f-4488-9b5f-489ce544e9c5/model.gltf",
        _here.parent / "models-by-gers/0201efa5-d48f-4488-9b5f-489ce544e9c5.gltf",
        _repo / "public/models/montana/86002933.gltf",
        _here / "model.gltf",
        _here / "86002933.gltf",
        _here / "0201efa5-d48f-4488-9b5f-489ce544e9c5.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 86002933 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 86002933 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
