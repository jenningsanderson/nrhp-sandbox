#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86000891 Southern Hotel Joliet MANUAL TierC t4. Text+photos read/viewed: 2st common-bond brick, sandstone ashlar foundation, flat roof decorated cornice, facade symmetrical centered door+porch redwood posts flat hip porch roof, 2nd door to porch flanked tall 1/1, sidewalls row of 10 segmental-arch 1/1, concrete stucco garage addition end. Match 7866c7ba S of Central/202 S Main assumptive; fbcc Fire Hall claimed rejected, 3eede/dfc6 N-side rejected.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7866c7ba-23a3-4950-8ed5-3b61450d99da','version':2,
  'outline':[[-108.969789,45.484497],[-108.970147,45.484353],[-108.970079,45.48427],[-108.969721,45.484414],[-108.969789,45.484497]]},
]
footprints.use(FOOTPRINTS, name='Southern Hotel')
from _big_horn_helpers import band,panels
REF='86000891';GERS='7866c7ba-23a3-4950-8ed5-3b61450d99da'
b=B(REF,wall=(0.62,0.36,0.28),roof=(0.35,0.33,0.32),trim=(0.82,0.76,0.66),accent=(0.5,0.3,0.24))
b.colors['brick']=(0.62,0.36,0.28);b.colors['stone']=(0.66,0.60,0.50)
b.walls(7.0);band(b,0,0.7,'stone',0.1);band(b,6.55,7.15,'accent',0.16);b.flat_roof(7.0)
b.porch(1,width_frac=0.8,h=3.1,depth=1.9)
panels(b,1,3,0.9,2.7,w=1.0,door_at=1);panels(b,1,3,3.9,5.9,w=1.0,door_at=1)
for e in (0,2):
 panels(b,e,8,1.0,2.8,w=0.95);panels(b,e,8,4.0,5.9,w=0.95)
panels(b,3,3,1.0,2.8,w=0.95);panels(b,3,3,4.0,5.9,w=0.95)
b.box('trim',-16.5,-10.5,5.9,6.5,3.2,0.3,yaw=0.9) # 19SMITH06 panel slab, no lettering
finish(b,ROOT/f'models/montana/carbon/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/carbon/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
