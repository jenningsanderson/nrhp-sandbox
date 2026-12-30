#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 70000362 Canyon Creek Laboratory -- MANUAL bespoke, Tier C t3 WEST (recheck of thin screen).
# Evidence: text thin ('brick structure school, converted to laboratory', 1894 school,
# 1921-28 Parker lab) + photos: 1-story brick, raised stone basement, low hip roof wide
# eaves, long rectangle ~2.7:1, 5 windows long side, door near end with steps.
# Match f4973c5b (36m,309m2,28.6x10.6m=2.7:1, 82 Ricketts Rd at edge) reassigned over
# 8a21c867 Hamilton Players/Playhouse (513m2,28x19,100 Ricketts) rejected theatre-scale.
# Assumptive: no lab name/address point on footprint; proportions+nearest+Ricketts converge.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f4973c5b-cb7e-4753-aeac-a1a27dc37354','version':2,
  'outline':[[-114.1811092,46.2534896],[-114.1809815,46.2535278],[-114.1811303,46.2537651],[-114.181258,46.2537268],[-114.1811092,46.2534896]]},
]
footprints.use(FOOTPRINTS, name='Canyon Creek Laboratory of the U.S. Public Health Service')
from _big_horn_helpers import band,panels
REF='70000362'; GERS='f4973c5b-cb7e-4753-aeac-a1a27dc37354'
b=B(REF,wall=(0.58,0.36,0.28),roof=(0.38,0.34,0.30),trim=(0.85,0.80,0.72),accent=(0.50,0.32,0.25))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.35,0.25,0.18); b.colors['stone']=(0.55,0.52,0.48)
b.walls(3.9); band(b,0,0.95,'stone',0.08)   # raised stone basement
b.gable_roof(3.9,6.3,hip=True); band(b,3.75,3.95,'trim',0.18)  # JUDGE r1 hip raised + eave fascia (render1 read flat)              # low hip, wide eaves in photo
panels(b,1,6,1.6,3.1,w=0.95,door_at=5)      # long side windows + end door
panels(b,3,5,1.6,3.1,w=0.95)
panels(b,0,2,1.6,3.1,w=0.95); panels(b,2,2,1.6,3.1,w=0.95)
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
