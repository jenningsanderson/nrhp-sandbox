#!/usr/bin/env python3
"""MANUAL bespoke model 07001129 - Text + historic photos in nomination: 12-story (6+6), yellow brick shaft floors 3-10, white terra-cotta capita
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
 {'gersId':'3fbebc87-2c0b-4424-85ec-2918c7dc6567','version':1,
  'outline':[[-122.6772774,45.5190994],[-122.6769054,45.5190005],[-122.6767635,45.5192625],[-122.6771355,45.5193614],[-122.6772774,45.5190994]]},
]
footprints.use(FOOTPRINTS, name='Failing Office Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('07001129',wall=(0.78, 0.66, 0.45),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.72, 0.6, 0.45))

b.walls(46.5)
band(b,7.2,7.8,'trim')
band(b,39.8,40.4,'trim')
band(b,45.2,46.6,'trim')
panels(b,0,5,1.0,6.8,2.2,arch=False,doors=())
panels(b,1,5,1.0,6.8,2.2,arch=False,doors=())
panels(b,2,5,1.0,6.8,2.2,arch=False,doors=())
panels(b,3,5,1.0,6.8,2.2,arch=False,doors=())
panels(b,0,5,9.0,11.6,1.7,arch=False,doors=())
panels(b,0,5,12.9,15.5,1.7,arch=False,doors=())
panels(b,0,5,16.8,19.4,1.7,arch=False,doors=())
panels(b,0,5,20.7,23.299999999999997,1.7,arch=False,doors=())
panels(b,0,5,24.6,27.2,1.7,arch=False,doors=())
panels(b,0,5,28.5,31.1,1.7,arch=False,doors=())
panels(b,0,5,32.4,35.0,1.7,arch=False,doors=())
panels(b,0,5,36.3,38.9,1.7,arch=False,doors=())
panels(b,1,5,9.0,11.6,1.7,arch=False,doors=())
panels(b,1,5,12.9,15.5,1.7,arch=False,doors=())
panels(b,1,5,16.8,19.4,1.7,arch=False,doors=())
panels(b,1,5,20.7,23.299999999999997,1.7,arch=False,doors=())
panels(b,1,5,24.6,27.2,1.7,arch=False,doors=())
panels(b,1,5,28.5,31.1,1.7,arch=False,doors=())
panels(b,1,5,32.4,35.0,1.7,arch=False,doors=())
panels(b,1,5,36.3,38.9,1.7,arch=False,doors=())
panels(b,2,5,9.0,11.6,1.7,arch=False,doors=())
panels(b,2,5,12.9,15.5,1.7,arch=False,doors=())
panels(b,2,5,16.8,19.4,1.7,arch=False,doors=())
panels(b,2,5,20.7,23.299999999999997,1.7,arch=False,doors=())
panels(b,2,5,24.6,27.2,1.7,arch=False,doors=())
panels(b,2,5,28.5,31.1,1.7,arch=False,doors=())
panels(b,2,5,32.4,35.0,1.7,arch=False,doors=())
panels(b,2,5,36.3,38.9,1.7,arch=False,doors=())
panels(b,3,5,9.0,11.6,1.7,arch=False,doors=())
panels(b,3,5,12.9,15.5,1.7,arch=False,doors=())
panels(b,3,5,16.8,19.4,1.7,arch=False,doors=())
panels(b,3,5,20.7,23.299999999999997,1.7,arch=False,doors=())
panels(b,3,5,24.6,27.2,1.7,arch=False,doors=())
panels(b,3,5,28.5,31.1,1.7,arch=False,doors=())
panels(b,3,5,32.4,35.0,1.7,arch=False,doors=())
panels(b,3,5,36.3,38.9,1.7,arch=False,doors=())
panels(b,0,5,41.0,44.2,1.7,arch=False,doors=())
panels(b,1,5,41.0,44.2,1.7,arch=False,doors=())
panels(b,2,5,41.0,44.2,1.7,arch=False,doors=())
panels(b,3,5,41.0,44.2,1.7,arch=False,doors=())
b.walls(46.5,39.8,'trim',b._offset(0.14))  # capital: top 2 floors white glazed terra cotta
[b.box('accent',-15,15,5+i*4.2,5.15+i*4.2,3.6,0.9) for i in range(9)]  # fire escape NE corner (approx)
[b.box('accent',15,-15,5+i*4.2,5.15+i*4.2,3.6,0.9) for i in range(9)]  # fire escape SW corner
b.flat_roof(46.5)
finish(b,46.5,48.6,evidence='Text + historic photos in nomination: 12-story (6+6), yellow brick shaft floors 3-10, white terra-cotta capital top 2 + elaborate cornice, 5 bays primary facades, retail base, fire escapes.',gaps='Text U-plan deep east light well not in solid square footprint; modelled solid outline, mismatch labelled. Photos separate from Text PDF; historic images viewed.',az=35,mismatch={'type': 'solid-footprint-vs-U-plan', 'note': 'east light well internal, footprint is outer square'})
