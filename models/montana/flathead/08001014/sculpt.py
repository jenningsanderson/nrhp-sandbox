#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 08001014 Lake McDonald Lodge Coffee Shop (1965 Mission66) MANUAL TierC t1. Text+photos:
# 1-story 40x100ft, low jerkinhead/clipped gable charcoal shingle, louvered ridge monitor ~50ft
# w/ later gambrel cap, cedar batten+stucco+glazing, W entrance double doors+stucco sign/sculpture
# panel, eaves ~13ft. Match bf02f8f7 named Jammer Joe's (current restaurant in this building)
# 254m from offset NRHP point; nearest Loop cabins/bunkhouse + 878c Employee Dining Room rejected.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bf02f8f7-f1c0-4c40-940c-4353dbe89c53','version':2,
  'outline':[[-113.8765405,48.6178256],[-113.8764924,48.6174986],[-113.8762855,48.617512],[-113.8763336,48.6178389],[-113.8765405,48.6178256]]},
]
footprints.use(FOOTPRINTS, name='Lake McDonald Lodge Coffee Shop')
from _big_horn_helpers import band,panels
REF='08001014'; GERS='bf02f8f7-f1c0-4c40-940c-4353dbe89c53'
b=B(REF,wall=(0.62,0.55,0.44),roof=(0.22,0.22,0.23),trim=(0.85,0.82,0.75),accent=(0.45,0.36,0.26))
b.colors['glass']=(0.25,0.35,0.40); b.colors['door']=(0.30,0.32,0.34)
EAVE=4.0; b.walls(EAVE); band(b,0,0.25,'stone',0.06); band(b,3.55,4.0,'accent',0.10)
b.gable_roof(EAVE,6.4,hip=True)  # jerkinhead/clipped gables
b.box('accent',b.cx,b.cy,6.0,7.1,2.2,16.0)  # louvered ridge monitor + gambrel cap zone
b.box('roof',b.cx,b.cy,7.1,7.45,2.7,16.5)
panels(b,0,9,0.7,3.4,w=2.2,doors={4})  # W glazing + central entry doors
panels(b,2,9,0.7,3.4,w=2.2,door_at=4)  # E glazing/service
panels(b,1,3,0.7,3.4,w=2.0,door_at=1); panels(b,3,3,0.7,3.4,w=2.0)
b.box('trim',b.pts[0][0]-0.3,b.cy+7,0.6,3.5,0.35,5.0)  # stucco sign/sculpture panel W
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 08001014 Lake McDonald Lodge Coffee Shop): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/bf02f8f7-f1c0-4c40-940c-4353dbe89c53.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/bf02f8f7-f1c0-4c40-940c-4353dbe89c53.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
