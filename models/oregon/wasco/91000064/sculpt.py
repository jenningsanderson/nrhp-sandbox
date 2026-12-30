#!/usr/bin/env python3
"""MANUAL bespoke model 91000064 - Text+photos: 24x40ft 1.5-story Queen Anne weatherboard, hip + gabled north projection, turret over front porch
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
 {'gersId':'f7d53745-b6fc-4824-a5bc-291b85c33132','version':1,
  'outline':[[-121.1890756,45.5979187],[-121.1891335,45.5978549],[-121.1889078,45.5977547],[-121.1887873,45.5978876],[-121.1889133,45.5979435],[-121.188976,45.5978745],[-121.1890756,45.5979187]]},
]
footprints.use(FOOTPRINTS, name='Glenn, Hugh, House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('91000064',wall=(0.82, 0.78, 0.7),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.35, 0.45, 0.35))

b.walls(5.8)
band(b,0,0.8,'stone')
panels(b,2,5,1.1,2.9,0.95,arch=True,doors=())
panels(b,1,3,1.1,2.9,0.95,arch=True,doors=())
panels(b,5,3,1.1,2.9,0.95,arch=True,doors=())
b.tower(4,5,3.6,7.6,roof_h=3.0)  # turret over front porch, conical roof
b.porch(3,width_frac=0.75,h=3.2,depth=2.0)  # north porch turned posts simplified
bay(b,9,5,58)  # bay north
# dormers removed iter3 (floating); turret/porch carry form
b.chimney(-3,-2,10.2); b.chimney(3,3,10.0)
b.gable_roof(5.8,9.6,hip=True)
finish(b,5.8,9.6,evidence='Text+photos: 24x40ft 1.5-story Queen Anne weatherboard, hip + gabled north projection, turret over front porch, dormers E/W, bay north, porches N/E, tall segmental windows label molds.',gaps='Footprint rotated/larger incl. porches; turret position approx from photos.',az=60)
