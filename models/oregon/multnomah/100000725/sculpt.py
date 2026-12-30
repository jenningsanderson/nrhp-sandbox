#!/usr/bin/env python3
"""MANUAL bespoke model 100000725 - Scanned text read as page images + embedded interior/exterior photos: 1-story over raised basement Northwest R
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
 {'gersId':'84c27ab7-0347-4dec-b7ac-8f0c4ddc95e8','version':1,
  'outline':[[-122.7002198,45.4940983],[-122.7002203,45.4941726],[-122.7002208,45.4941863],[-122.7004978,45.4941859],[-122.7004972,45.4940978],[-122.7002198,45.4940983]]},
]
footprints.use(FOOTPRINTS, name='Harris, Dr. Homer H., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('100000725',wall=(0.6, 0.48, 0.38),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.35, 0.45, 0.35))

b.walls(4.6)
band(b,0,1.3,'stone')
panels(b,2,7,1.4,3.6,1.9,arch=False,doors=())
panels(b,0,2,1.4,3.6,1.6,arch=False,doors=())
panels(b,4,6,1.5,3.7,2.2,mat='glass',doors=(2,))  # south entry + banks fixed windows
panels(b,3,3,0.4,2.6,2.4,mat='accent',doors=(1,))  # west double garage lower + pedestrian door
panels(b,3,7,3.9,4.5,0.85)  # seven fixed clerestory windows west gable
# east deck omitted iter2 (floating slab)
b.chimney(2,0,6.8)  # brick island chimney
b.gable_roof(4.6,6.2,axis=[1,0])
finish(b,4.6,6.2,evidence='Scanned text read as page images + embedded interior/exterior photos: 1-story over raised basement Northwest Regional, shallow asymmetrical gable exposed rafters deep fascia, shingle/vertical wood, south entry, fixed window banks, west clerestory + garage, east deck.',gaps='Text footprint 130x60ft vs queue 21.7x9.8m/212m2 discrepancy (decks/lot in text figure); NRHP point 29.7m away; footprint area matches house floor area, publishable with mismatch note.',az=-45,mismatch={'type': 'dimension-variance', 'textFootprintFt': '130x60', 'queueDimsM': '21.7x9.8', 'distanceM': 29.7})
