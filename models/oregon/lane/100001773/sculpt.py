#!/usr/bin/env python3
"""MANUAL bespoke model 100001773 - Text read; photos separate/not in Text PDF, 1987 figure + plans viewed: 30x40ft 2.5-story Craftsman, south off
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
 {'gersId':'fcd1e9c6-cd45-4282-b7b0-0e8f3d26c3b6','version':3,
  'outline':[[-123.086535,44.045796],[-123.086529,44.045652],[-123.086392,44.045654],[-123.086395,44.045733],[-123.08639,44.045734],[-123.086393,44.045799],[-123.086535,44.045796]]},
]
footprints.use(FOOTPRINTS, name='Foster-Simmons House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('100001773',wall=(0.72, 0.62, 0.5),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(6.4)
band(b,0,0.9,'stone')
band(b,3.35,3.6,'trim')
panels(b,0,5,1.1,2.9,1.05,arch=False,doors=())
panels(b,0,5,4.1,5.9,1.05,arch=False,doors=())
panels(b,2,3,4.1,5.9,1.05,arch=False,doors=())
b.walls(3.35,0,'wall',b._offset(0.06))  # clapboard first, shingle upper above beltcourse (colour same family)
b.porch(1,width_frac=0.55,h=3.3,depth=2.2)  # offset partial porch south, heavy concrete piers simplified
t=T(b,7.5,-5,90); t.walls(0,0,4.2,5.5,3.2,0,'wall'); t.gable(0,0,4.2,5.5,3.2,5.0,axis='v')  # front-gabled porte-cochere east
panels(b,1,3,1.1,3.0,1.4,doors=(0,))  # tripartite front + entry
dormer(b,-4.6,0,6.6,180); dormer(b,4.6,0,6.6,0)  # gable dormers E/W
b.chimney(-4.8,2,9.8); b.chimney(2.5,4.5,9.6)  # west concrete-block + NE red brick chimneys
b.gable_roof(6.4,9.4,axis=[0,1])
finish(b,6.4,9.4,evidence='Text read; photos separate/not in Text PDF, 1987 figure + plans viewed: 30x40ft 2.5-story Craftsman, south offset porch concrete piers, east porte-cochere, clapboard/shingle beltcourse, dormers E/W, west oriel.',gaps='Nomination photos not digitized in Text PDF; labelled figure/plan-reviewed, not full photo set.',az=-55)
