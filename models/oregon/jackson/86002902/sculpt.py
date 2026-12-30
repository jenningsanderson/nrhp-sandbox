#!/usr/bin/env python3
"""MANUAL bespoke model 86002902 - Text+photos: reinforced concrete, 1910 2-story main 7 Chicago bays + 1914 1-story addition, flat parapet, stor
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
 {'gersId':'04fbfa07-6ff2-4b9c-8512-04a3bd3d4330','version':1,
  'outline':[[-122.7117233,42.1951894],[-122.7115793,42.195114],[-122.7114284,42.1952722],[-122.7119054,42.1955208],[-122.7121027,42.1953145],[-122.7117721,42.1951383],[-122.7117233,42.1951894]]},
]
footprints.use(FOOTPRINTS, name='Enders Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('86002902',wall=(0.76, 0.7, 0.6),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.72, 0.6, 0.45))

b.walls(7.2)
band(b,3.75,4.05,'trim')
band(b,6.8,7.2,'trim')
panels(b,2,12,4.3,6.3,1.7,arch=False,doors=())
panels(b,3,6,4.3,6.3,1.4,arch=False,doors=())
panels(b,4,7,4.3,6.3,1.4,arch=False,doors=())
panels(b,2,12,0.4,3.4,2.6,mat='glass',doors=(5,))  # recessed storefronts, NE facade; centre Columbia Hotel entry
panels(b,2,7,4.3,6.3,2.4,ts=[0.08,0.2,0.32,0.44,0.56,0.68,0.8])  # Chicago windows, 1910 main block bays
b.flat_roof(7.2)
finish(b,7.2,7.9,evidence='Text+photos: reinforced concrete, 1910 2-story main 7 Chicago bays + 1914 1-story addition, flat parapet, storefronts, centre hotel entry leaded transom, plain stucco addition cross bands.',gaps='Footprint L-shape merges main+addition heights; modelled at main-block height with addition noted, Citizens Bank abutting west not modelled.',az=55)
