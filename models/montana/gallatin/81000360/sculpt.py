#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000360 Dry Creek School -- MANUAL Tier C t2.
# Text+photo NE: 1902 framed 1-room, central door recessed E wall, open cupola W
# end of roof, community center; side window band.
# Match reassigned c8abf2d5 (549m E of queue pt, 123.7m2 12.9x10.0, CONTAINS 1030
# Dry Creek School Road, place Dry Creek School 18.5m): name+road convergence.
# Nearest 5f8c (1525 Dry Creek School Rd near) rejected: no place, house-scale
# cluster W. Assumptive on point offset only.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'c8abf2d5-f5b5-4761-8182-891cabc2731c','version':4,
  'outline':[[-111.218004,45.8748269],[-111.2178405,45.8748299],[-111.2178439,45.8749176],[-111.2180074,45.8749146],[-111.218004,45.8748269]]},
]
footprints.use(FOOTPRINTS, name='Dry Creek School')
from _big_horn_helpers import band,panels
REF='81000360'; GERS='c8abf2d5-f5b5-4761-8182-891cabc2731c'
b=B(REF,wall=(0.90,0.87,0.80),roof=(0.42,0.40,0.37),trim=(0.95,0.93,0.88),accent=(0.74,0.70,0.62))
EAVE=3.7; b.walls(EAVE); band(b,0,0.35,'stone',0.07)
b.gable_roof(EAVE,6.4)
panels(b,1,3,1.05,2.6,w=0.95,door_at=1)  # east recessed central door
panels(b,2,4,1.2,2.9,w=0.95)  # north window band (photo)
panels(b,0,3,1.2,2.9,w=0.95)  # south
panels(b,3,1,1.2,2.9,w=0.9)   # west gable end
# open cupola west end: posts + cap
for dx,dy in [(-0.55,-0.55),(0.55,-0.55),(-0.55,0.55),(0.55,0.55)]:
    b.box('trim',b.cx-4.6+dx,b.cy+dy,6.1,7.15,0.16,0.16)
b.tower(-4.6,0,1.6,7.15,roof_h=0.85,mat='trim')
b.box('brick',b.cx+4.8,b.cy,5.6,6.9,0.45,0.45)
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 81000360 Dry Creek School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/c8abf2d5-f5b5-4761-8182-891cabc2731c.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/c8abf2d5-f5b5-4761-8182-891cabc2731c.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
