#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 81000342 Reese Creek School -- MANUAL Tier C t2.
# Text+photo SE: 1906 rectangular balloon-frame, central recessed door S wall,
# large enclosed cupola terminating S gable end, concrete block foundation +
# basement stair S, community center.
# Match reassigned 97b650fc (124m, 100.9m2 8.7x12.0, contains 13685 Springhill Rd,
# place Reese Creek Community Center 26.9m): name/use convergence. Nearest 53be
# rejected: Touch of Health place inside, house/business. Assumptive (point offset).
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'97b650fc-683d-442c-950d-b1b2fee2aac0','version':4,
  'outline':[[-111.0799584,45.8757178],[-111.0799612,45.8758242],[-111.0800711,45.8758228],[-111.0800683,45.8757164],[-111.0799584,45.8757178]]},
]
footprints.use(FOOTPRINTS, name='Reese Creek School')
from _big_horn_helpers import band,panels
REF='81000342'; GERS='97b650fc-683d-442c-950d-b1b2fee2aac0'
b=B(REF,wall=(0.91,0.89,0.83),roof=(0.44,0.42,0.40),trim=(0.96,0.95,0.91),accent=(0.76,0.72,0.64))
EAVE=3.7; b.walls(EAVE); band(b,0,0.55,'stone',0.08)  # concrete block foundation
b.gable_roof(EAVE,6.5)
panels(b,3,3,1.05,2.6,w=0.95,door_at=1)  # south front recessed door flanked
panels(b,0,3,1.2,2.9,w=0.95); panels(b,2,3,1.2,2.9,w=0.95)  # E/W classroom windows
panels(b,1,1,1.2,2.9,w=0.9)
# large enclosed cupola at south gable end
b.box('wall',b.cx,b.cy-4.6,6.0,7.5,1.5,1.5); b.box('glass',b.cx,b.cy-4.6,6.55,7.25,1.58,1.58)
b.box('roof',b.cx,b.cy-4.6,7.5,7.85,1.85,1.85)  # JUDGE r1: cupola cap, was double tower
b.box('stone',b.cx+1.8,b.cy-6.3,0,0.5,1.8,1.0)  # basement stair/entry S
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 81000342 Reese Creek School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/97b650fc-683d-442c-950d-b1b2fee2aac0.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/97b650fc-683d-442c-950d-b1b2fee2aac0.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
