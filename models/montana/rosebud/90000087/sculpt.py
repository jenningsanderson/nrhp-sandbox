#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000087 Forsyth Water Pumping Station -- MANUAL. Text+photo: 1-level
# load-bearing red brick, reinforced corners, overhanging brick cornice,
# slight-slope end-gable roof, concrete foundation, S facade large vehicular
# overhead door w/ metal lintel, concrete sills + brick relieving arches,
# 2/2 windows mostly blocked. Match nearest 0ffb28fa 108m2 OSM at N end
# 3rd Ave/river; 7c158b77 W rejected (smaller, bridge-side).
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'0ffb28fa-debe-4d13-b94c-4a5a8202473a','version':1,
  'outline':[[-106.6901465,46.266329],[-106.690044,46.2663731],[-106.6901237,46.2664617],[-106.6902262,46.2664176],[-106.6901465,46.266329]]},
]
footprints.use(FOOTPRINTS, name='Forsyth Water Pumping Station')
from _big_horn_helpers import band,panels
REF='90000087'; GERS='0ffb28fa-debe-4d13-b94c-4a5a8202473a'
b=B(REF,wall=(0.58,0.30,0.22),roof=(0.30,0.28,0.26),trim=(0.82,0.78,0.70),accent=(0.45,0.22,0.16))
b.colors['stone']=(0.62,0.60,0.56); b.colors['door']=(0.35,0.32,0.28)
EAVE=4.4; RIDGE=5.5
b.walls(EAVE); band(b,0,0.5,'stone',0.08); band(b,4.05,4.4,'accent',0.14)  # brick cornice
b.gable_roof(EAVE,RIDGE,axis=[0.55,0.83])  # ridge S-N, gable ends S/N
panels(b,0,3,1.2,3.2,w=1.0,door_at=1)      # S facade: windows + vehicular door centre
# widen vehicular door
b.box('door',3.4,-3.7,0.05,3.4,2.6,0.25,yaw=0.55)
panels(b,1,3,1.4,3.3,w=0.95)               # E long side
panels(b,3,3,1.4,3.3,w=0.95)               # W long side
panels(b,2,2,1.4,3.3,w=0.95)               # N gable end
finish(b,ROOT/f'models/montana/rosebud/models-by-gers/{GERS}.gltf')


# --- county_package candidate ---
# Legacy sculpt.py writes its model to by-gers/ or county models-by-gers/,
# which pipeline.county_package does not reliably locate (it checks
# candidate.gltf first, then public/, then an unkeyed models-by-gers glob
# that can pick another building's model). Copy THIS building's model
# (keyed by its GERS id from README.md) to candidate.gltf so the package
# contains the correct geometry. Quality/held status unchanged.
if __name__ == "__main__":
    import re as _re
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _readme = (_here / "README.md").read_text(errors="ignore") if (_here / "README.md").exists() else ""
    _m = _re.search(r"gers_id:\s*'?([0-9a-f-]{36})", _readme)
    _gers = _m.group(1) if _m else None
    _srcs = []
    if _gers:
        _srcs += [_repo / "models/montana/by-gers" / _gers / "model.gltf",
                  _here.parent / "models-by-gers" / f"{_gers}.gltf"]
    _srcs.append(_repo / f"public/models/montana/{_here.name}.gltf")
    _cand = _here / "candidate.gltf"
    if _cand.exists():
        _cand.unlink()
    for _s in _srcs:
        if _s.exists():
            _cand.write_bytes(_s.read_bytes())
            break
