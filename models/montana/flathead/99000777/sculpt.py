#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 99000777 Coal Creek Patrol Cabin (1925) MANUAL TierC t1. Text+photos: single-level
# saddle-notched log pole chinking, log-framed gable extends to large front porch, cedar
# shingle (1998 rehab), 2 shuttered windows, diagonal-braced vertical plank door.
# JUDGE r1 (same-agent): see REVIEW; fixes applied below.
# Match 7a662e87 named Patrol Cabin, only building in 1km, 97.6m (locator offset).
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7a662e87-96e4-4a20-8b6d-ca04959c9b37','version':1,
  'outline':[[-113.6507856,48.4160668],[-113.6507895,48.4161418],[-113.6509187,48.4161388],[-113.6509148,48.4160638],[-113.6507856,48.4160668]]},
]
footprints.use(FOOTPRINTS, name='Coal Creek Patrol Cabin')
from _big_horn_helpers import band,panels
REF='99000777'; GERS='7a662e87-96e4-4a20-8b6d-ca04959c9b37'
b=B(REF,wall=(0.38,0.29,0.19),roof=(0.42,0.35,0.27),trim=(0.32,0.24,0.16),accent=(0.48,0.38,0.26))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.30,0.21,0.14)
EAVE=2.6; b.walls(EAVE)
for h in (0.5,1.0,1.5,2.0): band(b,h,h+0.09,'accent',0.05)
band(b,0,0.3,'stone',0.08); b.gable_roof(EAVE,4.5)
b.porch(0,width_frac=0.9,h=2.45,depth=2.2)  # E front porch under roof extension
panels(b,0,3,1.0,2.1,w=0.8,door_at=1); panels(b,3,2,1.0,2.1,w=0.8); panels(b,1,1,1.0,2.1,w=0.8)
b.box('trim',b.cx-1,b.cy+0.5,3.7,5.0,0.22,0.22)  # stovepipe
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 99000777 Coal Creek Patrol Cabin): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/7a662e87-96e4-4a20-8b6d-ca04959c9b37.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/7a662e87-96e4-4a20-8b6d-ca04959c9b37.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
