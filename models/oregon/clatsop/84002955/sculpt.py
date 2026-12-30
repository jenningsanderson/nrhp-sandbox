#!/usr/bin/env python3
"""MANUAL bespoke model 84002955 - Text+photos: 2.5-story channel siding, stone foundation, north 2-story polygonal bay + gable, Eastlake porch, 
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
 {'gersId':'fe4b98ec-135f-403b-85ff-ae3c85088fd5','version':4,
  'outline':[[-123.8247183,46.18581],[-123.8246065,46.1858134],[-123.8246079,46.1858353],[-123.8246123,46.1858351],[-123.8246129,46.185844],[-123.8245821,46.1858449],[-123.8245926,46.1860092],[-123.824649,46.1860074],[-123.8246501,46.1860251],[-123.8247408,46.1860223],[-123.8247331,46.1859013],[-123.8247241,46.1859016],[-123.8247183,46.18581]]},
]
footprints.use(FOOTPRINTS, name='Ferguson, Albert W., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('84002955',wall=(0.45, 0.4, 0.36),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(6.8)
band(b,0,0.9,'stone')
panels(b,4,5,1.1,2.9,1.05,arch=False,doors=())
panels(b,4,5,4.1,5.9,1.05,arch=False,doors=())
panels(b,8,4,4.1,5.9,1.05,arch=False,doors=())
panels(b,10,3,1.1,2.9,1.05,arch=False,doors=())
bay(b,1.5,11.6,90)  # north parlor bay rebuilt wider, identical bay above
b.porch(7,width_frac=0.7,h=3.2,depth=1.9)  # Eastlake front porch, flat roof (approx edge)
panels(b,7,2,1.1,3.0,1.1,doors=(0,)); panels(b,7,2,4.1,6.0,1.1)
t=T(b,0,-9.5,0); t.walls(0,0,9.5,4.5,3.4,0,'wall'); t.hip(0,0,9.5,4.5,3.4,5.2)  # hipped kitchen wing south
b.chimney(-2,5,10.8); b.chimney(2,-4,9.8)
b.gable_roof(6.8,10.2,axis=[0,1])
finish(b,6.8,10.2,evidence='Text+photos: 2.5-story channel siding, stone foundation, north 2-story polygonal bay + gable, Eastlake porch, 4 gables flat centre roof, south hipped kitchen wing, brick chimneys.',gaps='Flat 12ft square centre roof approximated by gable/hip massing.',az=140)
