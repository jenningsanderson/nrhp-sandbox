#!/usr/bin/env python3
"""MANUAL bespoke model 78002316 - Scanned text read + photos: 2.5-story Queen Anne Shingle hip-gabled, cross gable east eye-brow dormer, NE turr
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
 {'gersId':'3bb46f09-7604-4a01-9ff6-73a90b06a662','version':2,
  'outline':[[-122.6926651,45.5255349],[-122.6928186,45.5255335],[-122.692818,45.5255011],[-122.6928455,45.5255006],[-122.6928414,45.5253677],[-122.69271,45.5253677],[-122.6926423,45.5253254],[-122.6925893,45.5253667],[-122.6926201,45.5253874],[-122.6926255,45.5255025],[-122.6926329,45.5255025],[-122.6926336,45.5255067],[-122.6926342,45.5255114],[-122.6926382,45.5255166],[-122.6926429,45.5255208],[-122.692651,45.5255255],[-122.692659,45.5255283],[-122.6926651,45.5255288],[-122.6926651,45.5255349]]},
]
footprints.use(FOOTPRINTS, name='Heusner, George F., House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('78002316',wall=(0.76, 0.7, 0.6),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(7.2)
band(b,0,1.4,'stone')
panels(b,8,5,1.2,3.0,1.1,arch=False,doors=())
panels(b,8,5,4.2,6.1,1.1,arch=False,doors=())
panels(b,0,4,4.2,6.1,1.1,arch=False,doors=())
panels(b,3,5,4.2,6.1,1.1,arch=False,doors=())
b.walls(3.4,0,'wall',b._offset(0.05))  # clapboard first, shingle above
b.tower(5.5,6.5,3.8,8.6,roof_h=3.4)  # NE semicircular turret conical (square approx)
b.porch(8,width_frac=0.85,h=3.5,depth=2.3)  # veranda east, rough stone supports simplified
b.porch(4,width_frac=0.7,h=3.5,depth=2.1)  # veranda wraps south
dormer(b,9.8,0,8.2,0)  # cross-gable east eye-brow dormer approx
b.chimney(-3,4,12.0); b.chimney(3,-4,11.6)  # stone chimneys
b.gable_roof(7.2,11.4,hip=True)
finish(b,7.2,11.4,evidence='Scanned text read + photos: 2.5-story Queen Anne Shingle hip-gabled, cross gable east eye-brow dormer, NE turret conical, veranda stone supports wraps south, clapboard/shingle, stone chimneys.',gaps='Turret curve in footprint pts; tower overlay approx.',az=45)
