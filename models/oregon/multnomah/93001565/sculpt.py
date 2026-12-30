#!/usr/bin/env python3
"""MANUAL bespoke model 93001565 - Scanned text read + photos: centre 32x60ft 2-story white brick Georgian, 1.5-story wings + east service/garage
Evidence: nomination text read + photos viewed (substitute/text-only labelled
in metadata where applicable); render-vs-photo iteration; Overture footprint
roots/orients it. No generic generator, no photo textures."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'14985cab-af80-4566-b790-43cb78d72c63','version':1,
  'outline':[[-122.7250389,45.504858],[-122.725038,45.5048708],[-122.7251216,45.5048731],[-122.7251226,45.5048633],[-122.7252035,45.5048656],[-122.7252043,45.5048519],[-122.7252448,45.5048531],[-122.7252438,45.5048629],[-122.7253148,45.5048644],[-122.7253191,45.5047958],[-122.7252536,45.5047932],[-122.7252528,45.5048088],[-122.7252096,45.5048077],[-122.7252135,45.5047665],[-122.724964,45.5047586],[-122.7249622,45.5047851],[-122.7249344,45.5047847],[-122.724934,45.5047759],[-122.7247319,45.504769],[-122.7247274,45.5048318],[-122.7248445,45.5048354],[-122.7248435,45.5048452],[-122.7249215,45.5048476],[-122.724922,45.5048241],[-122.7249527,45.5048254],[-122.7249623,45.5048566],[-122.7250389,45.504858]]},
]
footprints.use(FOOTPRINTS, name='Haycox, Ernest, Estate')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('93001565',wall=(0.88, 0.86, 0.8),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.55, 0.32, 0.24))

b.walls(5.4,0,'wall')  # 1.5-story wings + service wing in long footprint
b.flat_roof(5.4)  # wing roofs simplified iter2
t=T(b,0,0,0)
t.walls(0,0,18.3,11.5,7.6,0,'wall'); t.gable(0,0,18.3,11.5,7.6,10.4,axis='u')  # centre 32x60ft 2-story Georgian block
t.row('-v',0,0,18.3,11.5,5,1.2,3.1,1.25,doors=(2,)); t.row('-v',0,0,18.3,11.5,5,4.4,6.3,1.15)  # north 5-bay, paired 6/6 black shutters simplified
t.row('+v',0,0,18.3,11.5,5,4.4,6.3,1.15)
t.walls(0,-6.6,5.0,2.2,7.8,0,'wall'); t.gable(0,-6.6,5.0,2.2,7.8,9.8,axis='v')  # north projecting entrance bay Palladian
[t.box(u,6.2,0,7.4,0.45,0.45,'trim') for u in range(-8,9,4)]  # south 2-story portico slender columns
t.slab(0,5.8,18.6,3.0,7.65,'trim')  # portico roof / curved bay simplified
t.box(-9.4,0,7.6,10.8,0.9,0.9,'brick'); t.box(9.4,0,7.6,10.8,0.9,0.9,'brick')  # parapet chimneys at gable ends
dormer(b,-16,3,6.2,90); dormer(b,16,3,6.2,90)  # wing dormers
finish(b,5.4,9.6,evidence='Scanned text read + photos: centre 32x60ft 2-story white brick Georgian, 1.5-story wings + east service/garage, north projecting bay Palladian, paired 6/6 black shutters, south 2-story portico curved bay, parapet chimneys.',gaps='Long footprint includes wings; centre block rooted at centroid, wing heights simplified.',az=140)
