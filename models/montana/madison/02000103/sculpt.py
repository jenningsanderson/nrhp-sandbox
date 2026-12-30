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
 {'gersId':'2bbbaea5-3096-4338-b4b3-7f9932e199f8','version':4,
  'outline':[[-111.9684189,45.3074951],[-111.9685177,45.307399],[-111.968463,45.3073712],[-111.9683643,45.3074673],[-111.9684189,45.3074951]]},
]
footprints.use(FOOTPRINTS, name='Byam, Dr. Don L., House')
from _t4_helpers import F, finish
# Dr Don L Byam House, Nevada City. Text: 2st frame, originally 1863
# false-front 18x40ft, remodeled 1870s gable front remains, gable roof
# perpendicular to street, board-and-batten side walls, wood shingles,
# 2 brick chimneys centrally front+rear above gables, front 6/6 window
# 2nd, two 6/6 + door offset right 1st, boardwalk entry, 14x20ft shed
# addition left rear, rear George Ives jail log cabin (2nd contributing).
# Photos SW/SE/NE: dark weathered vertical boards, steep gable, chimneys.
# Footprint rect 13.1x5.3/69m2 = main block only (5.5x12.2m documented);
# shed addition + jail outside footprint, omitted and labeled.
b = B("02000103", wall=(0.48,0.40,0.32), roof=(0.30,0.26,0.22),
      trim=(0.55,0.48,0.40), accent=(0.35,0.28,0.22))
b.colors["brick"] = (0.52,0.30,0.24)
f = F(b, 53.6)  # u SW->NE long axis; front = -u (SW, Main St)
b.walls(5.55)                                   # actual footprint walls
f.gable(0, 0, 12.7, 5.25, 5.55, 7.80, axis="u", over=0.25)
# front (-u): door offset right, two 6/6 1st, single 6/6 2nd
f.panels(0, 0, 13.35, 5.25, "-u", 3, 1.05,  # indep z-render: panels proud of footprint wall
          2.75, w=0.85, ts=[0.22, 0.5, 0.8], door_at=2)
f.panels(0, 0, 13.35, 5.25, "-u", 1, 3.85, 5.45, w=0.85)
# boardwalk at front
f.box("accent", -7.15, 0, 0.02, 0.18, 1.0, 5.6)
# side walls: sparse 6/6 (photos SE/NE), board-batten suggested by battens
# indep: side walls are near-blank in SE/NE photos; remove invented upper side windows
f.panels(0, 0, 12.7, 5.5, "+v", 2, 1.15, 2.8, w=0.82, ts=[0.30, 0.72])
f.panels(0, 0, 12.7, 5.5, "-v", 1, 1.15, 2.8, w=0.82, ts=[0.45])
for side in (1, -1):  # vertical battens, side walls
    du = -5.9
    while du <= 5.9:
        f.box("accent", du, side*2.66, 0.1, 5.5, 0.13, 0.07); du += 0.85
# rear (+u) gable: window + door toward shed addition side
f.panels(0, 0, 13.35, 5.25, "+u", 1, 1.1, 2.75, w=0.85, ts=[0.38])  # indep: rear door is in omitted shed addition
f.panels(0, 0, 13.35, 5.25, "+u", 1, 3.9, 5.4, w=0.85)
f.chimney(-5.55, 0, 8.55)  # front gable peak
f.chimney(5.55, 0, 8.55)   # rear gable peak
finish(b, eave=5.55, total=8.55,
  height_source="2 stories + steep gable from text/photos; Overture height 3.02m is main-block underestimate, not used",
  quotes=["Text: 2st frame 18x40ft, 1870s gable front, board-and-batten sides, wood shingle gable perpendicular to street, 6/6 windows (front 1 up, 2+door offset right down), brick chimneys front+rear gable peaks, 14x20 shed addition left rear, rear Ives jail cabin",
          "Photos SW/SE/NE viewed: dark weathered vertical boards, steep gable, peak chimneys, boardwalk"],
  gaps=["14x20ft shed addition and George Ives jail are outside the matched footprint and omitted (labeled, not invented inside it)",
        "6-over-6 lights simplified to panels; muslin/wallpaper interior not modeled"],
  mismatch="Footprint 69m2 rect matches documented 18x40ft main block; addition/jail not in footprint",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '69m2 rect matches documented 18x40ft main block; publishable for main block only', 'changes': ['Removed invented upper side windows; sides near-blank per SE/NE photos', 'Rear door removed (belongs to omitted shed addition); chimneys slimmed, ridge lowered'], 'gaps': ['14x20ft shed addition + Ives jail outside footprint remain omitted - largest known omission, labeled']},
  held=False,
  photo_pages="Photos PDF pp.1,3,5 house SW/SE/NE; pp.7,9,11 jail (not modeled, outside footprint)")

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
        _repo / "models/montana/by-gers/2bbbaea5-3096-4338-b4b3-7f9932e199f8/model.gltf",
        _here.parent / "models-by-gers/2bbbaea5-3096-4338-b4b3-7f9932e199f8.gltf",
        _repo / "public/models/montana/02000103.gltf",
        _here / "model.gltf",
        _here / "02000103.gltf",
        _here / "2bbbaea5-3096-4338-b4b3-7f9932e199f8.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 02000103 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 02000103 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
