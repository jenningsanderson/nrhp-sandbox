#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87002306 Madison Grade School, Butte -- MANUAL bespoke.
# Evidence: Section 7 + photos 1-5. 1-story polychrome brick Collegiate Gothic,
# slate intersecting gables, south central gable entry terra-cotta surround,
# mock crenelated towers, terra-cotta bands, 1955 flat rear (north) extension.
# Footprint a7234907 rectangle 39.4x31.8 merges school+extension; south=edge0.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'a7234907-c2eb-48f1-b079-4cae883250be','version':2,
  'outline':[[-112.536511,45.989653],[-112.536002,45.989653],[-112.536002,45.989941],[-112.536511,45.989941],[-112.536511,45.989653]]},
]
footprints.use(FOOTPRINTS, name='Madison Grade School')
from _big_horn_helpers import band,panels,win
from _oregon_tranche1_helpers import gable_prism,hip_prism
REF='87002306'; GERS='a7234907-c2eb-48f1-b079-4cae883250be'
b=B(REF,wall=(0.48,0.30,0.23),roof=(0.30,0.32,0.36),trim=(0.90,0.87,0.80),accent=(0.38,0.24,0.19))
b.colors['glass']=(0.20,0.27,0.32); b.colors['stone']=(0.58,0.55,0.50); b.colors['door']=(0.28,0.20,0.14); b.colors['brick']=(0.48,0.30,0.23)
EAVE=4.6; b.walls(EAVE); band(b,0,0.65,'stone',0.09); band(b,1.05,1.28,'trim',0.10)
# main E-W gable over south 2/3 + central N-S gable; north strip flat extension
gable_prism(b,3.9,-3.2,40.2,21.5,EAVE,8.9,axis='x',over=0.35)
gable_prism(b,3.9,-6.8,14.0,14.5,EAVE,10.9,axis='y',over=0.35)  # judge: central gable dominant  # render2: central gable taller/south
b.box('roof',3.9,14.6,EAVE-0.55,EAVE-0.25,39.8,9.6)  # 1955 rear flat roof slab
# mock towers flanking central gable + E/W gable ends (south face y=-12.7)
for x in (-2.6,10.4,-14.2,22.0):
 b.box('wall',x,-12.9,0,6.7,1.9,1.2); b.box('trim',x,-12.9,6.7,7.15,2.2,1.45)
 for dx in (-0.75,0,0.75): b.box('trim',x+dx,-12.9,7.15,7.6,0.42,1.45)
# central entry recessed terra-cotta + doors + windows above
b.box('trim',3.9,-13.05,0,4.3,4.6,0.55)
win(b,3.15,-13.4,0.05,2.75,w=1.15,mat='door'); win(b,4.65,-13.4,0.05,2.75,w=1.15,mat='door')
for x in (2.2,3.35,4.5,5.65): win(b,x,-13.4,3.15,4.15,w=0.8)
win(b,3.9,-13.15,5.0,6.1,w=0.8)
for zz in (6.7,7.25,7.8): b.box('trim',3.9,-13.0,zz,zz+0.22,3.4-(zz-6.7),0.4)
# south windows either side, east/west sets
panels(b,0,10,1.55,3.85,w=1.0)
panels(b,1,5,1.55,3.85,w=1.0); panels(b,3,5,1.55,3.85,w=1.0)
panels(b,2,6,1.35,3.3,w=1.0)
# chimneys: tall west, larger east crenelated
b.box('brick',-8.5,-1,6.0,10.4,1.15,1.15); b.box('trim',-8.5,-1,9.4,9.65,1.4,1.4); b.box('stone',-8.5,-1,10.4,10.65,1.4,1.4)
b.box('brick',15.5,-1,6.0,9.5,1.55,1.55); b.box('trim',15.5,-1,9.5,9.95,1.85,1.85)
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
