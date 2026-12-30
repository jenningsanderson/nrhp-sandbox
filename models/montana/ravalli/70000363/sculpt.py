#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 70000363 Fort Owen -- MANUAL bespoke, Tier C t3 WEST.
# Evidence: text+photos. Adobe fort, only east wing/barracks remains: long low
# 1-story adobe range, many doors/windows, flat/shed roof, Major Owen quarters/
# office/library+dormitory. Match 8d815eeb (46m,182m2,27x6.6m, contains 99 Fort
# Owen Ranch Rd, Fort Owen State Park place 12m) = east barracks; 0a2d2b39 small
# 55m2 S rejected (well-house/bastion scale), fbbf/25bf 100 Fort Owen Ranch
# Summit Career Center buildings rejected. Assumptive.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'8d815eeb-565f-4633-8eb0-bcac10ce50dd','version':2,
  'outline':[[-114.0969931,46.5199741],[-114.0970779,46.5199878],[-114.0971595,46.51975],[-114.0970747,46.5197362],[-114.0969931,46.5199741]]},
]
footprints.use(FOOTPRINTS, name='Fort Owen')
from _big_horn_helpers import band,panels
REF='70000363'; GERS='8d815eeb-565f-4633-8eb0-bcac10ce50dd'
b=B(REF,wall=(0.76,0.66,0.52),roof=(0.48,0.40,0.32),trim=(0.45,0.34,0.24),accent=(0.68,0.57,0.44))
b.colors['glass']=(0.20,0.24,0.27); b.colors['door']=(0.40,0.29,0.19); b.colors['stone']=(0.60,0.55,0.47)
b.walls(3.3); band(b,0,0.4,'stone',0.06)
b.flat_roof(3.3); band(b,2.95,3.15,'trim',0.12)  # JUDGE r1 viga/parapet band
panels(b,1,9,1.1,2.5,w=0.85,doors={1,4,7})  # east range doors/windows
panels(b,3,7,1.3,2.5,w=0.75)
panels(b,0,1,1.2,2.4,w=0.8); panels(b,2,1,1.2,2.4,w=0.8)
finish(b,ROOT/f'models/montana/ravalli/models-by-gers/{GERS}.gltf')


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
