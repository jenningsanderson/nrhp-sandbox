#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83001076 Silver Bow Brewery Malt House MANUAL. Text+photos S/E+N/E: 2st coursed rubble stone 20x60ft N-S, cut quoins, hip rolled asphalt, 5 windows S, 6 E brick relieving arches stone sills, 2 E doors, S basement double door stone voussoirs, brick chimneys N inset + SE, washroom 15x15 NW not modeled. Match a9ad5457 8x19.7m size/orientation fit 61m; 3132 E-W rejected.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a9ad5457-a903-4354-b2a1-859ba053f3ad','version':4,
  'outline':[[-112.64466,46.005829],[-112.64475,46.005832],[-112.644759,46.005658],[-112.644669,46.005656],[-112.64466,46.005829]]},
]
footprints.use(FOOTPRINTS, name='Silver Bow Brewery Malt House')
from _big_horn_helpers import band,panels
REF='83001076';GERS='a9ad5457-a903-4354-b2a1-859ba053f3ad'
b=B(REF,wall=(0.62,0.56,0.47),roof=(0.34,0.32,0.30),trim=(0.80,0.75,0.66),accent=(0.55,0.38,0.30))
b.colors['brick']=(0.58,0.36,0.28);b.colors['stone']=(0.6,0.56,0.5)
b.walls(6.3);band(b,0,1.0,'stone',0.1);band(b,3.1,3.28,'trim',0.07)
b.gable_roof(6.3,8.4,hip=True,axis=[0,1])
panels(b,3,5,1.2,2.7,w=0.9,doors={1,3});panels(b,3,6,3.9,5.6,w=0.9)
panels(b,2,3,1.0,2.6,w=1.0,door_at=1);panels(b,2,3,3.9,5.6,w=0.9)
panels(b,1,4,1.2,2.7,w=0.9);panels(b,1,4,3.9,5.6,w=0.9)
panels(b,0,2,3.9,5.6,w=0.9)
b.chimney(-1,7,h=8.8);b.chimney(2,-10.5,h=8.6)
finish(b,ROOT/f'models/montana/silver_bow/models-by-gers/{GERS}.gltf')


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
