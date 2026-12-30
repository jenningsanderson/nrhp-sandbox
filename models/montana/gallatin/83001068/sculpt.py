#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 83001068 Upper Madison School (queue tier N) -- MANUAL Tier C t2.
# Text+photo SE: wood-frame gable-ended shiplap, enclosed entry vestibule E wall,
# window band one side only (S in photo), privies W not modeled, concrete foundation.
# Match reassigned 39ab8cd8 (460m W of queue pt, 100.2m2 14.7x7.1 long E-W, CONTAINS
# 10975 Buffalo Jump Rd, place Old Madisson Valley School House 0.9m): definite.
# Nearest 32c2/d2c7 rejected: 10900 Buffalo Jump Rd farm cluster E.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9','version':4,
  'outline':[[-111.4754383,45.7434104],[-111.4754394,45.7433487],[-111.4752517,45.743347],[-111.4752506,45.7434088],[-111.4754383,45.7434104]]},
]
footprints.use(FOOTPRINTS, name='Upper Madison School')
from _big_horn_helpers import band,panels
REF='83001068'; GERS='39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9'
b=B(REF,wall=(0.90,0.87,0.80),roof=(0.30,0.31,0.33),trim=(0.95,0.93,0.88),accent=(0.74,0.70,0.62))
EAVE=3.5; b.walls(EAVE); band(b,0,0.4,'stone',0.07)
b.gable_roof(EAVE,6.0)
# enclosed vestibule east end (photo: lower gable front, door flanked windows)
vx,vy=b.cx+5.6,b.cy
b.box('wall',vx,vy,0,2.85,4.4,5.6)
# JUDGE r2: vestibule gable ridge E-W, slopes N/S (was roof spike)
b.quad('roof',[vx-2.5,2.85,-(vy-3.1)],[vx+2.5,2.85,-(vy-3.1)],[vx+2.5,4.15,-vy],[vx-2.5,4.15,-vy])
b.quad('roof',[vx+2.5,2.85,-(vy+3.1)],[vx-2.5,2.85,-(vy+3.1)],[vx-2.5,4.15,-vy],[vx+2.5,4.15,-vy])
b.tri('wall',[vx+2.2,2.85,-(vy-2.8)],[vx+2.2,2.85,-(vy+2.8)],[vx+2.2,4.15,-vy])
panels(b,2,3,1.05,2.6,w=0.9,door_at=1)  # east vestibule front
panels(b,1,5,1.2,2.9,w=0.95)  # south window band (one side only)
panels(b,3,1,1.2,2.9,w=0.9)   # north largely blank
panels(b,0,1,1.2,2.9,w=0.9)   # west gable end
finish(b,ROOT/f'models/montana/gallatin/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 83001068 Upper Madison School): this bespoke
# script's legacy finish writes models/montana/gallatin/models-by-gers/39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/gallatin/models-by-gers/39ab8cd8-1c1b-4b68-a8ff-c4e8220577a9.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
