#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002765 Tourist Hotel, 101 Main St Thompson Falls -- MANUAL, Tier C batch C.
# Evidence 2026-12-28: inventory text + photo looking west. Rectangular 2-story
# American-bond brick, flat built-up roof, concrete foundation, N facade tan
# pressed brick/tile, recessed entry, fixed window left, stair door right, 3
# original upper double-hung, HOTEL sign, 5 upper E windows, glass-block lower
# E, 1-story kitchen S/E, 1963 cinder additions E/W, S slant-roof open porch,
# interior chimney off W wall. Main block 27x62ft (8.2x18.9m).
# Match: 81979e2a contains/adjacent 801 Main Street West (101 renumbered),
# 16.1x26.8m/218m2 = main+kitchen+cinder additions merged; c24b2b82 W rejected
# (Gem Saloon 808 Main, already claimed), e0e9ba09 E rejected (merged Genki block).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'81979e2a-8a9d-488d-b62b-bec588fa9668','version':4,
  'outline':[[-115.3461811,47.5938662],[-115.3460711,47.5938461],[-115.345983,47.5940664],[-115.346093,47.5940864],[-115.3461811,47.5938662]]},
]
footprints.use(FOOTPRINTS, name='Tourist Hotel')
from _big_horn_helpers import band, panels
REF='86002765'; GERS='81979e2a-8a9d-488d-b62b-bec588fa9668'
b=B(REF, wall=(0.62,0.42,0.32), roof=(0.35,0.33,0.31), trim=(0.80,0.72,0.60), accent=(0.72,0.60,0.46))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.28,0.20,0.15); b.colors['stone']=(0.58,0.56,0.52); b.colors['brick']=(0.58,0.38,0.29)
EAVE=7.0
b.walls(EAVE,mat='wall')
band(b,0,0.45,'stone',0.07)
band(b,3.35,3.6,'accent',0.09)        # sign / floor band
band(b,6.55,7.0,'accent',0.10)        # protruding brick roof band N/E
b.flat_roof(EAVE)
# north front (edge2, short end): recessed entry + fixed + stair door, 3 upper
panels(b,2,3,0.4,2.9,w=1.05,door_at=1)
panels(b,2,3,4.15,6.15,w=0.95)
b.box('accent',b.cx+2.2,b.cy+11.6,3.7,4.7,0.18,1.5,yaw=0.26)  # projecting HOTEL sign slab (blank)
# east long side (edge1): 5 upper, glass-block lower
panels(b,1,5,4.15,6.15,w=0.95)
panels(b,1,4,0.9,2.7,w=1.5,mat='glass')
# west long side (edge3): sparse (common-wall side in part)
panels(b,3,3,4.15,6.15,w=0.9)
# south kitchen/additions + slant porch: lower volume at S end inside footprint
b.box('accent',b.cx-1.0,b.cy-8.6,0,3.1,8.5,4.6,yaw=0.26)  # JUDGE r1: S addition protruded beyond footprint
b.box('roof',b.cx-1.0,b.cy-8.6,3.1,3.45,9.0,5.0,yaw=0.26)
panels(b,0,3,0.5,2.6,w=0.95,door_at=1)
b.box('brick',b.cx-4.6,b.cy+2.0,6.8,8.1,0.55,0.55)  # chimney off west wall
finish(b,ROOT/f'models/montana/sanders/models-by-gers/{GERS}.gltf')  # JUDGE r1: N front + E side viewpoint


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
