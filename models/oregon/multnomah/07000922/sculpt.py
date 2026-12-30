#!/usr/bin/env python3
"""MANUAL bespoke model 07000922 - Text read + plans; photos separate/not in Text PDF: 1-story concrete/brick, tan brick S/W bay-and-pier industr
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
 {'gersId':'edd0f0f3-3914-44f3-99ed-e0b2a1c3a08a','version':1,
  'outline':[[-122.6816787,45.5244808],[-122.6816886,45.5247557],[-122.6817885,45.5247539],[-122.6820783,45.5247487],[-122.6820733,45.5246113],[-122.6820682,45.5244738],[-122.6816787,45.5244808]]},
]
footprints.use(FOOTPRINTS, name='Gerber, G.G., Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('07000922',wall=(0.74, 0.64, 0.5),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(6.8)
band(b,5.9,6.5,'trim')
band(b,6.5,6.85,'brick')
panels(b,5,8,2.6,5.4,1.9,arch=False,doors=())
panels(b,0,8,2.6,5.4,1.9,arch=False,doors=())
panels(b,3,4,0.3,4.6,3.2,mat='accent',doors=(1,))  # west roll doors + central garage door
panels(b,4,4,2.6,5.4,2.6)  # industrial steel sash sets west
panels(b,5,6,0.5,3.2,2.8,mat='glass',doors=(2,))  # south storefront/roll doors
b.flat_roof(6.8)
finish(b,6.8,7.6,evidence='Text read + plans; photos separate/not in Text PDF: 1-story concrete/brick, tan brick S/W bay-and-pier industrial sash, roll doors, signage band, stepped cornice, plain N/E party walls.',gaps='Nomination photos not digitized in Text PDF; labelled text/plan-reviewed.',az=125)
