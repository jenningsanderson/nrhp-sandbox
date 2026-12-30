#!/usr/bin/env python3
"""MANUAL bespoke model 93000455 - Text+photos: 2.5-story clapboard, full front porch paired columns/X railing, centre oriel, wide eaves brackets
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
 {'gersId':'caa263a7-73fa-4d02-acdb-53de40dc3043','version':1,
  'outline':[[-122.69215,45.5248378],[-122.6921488,45.5247849],[-122.6921666,45.5247847],[-122.6921648,45.5247086],[-122.6919673,45.5247108],[-122.6919674,45.524718],[-122.6919207,45.5247185],[-122.6919219,45.5247699],[-122.6919972,45.5247691],[-122.6919985,45.5248218],[-122.6920338,45.5248214],[-122.6920342,45.5248392],[-122.69215,45.5248378]]},
]
footprints.use(FOOTPRINTS, name='Goodman, Joseph, House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('93000455',wall=(0.76, 0.7, 0.6),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(7.0)
band(b,0,1.0,'stone')
panels(b,3,5,1.1,2.9,1.05,arch=False,doors=())
panels(b,3,5,4.1,5.9,1.05,arch=False,doors=())
panels(b,11,3,4.1,5.9,1.05,arch=False,doors=())
panels(b,6,2,4.1,5.9,1.05,arch=False,doors=())
b.porch(0,width_frac=0.9,h=3.4,depth=2.2)  # full-width front porch paired square columns brick piers
b.box('trim',-10.2,0,3.4,3.65,1.6,9.5)  # porch flat roof / quatrefoil X railing simplified
bay(b,-9.0,0,180)  # centre half-round oriel over porch roof
dormer(b,0,6.0,7.0,90); dormer(b,4,6.0,6.9,90)  # Everett side gables
b.chimney(0,-4,10.8)  # large exterior red brick chimney south/west, corbelled
b.gable_roof(7.0,10.6,axis=[1,0])
finish(b,7.0,10.6,evidence='Text+photos: 2.5-story clapboard, full front porch paired columns/X railing, centre oriel, wide eaves brackets, twin front/back gables quatrefoil bargeboards, side gables, red brick chimney.',gaps='Later addition direction approx from footprint; lookout beams omitted.',az=125)
