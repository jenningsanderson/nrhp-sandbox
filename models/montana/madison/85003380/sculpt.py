#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 85003380 St Mary Assumption Laurin MANUAL. Text+photos SW/NE: sandstone Gothic cruciform, granite foundation, 3st shouldered bell tower right of entrance octagonal roof, stained-glass Gothic arches nave/apse/tower, fish-scale metal gable roof 4 dormers/side lancet, oak doors, rear chimney. Match bd77306d NAMED church at corrected Laurin coords; queue point 1km E, ML splits d797/d51f rejected.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bd77306d-739c-464c-bf4b-028486eeabd5','version':4,
  'outline':[[-112.1206993,45.3541168],[-112.1208801,45.3540768],[-112.1208378,45.3539872],[-112.1206552,45.3540312],[-112.1206487,45.3540222],[-112.1205908,45.3540357],[-112.120606,45.3540668],[-112.1206023,45.3540739],[-112.1206023,45.3540858],[-112.1206092,45.3541017],[-112.1206221,45.354113],[-112.1206354,45.3541191],[-112.1206469,45.3541443],[-112.1207081,45.3541307],[-112.1206993,45.3541168]]},
]
footprints.use(FOOTPRINTS, name='Saint Mary of the Assumption')
from _big_horn_helpers import band,panels,gable_dormer
REF='85003380';GERS='bd77306d-739c-464c-bf4b-028486eeabd5'
b=B(REF,wall=(0.72,0.62,0.48),roof=(0.30,0.32,0.34),trim=(0.86,0.80,0.68),accent=(0.55,0.48,0.38))
b.colors['brick']=(0.6,0.5,0.4);b.colors['stone']=(0.58,0.54,0.48);b.colors['glass']=(0.25,0.32,0.42)
b.walls(5.4);band(b,0,0.6,'stone',0.1)
b.gable_roof(5.4,8.6,axis=[-0.85,0.35])
b.tower(4.2,-1.2,3.4,11.0,roof_h=3.8) # bell tower + spire (octagonal suggested)
panels(b,0,4,1.4,4.2,w=1.0);panels(b,2,4,1.4,4.2,w=1.0)
panels(b,4,1,0.2,3.0,w=1.4,door_at=0)
for x in (-10,-6,-2,2):
 gable_dormer(b,x,1.8,'N',1.1,5.6,6.8,depth=1.2,nwin=1)
 gable_dormer(b,x,-4.2,'S',1.1,5.6,6.8,depth=1.2,nwin=1)
b.chimney(-12,0,h=8.8)
finish(b,ROOT/f'models/montana/madison/models-by-gers/{GERS}.gltf')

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
        _repo / "models/montana/by-gers/bd77306d-739c-464c-bf4b-028486eeabd5/model.gltf",
        _here.parent / "models-by-gers/bd77306d-739c-464c-bf4b-028486eeabd5.gltf",
        _repo / "public/models/montana/85003380.gltf",
        _here / "model.gltf",
        _here / "85003380.gltf",
        _here / "bd77306d-739c-464c-bf4b-028486eeabd5.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 85003380 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 85003380 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
