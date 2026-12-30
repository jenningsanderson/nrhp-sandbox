#!/usr/bin/env python3
"""MANUAL bespoke model 06000096 - Text+photos: 1.5-story Tudor, brick first / stucco half-timber above, slate hip projecting gables all sides, p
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
 {'gersId':'a16c8dd8-b95c-4261-945c-a9a58b64b698','version':1,
  'outline':[[-122.6483698,45.6005443],[-122.6483689,45.6005942],[-122.6484218,45.6005942],[-122.6484227,45.6005443],[-122.6484855,45.6005441],[-122.648486,45.6004834],[-122.6484651,45.6004838],[-122.6484648,45.6004397],[-122.6483951,45.6004401],[-122.6483953,45.6004459],[-122.6483437,45.6004459],[-122.6483442,45.6004586],[-122.6482619,45.6004582],[-122.6482614,45.6005199],[-122.6483242,45.6005207],[-122.6483251,45.6005442],[-122.6483698,45.6005443]]},
]
footprints.use(FOOTPRINTS, name='Fisher, Raymond and Catherine, House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('06000096',wall=(0.84, 0.8, 0.72),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(5.6)
panels(b,0,2,1.1,2.8,1.0,arch=False,doors=())
panels(b,4,3,1.1,2.8,1.0,arch=False,doors=())
panels(b,12,3,3.6,5.2,1.0,arch=False,doors=())
b.walls(3.1,0,'brick',b._offset(0.15))  # brick first story
b.walls(5.6,3.1,'wall',b._offset(0.05))  # stucco false half-timber above (timbering simplified)
dormer(b,-3.5,-3.5,5.4,-135); dormer(b,3.5,-3.5,5.4,-45); dormer(b,0,5,5.4,90)  # projecting gables
panels(b,11,2,0.3,2.9,1.2,arch=True,doors=(0,))  # round-arch entry (approx edge)
b.chimney(2,0,9.8); b.chimney(-3,-2,9.4)
b.gable_roof(5.6,9.2,hip=True)
finish(b,5.6,9.2,evidence='Text+photos: 1.5-story Tudor, brick first / stucco half-timber above, slate hip projecting gables all sides, paired 6/6 lead-came, round-arch door, daylight basement north, NW garage.',gaps='Garage/sleeping porch simplified; half-timber pattern not modelled as texture.',az=-45)
