#!/usr/bin/env python3
"""MANUAL bespoke model 80003393 - Text+photos: 2-story cross-plan frame, jerkin-head gables, wide frieze + brackets, tall thin sash Stick trim, 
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
 {'gersId':'85d5e168-ea36-4ec8-b4c7-00cc199557c7','version':1,
  'outline':[[-122.972419,45.297626],[-122.972585,45.297627],[-122.972586,45.297436],[-122.97242,45.297435],[-122.972419,45.297626]]},
]
footprints.use(FOOTPRINTS, name='Edwards, Jesse, House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('80003393',wall=(0.88, 0.86, 0.8),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.35, 0.45, 0.35))

b.walls(6.4)
band(b,5.95,6.35,'trim')
panels(b,0,3,1.0,2.9,0.95,arch=False,doors=())
panels(b,0,3,4.0,5.9,0.95,arch=False,doors=())
panels(b,2,3,1.0,2.9,0.95,arch=False,doors=())
panels(b,2,3,4.0,5.9,0.95,arch=False,doors=())
panels(b,3,4,4.0,5.9,0.95,arch=False,doors=())
b.porch(1,width_frac=0.8,h=3.2,depth=2.0)  # 1915 classical porch west
b.porch(0,width_frac=0.8,h=3.2,depth=2.0)  # porch wraps north
panels(b,1,4,1.0,3.0,0.95,doors=(1,)); panels(b,1,4,4.0,5.9,0.95)  # tall thin Stick windows, west front
b.chimney(0,4,9.6); b.chimney(0,-5,9.6)
b.gable_roof(6.4,9.0,axis=[0,1])
finish(b,6.4,9.0,evidence='Text+photos: 2-story cross-plan frame, jerkin-head gables, wide frieze + brackets, tall thin sash Stick trim, 1915 wrap porch Tuscan Doric on brick piers, low hip porch roof.',gaps='South 5-bay garage attachment not clearly in rectangular footprint; omitted, labelled.',az=140)
