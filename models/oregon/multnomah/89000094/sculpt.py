#!/usr/bin/env python3
"""MANUAL bespoke model 89000094 - Text+photos: 2-story pebble stucco, shallow hip, central 2-story north porch Doric + balustrade, 3 front dorme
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
 {'gersId':'0cd155e5-a784-499c-b65b-39b8f22f076c','version':1,
  'outline':[[-122.6523424,45.5142208],[-122.6523434,45.5140474],[-122.6521466,45.5140468],[-122.6521456,45.5142202],[-122.6523424,45.5142208]]},
]
footprints.use(FOOTPRINTS, name='Eugenia Apartments')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('89000094',wall=(0.8, 0.74, 0.64),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.55, 0.32, 0.24))

b.walls(6.8)
band(b,0,1.1,'stone')
band(b,6.45,6.8,'trim')
panels(b,0,4,1.3,3.0,1.1,arch=False,doors=())
panels(b,0,4,4.3,6.0,1.1,arch=False,doors=())
panels(b,2,4,1.3,3.0,1.1,arch=False,doors=())
panels(b,2,4,4.3,6.0,1.1,arch=False,doors=())
panels(b,1,3,4.3,6.0,1.1,arch=False,doors=())
t=T(b,0,9.8,0)
t.box(0,0.9,1.1,1.35,8.6,2.2,'stone')
[t.box(u,1.7,1.1,6.6,0.4,0.4,'trim') for u in (-3.6,-1.2,1.2,3.6)]  # 4 Doric porch columns, 2-story porch
t.slab(0,0.9,9.2,2.6,6.85,'trim'); t.slab(0,0.9,9.2,2.6,3.95,'trim')  # porch roof + upper balustrade deck
panels(b,3,3,1.3,3.1,1.2,doors=(1,)); panels(b,3,2,4.3,6.1,1.0,arch=True)  # segmented arch, 2 round-arch windows
dormer(b,-4.5,7.6,7.8,90); dormer(b,0,7.9,8.0,90); dormer(b,4.5,7.6,7.8,90)  # 3 front dormers, centre round-head
[b.chimney(x,y,10.0) for x,y in [(-5,-5),(5,-5),(-5,4),(5,4)]]  # 4 red brick chimneys
b.gable_roof(6.8,9.5,hip=True)
finish(b,6.8,9.5,evidence='Text+photos: 2-story pebble stucco, shallow hip, central 2-story north porch Doric + balustrade, 3 front dormers, side hip dormers, 4 brick chimneys, dentil cornice, elevated main floor.',gaps='NRHP point 38.8m from footprint (name sim 1.0); footprint dims match apartment form, publishable with note.',az=140)
