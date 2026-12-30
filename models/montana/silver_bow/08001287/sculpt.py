#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08001287 Wold Barn Melrose MANUAL text-only photos not digitized. Text: 2st front-gabled main + 2st front-gable S addition + 1st shed E, log 1st square-hewn cement chink, board-batten frame 2nd, corrugated metal roofs, N double barn doors+hayloft door+diamond window, E 4 square loft windows, S paired doors. Match 3e3cd3b9 S of Melrose School W Hecla assumptive; queue lon -106.687 erroneous (Melrose -112.687).
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'3e3cd3b9-410f-4191-b12f-564c41d8ea39','version':2,
  'outline':[[-112.6872895,45.6303911],[-112.6871675,45.6304076],[-112.6872065,45.6305478],[-112.6873285,45.6305313],[-112.6872895,45.6303911]]},
]
footprints.use(FOOTPRINTS, name='Wold Barn')
from _big_horn_helpers import band,panels
REF='08001287';GERS='3e3cd3b9-410f-4191-b12f-564c41d8ea39'
b=B(REF,wall=(0.55,0.42,0.30),roof=(0.55,0.56,0.55),trim=(0.85,0.80,0.70),accent=(0.45,0.34,0.24))
b.colors['brick']=(0.55,0.4,0.3);b.colors['stone']=(0.6,0.57,0.5)
b.walls(5.9)
for h in (0.7,1.4,2.1): band(b,h,h+0.1,'accent',0.05) # log courses lower
band(b,2.9,3.1,'trim',0.08)
b.gable_roof(5.9,8.8,axis=[0.15,1])
panels(b,2,1,0.1,2.7,w=3.2,door_at=0) # JUDGE r1 wider barn doors;panels(b,2,1,3.4,5.2,w=1.1,door_at=0)
panels(b,0,1,0.1,2.5,w=2.0,door_at=0);panels(b,0,1,3.4,5.0,w=1.0,door_at=0)
panels(b,1,4,3.8,5.2,w=0.8);panels(b,3,2,3.8,5.2,w=0.9)
b.box('wall',6.5,-2,0,2.6,3.2,7,yaw=0.15) # E shed addition
b.box('roof',6.5,-2,2.6,2.85,3.4,7.2,yaw=0.15)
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
