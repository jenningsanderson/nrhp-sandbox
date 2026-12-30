#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86000365 Skyland Camp/Bowman Lake Ranger Station (1924 Rainbow Lodge) MANUAL TierC t1.
# Text+photos: 27x50ft cedar log reverse saddle-notch concrete chinking, 27x10 rear porch
# roof extension on truss/uprights, 7x14 entrance gable porch, 8-light casements single/
# pair/quad, massive rubblestone fireplace/chimney, asphalt-paper roof on log purlins.
# Queue lon -108 = UTM zone mislabel; corrected -114.202,48.831: 336e7434 named
# Bowman Ranger Station 42.6m, 5738 Bowman Lake Rd at edge.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'336e7434-0c2c-4959-a067-cb957e01c9c2','version':1,
  'outline':[[-114.2021196,48.8307686],[-114.2022519,48.830784],[-114.2023005,48.8306031],[-114.2021682,48.8305877],[-114.2021196,48.8307686]]},
]
footprints.use(FOOTPRINTS, name='Skyland Camp--Bowman Lake Ranger Station')
from _big_horn_helpers import band,panels
REF='86000365'; GERS='336e7434-0c2c-4959-a067-cb957e01c9c2'
b=B(REF,wall=(0.39,0.30,0.20),roof=(0.38,0.34,0.30),trim=(0.34,0.26,0.18),accent=(0.50,0.40,0.28))
b.colors['glass']=(0.20,0.27,0.32); b.colors['door']=(0.30,0.21,0.14)
EAVE=3.4; b.walls(EAVE)
for h in (0.6,1.2,1.8,2.4,3.0): band(b,h,h+0.09,'accent',0.05)
band(b,0,0.35,'stone',0.08); b.gable_roof(EAVE,6.1)
b.porch(0,width_frac=0.85,h=3.1,depth=2.6)  # entrance/rear porch zone N gable
panels(b,1,6,1.1,2.7,w=1.0); panels(b,3,6,1.1,2.7,w=1.0,door_at=2)  # 8-light casement runs
panels(b,0,2,1.1,2.7,w=0.9,door_at=0); panels(b,2,3,1.1,2.7,w=0.9)
b.box('stone',b.cx+3.4,b.cy+2.0,0,6.9,0.95,1.15)  # rubblestone chimney
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 86000365 Skyland Camp--Bowman Lake Ranger Station): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/336e7434-0c2c-4959-a067-cb957e01c9c2.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/336e7434-0c2c-4959-a067-cb957e01c9c2.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
