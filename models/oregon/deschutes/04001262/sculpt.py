#!/usr/bin/env python3
"""MANUAL bespoke model 04001262 - Text+photos: 80x50ft 2-story masonry, flat roof parapet, stepped central parapet east, tuff quoins, 5 upper wi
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
 {'gersId':'12e3366b-8cef-4b4d-b8a3-f8ae749f90d1','version':1,
  'outline':[[-121.3120531,44.0597398],[-121.3121691,44.0596338],[-121.3119301,44.0594982],[-121.3118141,44.0596042],[-121.3119951,44.0597067],[-121.3120531,44.0597398]]},
]
footprints.use(FOOTPRINTS, name='Downing Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('04001262',wall=(0.72, 0.62, 0.5),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.78, 0.55, 0.45))

b.walls(7.2)
band(b,3.7,4.0,'trim')
panels(b,2,6,4.4,6.2,1.1,arch=False,doors=())
panels(b,1,5,4.4,6.2,1.1,arch=False,doors=())
panels(b,0,4,4.4,6.2,1.1,arch=False,doors=())
panels(b,3,5,4.4,6.2,1.15)  # five symmetrical upper windows, east front
panels(b,3,4,0.4,3.4,2.6,mat='glass',doors=(1,2))  # storefront + hotel doors
panels(b,2,5,0.5,3.2,2.2,mat='glass',doors=(4,))
# stepped parapet simplified to parapet band iter3 (floating slab removed)
b.flat_roof(7.2)
finish(b,7.2,8.2,evidence='Text+photos: 80x50ft 2-story masonry, flat roof parapet, stepped central parapet east, tuff quoins, 5 upper windows radiating voussoirs, storefronts, stucco south.',gaps='Rear cooler additions simplified into footprint notch.',az=55)
