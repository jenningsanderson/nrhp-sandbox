#!/usr/bin/env python3
"""MANUAL bespoke model 85001183 - Text+photos: 22x42ft main 1.5-story brick Storybook, rolled eaves low massing, hip ends inset dormers, living 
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
 {'gersId':'99043fb1-163f-41e7-973e-b68deb37a8fd','version':1,
  'outline':[[-122.7120009,45.5213487],[-122.712092,45.5214703],[-122.7122389,45.5214156],[-122.7121845,45.5213422],[-122.712109,45.5213711],[-122.7120723,45.5213229],[-122.7120009,45.5213487]]},
]
footprints.use(FOOTPRINTS, name='Frye, J. O., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('85001183',wall=(0.55, 0.32, 0.24),roof=(0.3, 0.26, 0.24),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(4.6)
panels(b,0,4,1.0,2.7,0.95,arch=False,doors=())
panels(b,1,3,1.0,2.7,0.95,arch=False,doors=())
panels(b,5,2,1.0,2.7,0.95,arch=False,doors=())
t=T(b,3,4,28); t.walls(0,0,5.5,4.5,4.8,0,'brick'); t.gable(0,0,5.5,4.5,4.8,7.8,axis='v')  # living-room gable, rolled ridge/eaves simplified
panels(b,0,1,4.9,6.3,1.3,arch=True,ts=[0.62])  # circular spider-web leaded window in gable (arch approx)
b.tower(-2,-5,2.6,4.4,roof_h=1.6,mat='brick')  # cylindrical dormer over entry, spider windows
panels(b,4,2,0.3,2.8,1.1,arch=True,doors=(0,))  # arched doorway
b.chimney(1,1,8.4)  # brick chimney/outcropping
b.gable_roof(4.6,7.6,hip=True)
finish(b,4.6,7.6,evidence='Text+photos: 22x42ft main 1.5-story brick Storybook, rolled eaves low massing, hip ends inset dormers, living gable spider-web window, cylindrical entry dormer, arched doors, small casements.',gaps='Rolled eaves approximated with steep hip/gable; footprint larger than main mass (wings/basement).',az=30)
