#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86003692 Lower Logging Lake Snowshoe Cabin (1933, plan G-931) MANUAL TierC t1.
# Text+photos: 26x12ft saddle-notched log sapling chinking, wood-shingle gable extended
# full porch 11 purlins/7 supports tie beam, 3 six-light windows, concrete pad.
# Boathouse (aa3798fd, contributing) adjacent, not modeled. Queue lon -108 = UTM zone
# mislabel (nomination UTM 12/711080/5402370 is zone-11 easting); corrected point
# -114.130,48.741: d2339c96 named Patrol Cabin 6.3m, boathouse 18.2m confirms pair.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d2339c96-6ef7-466b-9940-232065a899a0','version':1,
  'outline':[[-114.1294923,48.7405884],[-114.1294967,48.7406588],[-114.1296123,48.740656],[-114.1296083,48.7405853],[-114.1294923,48.7405884]]},
]
footprints.use(FOOTPRINTS, name='Lower Logging Lake Snowshoe Cabin and Boathouse')
from _big_horn_helpers import band,panels
REF='86003692'; GERS='d2339c96-6ef7-466b-9940-232065a899a0'
b=B(REF,wall=(0.37,0.28,0.19),roof=(0.44,0.37,0.29),trim=(0.32,0.24,0.16),accent=(0.48,0.38,0.26))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.29,0.20,0.13)
EAVE=2.6; b.walls(EAVE)
for h in (0.5,1.0,1.5,2.0): band(b,h,h+0.09,'accent',0.05)
band(b,0,0.28,'stone',0.08); b.gable_roof(EAVE,4.35)
b.porch(0,width_frac=0.95,h=2.45,depth=2.6)  # full front porch
panels(b,0,3,1.0,2.1,w=0.8,door_at=1); panels(b,3,2,1.0,2.1,w=0.8); panels(b,2,1,1.0,2.1,w=0.8)
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 86003692 Lower Logging Lake Snowshoe Cabin and Boathouse): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/d2339c96-6ef7-466b-9940-232065a899a0.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/d2339c96-6ef7-466b-9940-232065a899a0.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
