#!/usr/bin/env python3
"""MANUAL bespoke model 89000096 - Text+photos: 2-story red combed brick, flat parapet, south 5 shops, central projecting entry with pedimented p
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
 {'gersId':'95f2326c-9622-4e25-bb25-a9729b980f12','version':1,
  'outline':[[-122.6281314,45.5121542],[-122.6279373,45.5121542],[-122.6277432,45.5121542],[-122.6277423,45.5123651],[-122.6277422,45.5123991],[-122.6281305,45.5123998],[-122.6281314,45.5121542]]},
]
footprints.use(FOOTPRINTS, name='Douglas Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('89000096',wall=(0.55, 0.32, 0.24),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(7.0)
band(b,3.55,3.95,'trim')
band(b,6.7,7.05,'trim')
panels(b,4,8,4.2,5.9,1.1,arch=False,doors=())
panels(b,5,6,1.0,2.7,1.1,arch=False,doors=())
panels(b,5,6,4.2,5.9,1.1,arch=False,doors=())
panels(b,2,5,4.2,5.9,1.1,arch=False,doors=())
panels(b,0,3,0.4,3.2,3.0,mat='glass',doors=(1,))
panels(b,1,3,0.4,3.2,3.0,mat='glass',doors=(1,))
panels(b,0,3,4.2,5.9,1.3); panels(b,1,3,4.2,5.9,1.3)  # paired upper sash
b.box('brick',0,-13.8,0,8.6,4.6,0.7)  # central projecting entry bay, pedimented parapet
t=T(b,0,-14.2,0); t.pyramid(0,0,4.8,0.9,8.6,9.5,'brick')  # pediment cap
# pediment pair omitted in iter2 (rendered on roof plane in iter1)
b.flat_roof(7.0)
finish(b,7.0,7.6,evidence='Text+photos: 2-story red combed brick, flat parapet, south 5 shops, central projecting entry with pedimented parapet + sunburst, paired upper sash, dentilled frieze, concrete quoins/panels.',gaps='North/rear elevations undocumented in photos; regular rhythm assumed and labelled.',az=-35)
