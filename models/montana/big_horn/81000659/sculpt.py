#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000659 Lee Homestead MANUAL main house only. Text+photos: T house 1897 16x28 1st log V-bevel siding + 1920 21x30 1.75st frame S, covered porches along lengths, outbuildings (sandstone chicken house/shop/garage) not modeled. Match c913ae55 OSM nearest in cluster 167m SW of point, assumptive; ML duplicates 35f9/9221 rejected.
import sys,math; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c913ae55-41b3-4f6d-8ce9-6931e79cf087','version':1,
  'outline':[[-106.7670983,45.1333711],[-106.7672181,45.1333916],[-106.7672628,45.1332614],[-106.767143,45.1332409],[-106.7670983,45.1333711]]},
]
footprints.use(FOOTPRINTS, name='Lee Homestead')
from _big_horn_helpers import band,panels
REF='81000659';GERS='c913ae55-41b3-4f6d-8ce9-6931e79cf087'
b=B(REF,wall=(0.86,0.82,0.72),roof=(0.36,0.33,0.30),trim=(0.94,0.92,0.86),accent=(0.5,0.42,0.32))
b.colors['brick']=(0.58,0.34,0.27);b.colors['stone']=(0.6,0.57,0.5)
b.walls(5.4);band(b,0,0.4,'stone',0.08);band(b,2.85,3.0,'trim',0.07)
b.gable_roof(5.4,7.9,axis=[0.25,1])
b.porch(3,width_frac=0.7,h=2.7,depth=1.6)
panels(b,3,3,0.9,2.4,w=0.9,door_at=1);panels(b,3,3,3.7,5.0,w=0.85)
panels(b,1,4,0.9,2.4,w=0.9);panels(b,1,3,3.7,5.0,w=0.85)
panels(b,0,2,0.9,2.4,w=0.9);panels(b,2,2,0.9,2.4,w=0.9,door_at=0)
b.chimney(0,2,h=8.2)
finish(b,ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/big_horn/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
