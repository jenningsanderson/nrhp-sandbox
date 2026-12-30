#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000356 Cottonwood School -- MANUAL Tier C t2, HELD sculpt.
# Text+photo SW: 1-story frame clapboard, 6 large windows N wall, transoms+basement
# entry W, gable entry S wall door flanked 2 windows, 1965 classroom addition E.
# Match f4a42f41 nearest (55m, contains 7777 Chapman Rd) BUT 518.5m2 29.7x40.6
# merged/expanded bar >> historic main+1965 addition; judge footprint-fit 2/5 HELD.
# 2ef05c75 236m2 NW rejected: Gooch Hill addresses, no school convergence.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f4a42f41-0ba5-466f-9c07-4597d85349bf','version':2,
  'outline':[[-111.127129,45.632699],[-111.127261,45.632644],[-111.127103,45.632459],[-111.127169,45.632431],[-111.127113,45.632364],[-111.127033,45.632397],[-111.126979,45.632334],[-111.126879,45.632375],[-111.126926,45.632431],[-111.126907,45.632438],[-111.127129,45.632699]]},
]
footprints.use(FOOTPRINTS, name='Cottonwood School')
from _big_horn_helpers import band,panels
REF='81000356'; GERS='f4a42f41-0ba5-466f-9c07-4597d85349bf'
b=B(REF,wall=(0.88,0.84,0.74),roof=(0.36,0.34,0.32),trim=(0.94,0.92,0.86),accent=(0.55,0.42,0.30))
EAVE=3.7; b.walls(EAVE); band(b,0,0.5,'stone',0.08); band(b,3.3,3.55,'accent',0.06)
b.gable_roof(EAVE,6.4)
panels(b,9,6,1.05,3.0,w=1.2)  # JUDGE r1: taller classroom windows  # north-east long wall window band (6 per text)
panels(b,1,3,1.15,2.85,w=1.0)
b.porch(5,width_frac=0.7,h=3.0,depth=2.2)  # south gable entry projection approx
panels(b,5,3,1.0,2.6,w=0.95,door_at=1)
panels(b,7,2,1.15,2.7,w=1.0)  # 1965 addition end
b.box('brick',b.cx-6,b.cy+12,5.4,6.9,0.5,0.5)
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 81000356 Cottonwood School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/f4a42f41-0ba5-466f-9c07-4597d85349bf.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/f4a42f41-0ba5-466f-9c07-4597d85349bf.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
