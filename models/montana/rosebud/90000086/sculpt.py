#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 90000086 BLE Hall, 262 S 7th Ave Forsyth -- MANUAL. Text+photo read/viewed:
# small 1-level stucco (white) wood frame, end-gable corrugated metal roof,
# stone foundation, entry E gable end w/ transom, high narrow 2/2 windows
# symmetric, triangular pediments, red brick chimney centered rear (W) wall.
# Match reassigned 909c8459 (49m2, 8.6x5.6m) NW of 280 S7th house 5295fa09;
# NRHP pt 88m W on 6th Ave rejected (house row). Assumptive flagged.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'909c8459-6bd5-4fc0-946d-219fcaf029b4','version':1,
  'outline':[[-106.6797628,46.2620472],[-106.6798013,46.2620907],[-106.6798973,46.2620501],[-106.6798589,46.2620066],[-106.6797628,46.2620472]]},
]
footprints.use(FOOTPRINTS, name='Brotherhood of Locomotive Engineers Hall')
from _big_horn_helpers import band,panels
REF='90000086'; GERS='909c8459-6bd5-4fc0-946d-219fcaf029b4'
b=B(REF,wall=(0.92,0.90,0.85),roof=(0.45,0.47,0.48),trim=(0.96,0.95,0.92),accent=(0.5,0.3,0.22))
b.colors['brick']=(0.55,0.28,0.20); b.colors['stone']=(0.55,0.52,0.48)
EAVE=3.1; RIDGE=5.6
b.walls(EAVE); band(b,0,0.45,'stone',0.07)
# ridge E-W (long axis), gable ends E(edge0)/W(edge2)
ax=[0.98,0.18]
b.gable_roof(EAVE,RIDGE,axis=ax)
panels(b,0,2,1.15,2.75,w=0.85,door_at=1)   # E front: window + door (photo)
panels(b,1,3,1.25,2.75,w=0.8)              # N long side
panels(b,3,3,1.25,2.75,w=0.8)              # S long side (photo)
panels(b,2,1,1.25,2.75,w=0.8)              # W rear window
b.box('brick',-5.6,0.1,0,6.1,0.55,0.55)    # rear W chimney, corbel cap
b.box('brick',-5.6,0.1,5.85,6.15,0.72,0.72)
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
