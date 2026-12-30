#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86000353 Loneman Fire Lookout (1930) MANUAL TierC t1. Text+photos: 14x14ft 2-story,
# 10ft enclosed tower lower (solid, board-batten door, lapboard), upper cab double-pane
# windows + catwalk wrap 4 sides, cedar pyramidal hip roof, rubblestone/concrete pad.
# JUDGE r1 (same-agent): see REVIEW; fixes applied below.
# Match be274243 named Loneman Lookout 63.3m, place Loneman Mountain Lookout at footprint.
import sys; sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'be274243-0e50-4c72-9d50-46ed3cc1d548','version':1,
  'outline':[[-113.7695621,48.489044],[-113.76956,48.4890875],[-113.7696356,48.4890891],[-113.7696377,48.4890456],[-113.7695621,48.489044]]},
]
footprints.use(FOOTPRINTS, name='Loneman Fire Lookout')
from _big_horn_helpers import band,panels
REF='86000353'; GERS='be274243-0e50-4c72-9d50-46ed3cc1d548'
b=B(REF,wall=(0.35,0.28,0.20),roof=(0.30,0.25,0.20),trim=(0.78,0.74,0.66),accent=(0.45,0.36,0.26))
b.colors['glass']=(0.18,0.24,0.30); b.colors['door']=(0.28,0.20,0.13)
b.walls(3.0)  # enclosed tower lower
for h in (0.7,1.4,2.1): band(b,h,h+0.08,'accent',0.04)  # lapboard courses
band(b,0,0.35,'stone',0.09)
panels(b,3,1,0.05,2.2,w=0.95,door_at=0)  # board-batten entry S
b.box('trim',b.cx,b.cy,2.95,3.18,6.3,5.7)  # catwalk slab wrap
for dx,dy in [(-2.9,-2.6),(2.9,-2.6),(2.9,2.6),(-2.9,2.6)]: b.box('trim',b.cx+dx,b.cy+dy,3.18,4.05,0.14,0.14)
b.box('wall',b.cx,b.cy,3.18,5.55,4.4,4.0)  # upper cab inset from catwalk
for sgn in (-1,1):
    for k in (-1.3,0,1.3):
        b.box('glass',b.cx+k,b.cy+sgn*2.05,3.75,5.35,1.05,0.14)
        b.box('glass',b.cx+sgn*2.25,b.cy+k*0.85,3.75,5.35,0.14,1.0)
# pyramidal hip roof over cab (judge r1: tower() box swallowed glazing)
_cs=[[b.cx-2.6,b.cy-2.4],[b.cx+2.6,b.cy-2.4],[b.cx+2.6,b.cy+2.4],[b.cx-2.6,b.cy+2.4]]
_ap=[b.cx,7.45,-b.cy]
for _i in range(4): b.tri('roof',b.P(_cs[_i],5.55),b.P(_cs[(_i+1)%4],5.55),_ap)
finish(b,ROOT/f'models/montana/flathead/models-by-gers/{GERS}.gltf')

# --- county-package candidate (2026-12-29 redo, 86000353 Loneman Fire Lookout): this bespoke
# script's legacy finish writes models/montana/flathead/models-by-gers/be274243-0e50-4c72-9d50-46ed3cc1d548.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/flathead/models-by-gers/be274243-0e50-4c72-9d50-46ed3cc1d548.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
