#!/usr/bin/env python3
"""MANUAL bespoke model 06000097 - Text+photos: 2-story board-formed concrete, flat parapet, square pilasters recessed bays, plain signage panel 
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
 {'gersId':'51ca6b1d-704a-421c-87a4-9071394b3525','version':1,
  'outline':[[-122.6653333,45.5156033],[-122.6653328,45.515688],[-122.6653325,45.5157394],[-122.6657229,45.5157405],[-122.6657236,45.5156043],[-122.6653333,45.5156033]]},
]
footprints.use(FOOTPRINTS, name='Enterprise Planing Mill')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('06000097',wall=(0.68, 0.64, 0.58),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(7.8)
band(b,3.9,4.35,'trim')
band(b,7.45,7.85,'trim')
panels(b,2,6,4.6,6.8,1.8,arch=False,doors=())
panels(b,4,6,4.6,6.8,1.8,arch=False,doors=())
panels(b,0,2,4.6,6.8,1.5,arch=False,doors=())
panels(b,3,4,0.3,3.6,2.4,mat='accent',doors=(1,))  # glazed sliding loading doors west
panels(b,3,3,4.6,6.8,2.2)  # banks of 6/6 sash upper west
panels(b,4,5,0.5,3.4,2.6,mat='glass',doors=(2,))
# pilasters expressed by panel rhythm south
b.flat_roof(7.8)
finish(b,7.8,8.4,evidence='Text+photos: 2-story board-formed concrete, flat parapet, square pilasters recessed bays, plain signage panel between floors, banks of 6/6 sash, sliding loading doors, south parapet higher.',gaps='1988 east addition excluded/labelled in gaps; footprint rectangular main block.',az=125)
