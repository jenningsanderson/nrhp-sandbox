#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80002425 Forest Service Remount Depot (Ninemile) -- MANUAL bespoke, Tier C t3 WEST.
# Evidence: text+photos read/viewed. Complex of 13 white frame CCC buildings;
# matched building only = Feature 3 barn 39x90ft gambrel roof, 2 cupolas/weathervanes,
# sliding doors each end, drop siding, green asphalt shingles, Cape Cod shutters/dormers.
# Match c4943112 (79m,462m2,39.1x11.7m): width=39ft barn width, length over (ML merged
# scales/lean-to in front per text feature2); nearest 6cd9e2b5 20240 Ninemile house-scale
# and named 784f99fb Ninemile Ranger Station rejected for barn entry. Assumptive.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c4943112-6d19-4b68-818e-1fd9e6558505','version':4,
  'outline':[[-114.3994055,47.0659975],[-114.3997286,47.0662731],[-114.3998498,47.0662072],[-114.3995267,47.0659316],[-114.3994055,47.0659975]]},
]
footprints.use(FOOTPRINTS, name='U.S. Forest Service Remount Depot')
from _big_horn_helpers import band,panels
REF='80002425'; GERS='c4943112-6d19-4b68-818e-1fd9e6558505'
b=B(REF,wall=(0.92,0.90,0.85),roof=(0.22,0.32,0.25),trim=(0.95,0.94,0.90),accent=(0.35,0.42,0.36))
b.colors['glass']=(0.18,0.24,0.28); b.colors['door']=(0.85,0.83,0.78); b.colors['stone']=(0.55,0.53,0.50)
EAVE=4.3
b.walls(EAVE); band(b,0,0.55,'stone',0.07)
b.gable_roof(EAVE,10.3)  # JUDGE r1: gambrel approximated steep gable, ridge raised (render1 roof read flat/long)
band(b,6.6,6.85,'accent',-0.9)  # gambrel break line
# cupolas along principal axis
ax=b._axis()
for t in (-9,9):
    x,y=b.cx+ax[0]*t,b.cy+ax[1]*t
    b.box('trim',x,y,9.2,10.9,1.5,1.5); b.tower(x-b.cx,y-b.cy,1.7,10.9,1.3,mat='trim')  # JUDGE r1 cupolas enlarged
panels(b,0,7,1.5,2.6,w=0.8); panels(b,2,7,1.5,2.6,w=0.8)      # long-side stall windows
panels(b,1,1,0.1,3.4,w=3.2,door_at=0); panels(b,3,1,0.1,3.4,w=3.2,door_at=0)  # sliding end doors
finish(b,ROOT/f'models/montana/missoula/models-by-gers/{GERS}.gltf')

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
        _repo / "models/montana/by-gers/c4943112-6d19-4b68-818e-1fd9e6558505/model.gltf",
        _here.parent / "models-by-gers/c4943112-6d19-4b68-818e-1fd9e6558505.gltf",
        _repo / "public/models/montana/80002425.gltf",
        _here / "model.gltf",
        _here / "80002425.gltf",
        _here / "c4943112-6d19-4b68-818e-1fd9e6558505.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 80002425 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 80002425 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
