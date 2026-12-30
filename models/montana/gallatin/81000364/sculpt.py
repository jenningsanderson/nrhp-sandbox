#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000364 Trident School -- MANUAL Tier C t2, HELD sculpt.
# Text+photo S: 1-story frame stucco gable, 6 windows S wall, central door E,
# 1914 addition E end 3 large bays+small window S, centered door E + small enclosed
# cupola above; double-length rectangular form.
# Match 9efa0320 nearest (52m, 65.8m2) is only E fragment; d6d00dec 39.8m2 W is
# second fragment -- ML split of double-length school, neither roots whole form.
# Judge footprint-fit 2/5 HELD pending footprint merge/redraw. Cement-plant
# candidates S (380d/d122 >1100m2) rejected oversize/industrial.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9efa0320-f513-4814-a681-ca7fe9061d3c','version':4,
  'outline':[[-111.4747969,45.9492943],[-111.4746711,45.9493462],[-111.4747094,45.9493911],[-111.4748352,45.9493392],[-111.4747969,45.9492943]]},
]
footprints.use(FOOTPRINTS, name='Trident School')
from _big_horn_helpers import band,panels
REF='81000364'; GERS='9efa0320-f513-4814-a681-ca7fe9061d3c'
b=B(REF,wall=(0.86,0.82,0.72),roof=(0.40,0.37,0.34),trim=(0.62,0.50,0.38),accent=(0.70,0.62,0.50))
EAVE=3.7; b.walls(EAVE); band(b,0,0.4,'stone',0.07)
b.gable_roof(EAVE,5.9)
panels(b,0,5,1.05,3.0,w=1.15)  # JUDGE r1: denser south bays  # south-east long wall bays (fragment share of 6+3)
panels(b,1,2,1.0,2.6,w=0.95,door_at=0)  # east door end
panels(b,2,2,1.15,2.9,w=1.0)
# small enclosed cupola over east door
b.box('wall',b.cx+4.4,b.cy+2.6,5.2,6.5,1.15,1.15); b.box('glass',b.cx+4.4,b.cy+2.6,5.75,6.3,1.22,1.22); b.box('roof',b.cx+4.4,b.cy+2.6,6.5,6.85,1.45,1.45)  # JUDGE r1: cupola read as chimney, add glazed band
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 81000364 Trident School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/9efa0320-f513-4814-a681-ca7fe9061d3c.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/9efa0320-f513-4814-a681-ca7fe9061d3c.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
