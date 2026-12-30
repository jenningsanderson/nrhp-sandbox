#!/usr/bin/env python3
"""MANUAL bespoke model 78002313 - Text+photos: terra-cotta Renaissance temple, 100x150ft lot, tall aedicule windows floors 3-4, square mezzanine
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
 {'gersId':'8344cf49-a7dd-4ed7-9c8e-c1c98ef4ef85','version':2,
  'outline':[[-122.6824447,45.5204855],[-122.6823056,45.5207437],[-122.6826771,45.5208428],[-122.682683,45.5208319],[-122.6828764,45.5204762],[-122.6828882,45.5204545],[-122.6825156,45.5203551],[-122.6824945,45.5203939],[-122.6824447,45.5204855]]},
]
footprints.use(FOOTPRINTS, name='Elks Temple')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('78002313',wall=(0.8, 0.74, 0.64),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.72, 0.6, 0.45))

b.walls(34.5)
band(b,4.2,4.7,'trim')
band(b,16.2,16.8,'trim')
band(b,33.8,34.8,'trim')
panels(b,0,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,1,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,2,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,3,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,4,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,5,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,6,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,7,7,5.0,7.2,1.3,arch=False,doors=())
panels(b,0,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,1,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,2,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,3,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,4,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,5,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,6,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,7,7,9.5,15.5,1.4,arch=False,doors=())
panels(b,0,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,1,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,2,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,3,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,4,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,5,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,6,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,7,7,18.0,24.0,1.4,arch=False,doors=())
panels(b,0,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,1,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,2,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,3,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,4,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,5,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,6,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,7,7,26.5,29.0,1.2,arch=False,doors=())
panels(b,0,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,1,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,2,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,3,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,4,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,5,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,6,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,7,7,30.5,33.0,1.2,arch=False,doors=())
panels(b,5,7,0.4,3.9,2.4,mat='glass',doors=(3,))  # plate-glass storefronts, west entrance bay centre
[b.box('trim',-21,-6+i*4,0,4.6,0.55,0.55) for i in range(4)]  # Doric loggia columns (approx position)
b.box('trim',-21.2,0,4.6,5.4,0.7,15.0)  # triglyph frieze / balcony slab
b.flat_roof(34.5)
finish(b,34.5,37.4,evidence='Text+photos: terra-cotta Renaissance temple, 100x150ft lot, tall aedicule windows floors 3-4, square mezzanine/5th, Doric entrance loggia west, balustrade balcony, modillion cornice.',gaps='Aedicule pediments simplified; L-shaped footprint extruded as-is.',az=125)
