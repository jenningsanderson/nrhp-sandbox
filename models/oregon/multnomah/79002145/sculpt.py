#!/usr/bin/env python3
"""MANUAL bespoke model 79002145 - Text+photos: Queen Anne variegated shingles, wrap veranda pierced frieze/railing, salient gables vergeboards, 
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
 {'gersId':'55a81e92-c1c9-4bd6-ad23-0f5c749658a9','version':1,
  'outline':[[-122.6491789,45.5181923],[-122.6493667,45.5181929],[-122.6493673,45.518093],[-122.6491795,45.5180924],[-122.6491789,45.5181923]]},
]
footprints.use(FOOTPRINTS, name='Fenton, William D., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('79002145',wall=(0.72, 0.64, 0.52),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(6.8)
band(b,0,0.8,'stone')
panels(b,0,4,1.1,2.9,1.0,arch=False,doors=())
panels(b,0,4,4.1,5.9,1.0,arch=False,doors=())
panels(b,3,3,4.1,5.9,1.0,arch=False,doors=())
b.porch(1,width_frac=0.85,h=3.3,depth=2.1)  # wrap veranda west, pierced frieze simplified
b.porch(2,width_frac=0.85,h=3.3,depth=2.1)  # veranda wraps south
panels(b,1,3,1.1,3.0,1.05,doors=(1,)); panels(b,1,3,4.1,6.0,1.05)  # salient west gable windows
panels(b,2,4,1.1,3.0,1.0); panels(b,2,4,4.1,5.9,1.0)
b.chimney(2,-4,10.8)  # flare-top chimney south, rebuilt straight
b.gable_roof(6.8,10.4,axis=[1,0])
finish(b,6.8,10.4,evidence='Text+photos: Queen Anne variegated shingles, wrap veranda pierced frieze/railing, salient gables vergeboards, porch pediment pargetry, chimney south.',gaps='Pierced ornament simplified to porch slabs/posts; ridge cresting missing at nomination, omitted.',az=140)
