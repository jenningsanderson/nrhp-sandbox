#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86003701 Lower Park Creek Patrol Cabin (1925) MANUAL TierC t1. Text+photos: 1-story
# 24x15ft lap-notched log sapling chinking, 7 purlins, gable extends to front porch,
# corrugated metal bent around purlin ends, stone foundation, shuttered window.
# JUDGE r1 (same-agent): see REVIEW; fixes applied below.
# Match d214497b named Patrol Cabin, only building in 1km, 84.3m.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'d214497b-5d24-4035-a8df-ffa94e8c89bb','version':1,
  'outline':[[-113.5453335,48.3359537],[-113.545337,48.3360119],[-113.5454796,48.3360092],[-113.5454768,48.3359504],[-113.5453335,48.3359537]]},
]
footprints.use(FOOTPRINTS, name='Lower Park Creek Patrol Cabin')
from _big_horn_helpers import band,panels
REF='86003701'; GERS='d214497b-5d24-4035-a8df-ffa94e8c89bb'
b=B(REF,wall=(0.40,0.31,0.21),roof=(0.58,0.58,0.56),trim=(0.33,0.25,0.17),accent=(0.50,0.40,0.28))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.30,0.21,0.14)
EAVE=2.6; b.walls(EAVE)
for h in (0.5,1.0,1.5,2.0): band(b,h,h+0.09,'accent',0.05)
band(b,0,0.3,'stone',0.08); b.gable_roof(EAVE,4.4)
b.porch(0,width_frac=0.92,h=2.45,depth=2.4)  # E gable porch, tie beam/posts
panels(b,0,3,1.0,2.1,w=0.8,door_at=1); panels(b,3,2,1.0,2.1,w=0.85); panels(b,1,1,1.0,2.1,w=0.8)
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 86003701 Lower Park Creek Patrol Cabin): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/d214497b-5d24-4035-a8df-ffa94e8c89bb.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/d214497b-5d24-4035-a8df-ffa94e8c89bb.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
