#!/usr/bin/env python3
"""MANUAL bespoke model 05001179 - Scanned text read + photos: 3-story wood weatherboard Colonial Revival apartments, flat wide bracketed eaves, 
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
 {'gersId':'e210cee7-9559-43f6-bc51-02e2896b91f2','version':1,
  'outline':[[-122.6817428,45.5108467],[-122.681412,45.510762],[-122.6813372,45.5109054],[-122.6816681,45.5109901],[-122.6817428,45.5108467]]},
]
footprints.use(FOOTPRINTS, name='Harrison Court Apartments')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('05001179',wall=(0.66, 0.58, 0.48),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(10.6)
band(b,3.55,3.85,'trim')
band(b,10.2,10.7,'trim')
panels(b,0,8,1.2,2.9,1.05,arch=False,doors=())
panels(b,0,8,4.4,6.1,1.05,arch=False,doors=())
panels(b,0,8,7.6,9.3,1.05,arch=False,doors=())
panels(b,2,8,4.4,6.1,1.05,arch=False,doors=())
panels(b,2,8,7.6,9.3,1.05,arch=False,doors=())
panels(b,3,3,0.3,3.1,1.2,doors=(1,))  # west main recessed centre entrance fluted pilasters
panels(b,3,3,4.4,6.1,1.05); panels(b,3,3,7.6,9.3,1.05)
# fire escape simplified, floating balconies removed iter2
panels(b,0,2,0.3,3.0,1.2,doors=(0,))  # south secondary entrance
b.flat_roof(10.6)
finish(b,10.6,11.8,evidence='Scanned text read + photos: 3-story wood weatherboard Colonial Revival apartments, flat wide bracketed eaves, west symmetrical recessed entry pilasters/modillion cornice, belt course, fire escape, south secondary entry.',gaps='Text plan dims garbled in scan; footprint ratio matches photos.',az=125)
