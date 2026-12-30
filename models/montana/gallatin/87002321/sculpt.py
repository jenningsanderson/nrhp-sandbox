#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 87002321 Johnson House 506 N Bozeman -- MANUAL Tier C t2.
# Text+photo: 2-story L-plan brick trigabled Queen Anne vernacular, shingle gables,
# hipped open porch in ell w/ pedimented gable overdoor, 6 turned posts, segmental
# brick arches, shutters, blue asphalt gable roof, central brick chimney, rear shed
# addition, rubble foundation. Facade W (photo looking east).
# Match: queue point 18.1km W (Churchill Rd, rejected); corrected envelope at
# nomination UTM, eb99ee1f CONTAINS exact 506 North Bozeman Avenue address point,
# 135.9m2 square (L+porch+addition merged by OSM/ML). Not assumptive on identity.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca','version':2,
  'outline':[[-111.0340392,45.6841807],[-111.0340335,45.6842863],[-111.0341822,45.6842901],[-111.0341878,45.6841847],[-111.0340392,45.6841807]]},
]
footprints.use(FOOTPRINTS, name='Johnson House')
from _big_horn_helpers import band,panels,gable_dormer
REF='87002321'; GERS='eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca'
b=B(REF,wall=(0.58,0.34,0.26),roof=(0.24,0.28,0.36),trim=(0.88,0.84,0.76),accent=(0.72,0.60,0.46))
b.colors['brick']=(0.55,0.32,0.24); b.colors['door']=(0.25,0.18,0.12)
EAVE=5.8; b.walls(EAVE); band(b,0,0.45,'stone',0.08)
b.gable_roof(EAVE,8.5)  # principal gable; cross-gable below = trigable read
gable_dormer(b,b.cx-4.4,b.cy-2.6,'W',4.4,5.2,7.6,depth=2.6,mat='accent',nwin=1)  # JUDGE r1: front gable bay was sunk in roof  # front shingled gable bay
b.porch(2,width_frac=0.55,h=3.0,depth=2.0)
for _dy in (-2.6,0,2.6): b.box('trim',b.cx-7.6,b.cy+_dy,0,2.8,0.22,0.22)  # JUDGE r2: turned porch posts read  # porch in ell, west facade
panels(b,2,3,1.0,2.7,w=0.9,door_at=1); panels(b,2,3,3.8,5.3,w=0.9)  # west facade bays
panels(b,3,3,1.0,2.7,w=0.9); panels(b,3,3,3.8,5.3,w=0.9)  # south
panels(b,1,2,1.0,2.7,w=0.9); panels(b,1,2,3.8,5.3,w=0.9)  # north
panels(b,0,2,1.0,2.7,w=0.9)  # east rear
b.box('brick',b.cx,b.cy,7.4,9.1,0.7,0.7)  # central chimney
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 87002321 Johnson House): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/eb99ee1f-86e8-4e03-a1f1-6ac6f66e0eca.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
