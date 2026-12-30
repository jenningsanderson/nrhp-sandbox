#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 88001096 Walsh Guest Lodge (1922, moved 1963) MANUAL TierC t1. Text+photos read/viewed:
# 33x30ft 2-story log, steep metal gable, long shed dormers N+S, frame gable ends horiz siding,
# 6/6 sash pairs 1st/single 2nd, front/rear stoops, 1980 screen room+deck E (footprint 17.5m long
# merges lodge+deck). Match f471e45e 38.7m, 10285 Inside North Fork Rd at edge; 116c privy-size rejected.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'f471e45e-b9a2-4d1a-9ce4-b7c4369b159f','version':1,
  'outline':[[-114.3183387,48.8042166],[-114.3183415,48.8041374],[-114.3181109,48.804134],[-114.3181081,48.8042132],[-114.3183387,48.8042166]]},
]
footprints.use(FOOTPRINTS, name="Walsh's, Johnnie, Guest Lodge")
from _big_horn_helpers import band,panels,shed_dormer
REF='88001096'; GERS='f471e45e-b9a2-4d1a-9ce4-b7c4369b159f'
b=B(REF,wall=(0.36,0.27,0.18),roof=(0.55,0.56,0.54),trim=(0.75,0.70,0.60),accent=(0.45,0.35,0.24))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.28,0.19,0.12)
EAVE=5.6; b.walls(EAVE)
for h in (0.6,1.4,2.2,3.0,3.8,4.6): band(b,h,h+0.09,'accent',0.05)
band(b,0,0.35,'stone',0.08)
b.gable_roof(EAVE,9.2)
shed_dormer(b,b.cx,b.cy-3.6,'S',9.0,5.2,6.6,depth=2.2,mat='accent',nwin=4)  # long S shed dormer
shed_dormer(b,b.cx,b.cy+3.4,'N',9.0,5.2,6.6,depth=2.2,mat='accent',nwin=4)  # long N shed dormer
panels(b,1,5,1.0,2.6,w=0.95); panels(b,1,4,3.6,5.0,w=0.85)   # S paired/single 6/6
panels(b,3,5,1.0,2.6,w=0.95); panels(b,3,4,3.6,5.0,w=0.85)   # N
panels(b,2,3,1.0,2.6,w=0.9,door_at=1); panels(b,2,1,3.8,5.0,w=0.8)  # E gable front+stoop door
panels(b,0,2,1.0,2.6,w=0.9,door_at=0)
b.porch(2,width_frac=0.45,h=2.9,depth=1.6)  # E stoop/screen-deck zone
b.box('stone',b.cx-2,b.cy,7.6,9.1,0.7,0.7)
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 88001096 Walsh's, Johnnie, Guest Lodge): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/f471e45e-b9a2-4d1a-9ce4-b7c4369b159f.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/f471e45e-b9a2-4d1a-9ce4-b7c4369b159f.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
