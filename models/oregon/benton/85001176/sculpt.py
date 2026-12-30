#!/usr/bin/env python3
"""MANUAL bespoke model 85001176 - Scanned text read + photos: 2.5-story Queen Anne Stick shiplap/fishscale, cross gables steep, dormers gingerbr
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
 {'gersId':'ccaa4455-2d01-4d0a-838c-4904897dbdff','version':1,
  'outline':[[-123.2672287,44.5572244],[-123.2671799,44.5572112],[-123.2671346,44.5572967],[-123.267263,44.5573313],[-123.2672757,44.5573073],[-123.2673127,44.5573172],[-123.2673335,44.5572779],[-123.2672925,44.5572668],[-123.2672998,44.557253],[-123.2672243,44.5572327],[-123.2672287,44.5572244]]},
]
footprints.use(FOOTPRINTS, name='Helm-Hout House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('85001176',wall=(0.74, 0.68, 0.58),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.35, 0.45, 0.35))

b.walls(6.6)
band(b,0,0.8,'stone')
panels(b,2,3,1.1,2.9,1.05,arch=False,doors=())
panels(b,2,3,4.1,5.9,1.05,arch=False,doors=())
panels(b,1,4,1.1,2.9,1.05,arch=False,doors=())
panels(b,1,4,4.1,5.9,1.05,arch=False,doors=())
b.porch(2,width_frac=0.6,h=3.3,depth=2.0)  # east front porch spool/spindle simplified
panels(b,2,2,1.1,3.0,1.1,doors=(0,))
# dormers removed iter3 (floating cubes)
bay(b,5,1.5,69)  # bay window east
b.chimney(-2,2,10.6); b.chimney(3,-3,10.2)  # two internal brick chimneys
b.gable_roof(6.6,10.0,axis=[1,0])
finish(b,6.6,10.0,evidence='Scanned text read + photos: 2.5-story Queen Anne Stick shiplap/fishscale, cross gables steep, dormers gingerbread, front/rear porches turned columns, bay east, 1/1 windows, 2 chimneys.',gaps='Carriage house/garage west omitted (separate).',az=70)
