#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 94001068 Ingomar Public School -- MANUAL. Text+photos: L-plan 1-story
# weatherboard, large hip roof flared eaves, S entrance portico/porch nearly
# full width of original block + bell tower centre S roof slope, pyramidal
# tower roof + flagpole/finial, open carillon, crossbuck windows, banks of
# double-hung classroom windows, brick chimney, concrete foundation.
# Match reassigned f0d646cb 381m2 L-plan at 403 Second Ave; nearest
# 258fd211 house 501 First rejected, 59a416 NW = 1965 gymnasium excluded.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f0d646cb-9ecc-4372-9b73-6857ae054259','version':2,
  'outline':[[-107.3727297,46.576763],[-107.372732,46.5769284],[-107.3729069,46.5769273],[-107.3729061,46.576873],[-107.3730481,46.5768721],[-107.3730465,46.5767609],[-107.3727297,46.576763]]},
]
footprints.use(FOOTPRINTS, name='Ingomar Public School')
from _big_horn_helpers import band,panels,win
from _oregon_tranche1_helpers import hip_prism
REF='94001068'; GERS='f0d646cb-9ecc-4372-9b73-6857ae054259'
b=B(REF,wall=(0.90,0.88,0.82),roof=(0.38,0.34,0.30),trim=(0.96,0.95,0.92),accent=(0.55,0.50,0.44))
b.colors['stone']=(0.60,0.58,0.54); b.colors['brick']=(0.55,0.30,0.22); b.colors['door']=(0.30,0.22,0.16)
EAVE=3.6
b.walls(EAVE); band(b,0,0.65,'stone',0.08)
# hip roofs: east main block + west original block (addition apex slightly higher E)
hip_prism(b,4.0,0.5,13.6,18.4,EAVE,7.0,over=0.45)
hip_prism(b,-8.0,-2.7,11.2,12.6,EAVE,6.6,over=0.45)
# S porch across west block front (photo south: porch W, window bank E)
b.box('wall',-8.0,-9.6,0,0.85,10.5,1.7)
b.box('glass',-8.0,-9.6,0.85,2.75,10.5,1.7)
hip_prism(b,-8.0,-9.6,11.2,2.4,2.75,3.45,over=0.3)
for xx in (-12.8,-8.0,-3.2): b.box('trim',xx,-10.35,0,2.75,0.22,0.22)
b.box('door',-8.0,-10.5,0.05,2.5,1.05,0.2)
b.box('stone',-8.0,-11.3,0,0.35,2.2,1.1)
# bell tower centre S slope of west block
b.box('wall',-8.0,-5.2,4.6,8.0,2.7,2.7)
b.box('glass',-8.0,-5.2,6.9,7.85,2.85,2.85)   # open carillon band
b.box('trim',-8.0,-5.2,7.85,8.1,3.2,3.2)
apex=[-8.0,9.3,5.2]
for dx,dy in [(-1.65,-1.65),(1.65,-1.65),(1.65,1.65),(-1.65,1.65)]:
    pass
cs=[[-9.65,-6.85],[-6.35,-6.85],[-6.35,-3.55],[-9.65,-3.55]]
for i in range(4):
    a,c=cs[i],cs[(i+1)%4]; b.tri('roof',[a[0],8.1,-a[1]],[c[0],8.1,-c[1]],[-8.0,9.9,5.2])
b.box('trim',-8.0,-5.2,9.9,11.6,0.09,0.09)     # flagpole/finial
win(b,-8.55,-6.58,5.15,6.15,w=0.55); win(b,-7.45,-6.58,5.15,6.15,w=0.55)  # crossbuck pair S
# window banks: S edge5 east portion, E edge0, N edges, W edge4
panels(b,5,7,1.15,3.05,w=1.05)
panels(b,0,5,1.15,3.05,w=1.05)
panels(b,1,4,1.15,3.05,w=1.0)
panels(b,4,3,1.15,3.05,w=1.0)
b.box('brick',1.5,2.0,5.2,7.4,0.55,0.55)       # chimney (photos, between blocks)
b.box('brick',8.5,4.0,5.4,7.2,0.5,0.5)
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
