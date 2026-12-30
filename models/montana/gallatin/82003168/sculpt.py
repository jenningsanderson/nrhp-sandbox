#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 82003168 Little Bear School, Bear Creek Rd Gallatin Gateway -- MANUAL, Tier C C.
# Evidence 2026-12-28: inventory text + photo from north. One-story log gable
# roof 1913, squared overlapped logs joint covered vertical board, 2 square
# windows east wall, front door with heater 5ft inside, privy ~50ft south.
# Photo: steep gable, front gable end door flanked square windows, side windows,
# small chimney at ridge.
# Match reassigned aa38e71b (77m, 99m2, 9.2x11.5m): school-scale rectangle W of
# nearest ebe28443 rejected (175m2, contains 15815 Portnell Road -- house).
# Assumptive: no name/address on aa38e71b; NRHP point 77m SE.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'aa38e71b-6e3d-48a6-99b8-30d86a03e3bd','version':4,
  'outline':[[-111.1668293,45.5466356],[-111.1669419,45.546638],[-111.1669464,45.5465367],[-111.1668338,45.5465343],[-111.1668293,45.5466356]]},
]
footprints.use(FOOTPRINTS, name='Little Bear School')
from _big_horn_helpers import band, panels
REF='82003168'; GERS='aa38e71b-6e3d-48a6-99b8-30d86a03e3bd'
b=B(REF, wall=(0.40,0.30,0.20), roof=(0.36,0.32,0.29), trim=(0.32,0.24,0.16), accent=(0.48,0.37,0.26))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.30,0.21,0.14); b.colors['stone']=(0.55,0.52,0.48); b.colors['brick']=(0.52,0.33,0.26)
EAVE=3.05
b.walls(EAVE,mat='wall')
for h in (0.55,1.1,1.65,2.2): band(b,h,h+0.09,'accent',0.05)  # squared log courses
band(b,0,0.3,'stone',0.07)
b.gable_roof(EAVE,5.95)               # steep gable, N-S principal axis
panels(b,0,3,1.05,2.25,w=0.95,door_at=1)   # north front gable end
panels(b,3,2,1.15,2.25,w=0.9)              # east wall 2 square windows (text)
panels(b,1,2,1.15,2.25,w=0.9)              # west wall
panels(b,2,1,1.15,2.25,w=0.9)              # south end
b.box('brick',b.cx,b.cy+2.2,5.2,6.45,0.45,0.45)  # ridge chimney (photo)
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')  # JUDGE r1: N front viewpoint (photo from north)

# --- county-package candidate (2026-12-29 redo, 82003168 Little Bear School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/aa38e71b-6e3d-48a6-99b8-30d86a03e3bd.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/aa38e71b-6e3d-48a6-99b8-30d86a03e3bd.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
