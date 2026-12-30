#!/usr/bin/env python3
"""MANUAL bespoke model 91000813 - Scanned text read + photos: 2.5-story Craftsman box, weatherboard/shingle, hip flared eaves brackets, dormers 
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
 {'gersId':'272873a8-a621-4f96-b455-198274583a7e','version':1,
  'outline':[[-122.6972544,45.5239235],[-122.6970785,45.5239268],[-122.6970821,45.5240201],[-122.6972577,45.5240167],[-122.6972574,45.524009],[-122.6972797,45.5240085],[-122.6972775,45.5239516],[-122.6972555,45.5239521],[-122.6972544,45.5239235]]},
]
footprints.use(FOOTPRINTS, name='Hall, Hazel, House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('91000813',wall=(0.7, 0.62, 0.52),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(7.2)
band(b,3.35,3.6,'trim')
panels(b,0,5,1.1,2.9,1.05,arch=False,doors=())
panels(b,0,5,4.1,5.9,1.05,arch=False,doors=())
panels(b,2,5,4.1,5.9,1.05,arch=False,doors=())
panels(b,1,3,4.1,5.9,1.05,arch=False,doors=())
b.walls(3.35,0,'wall',b._offset(0.06))  # weatherboard first, shingle upper
b.porch(5,width_frac=0.85,h=3.3,depth=2.0)  # west porch 18ft, Tuscan columns simplified
panels(b,5,2,1.1,3.0,1.3,doors=(0,)); panels(b,5,2,4.1,6.2,1.3)  # front picture window + leaded panel above
bay(b,0,-5.8,-90)  # south box window leaded glass, hip cap
dormer(b,-5,0,6.6,180); dormer(b,0,-3.8,6.6,-90); dormer(b,5,0,6.6,0)  # dormers W hip / S shed / E gable approx
b.gable_roof(7.2,10.0,hip=True)
finish(b,7.2,10.0,evidence='Scanned text read + photos: 2.5-story Craftsman box, weatherboard/shingle, hip flared eaves brackets, dormers each side, west porch Tuscan, south leaded box window, polygonal bay.',gaps='Duplex conversion doorway noted in text; original west doorway modelled.',az=125)
