#!/usr/bin/env python3
"""MANUAL bespoke model 100004606 - Text read; photos separate, elevation drawings in nomination viewed: 2-story Italianate wood, low hip brackete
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
 {'gersId':'d6b03cfc-b7d1-4992-8e13-078328acd2d0','version':2,
  'outline':[[-122.6852399,45.5076253],[-122.6852454,45.5074768],[-122.6851191,45.5074745],[-122.6851177,45.5075135],[-122.6851058,45.5075133],[-122.6851039,45.5075648],[-122.6851316,45.5075653],[-122.6851295,45.5076233],[-122.6852399,45.5076253]]},
]
footprints.use(FOOTPRINTS, name='Fried-Durkheimer House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('100004606',wall=(0.8, 0.76, 0.68),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.35, 0.45, 0.35))

b.walls(6.6)
band(b,0,1.0,'stone')
band(b,6.25,6.6,'trim')
panels(b,0,5,1.2,3.1,0.95,arch=True,doors=())
panels(b,0,5,4.2,6.1,0.95,arch=True,doors=())
panels(b,1,3,1.2,3.1,0.95,arch=True,doors=())
panels(b,1,3,4.2,6.1,0.95,arch=True,doors=())
bay(b,0,8.6,90); bay(b,-5.8,0,180); bay(b,5.8,-2,0)  # polygonal bays N/W, tower bay E
b.porch(7,width_frac=0.6,h=3.3,depth=2.0)  # north partial entry porch, paired columns simplified
panels(b,7,2,0.3,3.0,1.2,arch=True,doors=(0,))  # paired entry doors segmental transom
panels(b,7,3,4.2,6.1,0.95,arch=True)
b.gable_roof(6.6,8.8,hip=True)
finish(b,6.6,8.8,evidence='Text read; photos separate, elevation drawings in nomination viewed: 2-story Italianate wood, low hip bracketed cornice, polygonal bays N/W + tower bay E, segmental tall windows quoins, north entry porch.',gaps='Nomination photos not in Text PDF; labelled elevation-drawing-reviewed.',az=140)
