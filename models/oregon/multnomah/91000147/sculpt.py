#!/usr/bin/env python3
"""MANUAL bespoke model 91000147 - Scanned text read + photos: 38x26.5ft 2.5-story Colonial stucco/shingle, side gable centre chimney, west veran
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
 {'gersId':'1826ccd6-da8d-446c-862f-aa41e59ed48f','version':1,
  'outline':[[-122.6995209,45.5122084],[-122.6995976,45.5122288],[-122.6996353,45.5121501],[-122.6994783,45.5121121],[-122.6994873,45.5120928],[-122.699393,45.51207],[-122.6993786,45.5120976],[-122.6993471,45.5120887],[-122.6993127,45.512155],[-122.6994327,45.5121896],[-122.6994291,45.5121965],[-122.6995155,45.5122194],[-122.6995209,45.5122084]]},
]
footprints.use(FOOTPRINTS, name='Holman, Rufus C., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('91000147',wall=(0.78, 0.72, 0.64),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(6.4)
band(b,3.35,3.6,'trim')
panels(b,8,4,1.1,2.9,1.05,arch=False,doors=())
panels(b,8,4,4.1,5.9,1.05,arch=False,doors=())
panels(b,0,3,4.1,5.9,1.05,arch=False,doors=())
panels(b,10,3,4.1,5.9,1.05,arch=False,doors=())
b.walls(3.35,0,'wall',b._offset(0.06))  # stucco first, shingle upper/gables
b.porch(2,width_frac=0.8,h=3.4,depth=2.2)  # west veranda roman-doric columns brick piers simplified
panels(b,7,2,0.3,3.1,1.3,arch=True,doors=(0,))  # south entrance arched pediment portico fanlight (approx edge)
b.chimney(0,0,10.0)  # centre chimney
panels(b,1,2,6.8,7.9,0.8,arch=True)  # quarter-round attic windows approx
b.gable_roof(6.4,9.2,axis=[0,1])
finish(b,6.4,9.2,evidence='Scanned text read + photos: 38x26.5ft 2.5-story Colonial stucco/shingle, side gable centre chimney, west veranda roman-doric, south arched entrance portico fanlight, quarter-round attic windows, garage under terrace.',gaps='Footprint includes veranda/garage terrace; queue height 3.1m/1 floor wrong, modelled from text/photos.',az=125,height_note='Overture 1 floor/3.1m conflicts with 2.5-story nomination/photos')
