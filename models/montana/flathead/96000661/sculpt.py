#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 96000661 Wurtz Homestead MANUAL TierC t1 (main 1920 family home; 1917 cabin/root cellar/
# garage/sauna contributing-or-not outbuildings not modeled). Text+photos: 1.5-story 28x32ft
# square-hewn dovetail log, steep gable wood shingle gable ends, W gable porch (1960, part
# enclosed log), rear shed porch enclosed vertical log, mixed double-hung + shutters.
# JUDGE r1 (same-agent): see REVIEW; fixes applied below.
# Match b20d158f named Wurtz Cabin 56.8m (ML+OSM, square merged footprint incl porches);
# db19f558 58m2 NE rejected (garage/outbuilding scale, unnamed).
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b20d158f-c8fc-41eb-b346-81ab8009bea2','version':2,
  'outline':[[-114.3885888,48.8990001],[-114.3886716,48.8989176],[-114.3885143,48.8988493],[-114.3884294,48.8989339],[-114.3884588,48.8989466],[-114.3884457,48.8989598],[-114.3885526,48.8990062],[-114.3885679,48.898991],[-114.3885888,48.8990001]]},
]
footprints.use(FOOTPRINTS, name='Wurtz Homestead')
from _big_horn_helpers import band,panels
REF='96000661'; GERS='b20d158f-c8fc-41eb-b346-81ab8009bea2'
b=B(REF,wall=(0.40,0.31,0.21),roof=(0.45,0.42,0.38),trim=(0.70,0.62,0.50),accent=(0.52,0.44,0.33))
b.colors['glass']=(0.20,0.26,0.30); b.colors['door']=(0.30,0.21,0.14)
EAVE=3.3; b.walls(EAVE)
for h in (0.6,1.3,2.0,2.7): band(b,h,h+0.09,'accent',0.05)
b.gable_roof(EAVE,6.4)  # steep gable, principal (NW-SE) axis
b.porch(0,width_frac=0.55,h=2.8,depth=2.0)  # front gable porch zone
for e,c in [(0,3),(1,3),(2,2)]: panels(b,e,c,1.0,2.5,w=0.9,door_at=1 if e==0 else None)
panels(b,0,2,3.6,4.9,w=0.8)  # gable-end upper windows/shutters zone
b.box('stone',b.cx+1.5,b.cy-1.0,5.8,7.6,0.65,0.65)
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 96000661 Wurtz Homestead): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/b20d158f-c8fc-41eb-b346-81ab8009bea2.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/b20d158f-c8fc-41eb-b346-81ab8009bea2.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
