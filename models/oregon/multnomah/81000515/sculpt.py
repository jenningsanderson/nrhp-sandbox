#!/usr/bin/env python3
"""MANUAL bespoke model 81000515 - Text+photos: 40x80ft 3-story hip-roof Colonial Revival frame, weatherboard (green at nomination), ashlar basem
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
 {'gersId':'3f516adc-3d6f-45fa-bfb2-1b0e161ed19d','version':1,
  'outline':[[-122.6936898,45.5254937],[-122.6936836,45.5252879],[-122.6935066,45.5252905],[-122.6935128,45.5254963],[-122.6936898,45.5254937]]},
]
footprints.use(FOOTPRINTS, name='Dayton Apartment Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('81000515',wall=(0.42, 0.5, 0.42),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.35, 0.45, 0.35))

b.walls(9.6)
band(b,0,1.0,'stone')
band(b,6.45,6.8,'trim')
panels(b,0,6,1.2,2.7,1.0,arch=False,doors=())
panels(b,0,6,4.2,5.9,1.0,arch=False,doors=())
panels(b,0,6,7.2,8.9,1.0,arch=False,doors=())
panels(b,2,6,1.2,2.7,1.0,arch=False,doors=())
panels(b,2,6,4.2,5.9,1.0,arch=False,doors=())
panels(b,2,6,7.2,8.9,1.0,arch=False,doors=())
panels(b,1,3,4.2,5.9,1.0,arch=False,doors=())
panels(b,1,3,7.2,8.9,1.0,arch=False,doors=())
t=T(b,b.cx,b.cy,0)
t.box(0,11.9,0.9,1.15,7.5,2.4,'stone')  # portico deck
[t.box(u,12.7,1.0,9.3,0.42,0.42,'trim') for u in (-3.2,-1.1,1.1,3.2)]  # tetrastyle Ionic columns, 2-story portico
t.slab(0,11.9,8.2,2.8,9.55,'trim')
t.slab(0,11.9,8.2,2.8,6.15,'trim')  # upper deck
t.box(0,11.9,5.0,6.1,7.6,0.18,'trim')  # geometric grillwork deck rail (simplified)
panels(b,3,3,1.2,2.9,1.1,mat='glass',doors=(1,))
panels(b,3,3,4.2,5.9,1.1)
panels(b,3,3,7.2,8.9,1.1)
dormer(b,0,10.2,10.6,90)  # shingle bell-cast front dormer, pedimented gable
b.gable_roof(9.6,12.4,hip=True)
finish(b,9.6,12.4,evidence='Text+photos: 40x80ft 3-story hip-roof Colonial Revival frame, weatherboard (green at nomination), ashlar basement, north tetrastyle portico with decks, Ionic pilasters, dentil belt cornice, front dormer.',gaps='Side projecting bays simplified to window rhythm; paint colour from nomination text, B/W photos.',az=140)
