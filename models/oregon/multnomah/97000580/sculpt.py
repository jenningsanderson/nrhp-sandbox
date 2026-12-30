#!/usr/bin/env python3
"""MANUAL bespoke model 97000580 - Text+photos: 60x60ft 1-story brick Mediterranean, red tile pent roof N/E over flat roof, soldier frieze, plate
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
 {'gersId':'2aee215c-1704-4d5c-9cb4-e0a056126198','version':1,
  'outline':[[-122.6364507,45.5163543],[-122.6364517,45.5161976],[-122.6362217,45.5161969],[-122.6362207,45.5163536],[-122.6364507,45.5163543]]},
]
footprints.use(FOOTPRINTS, name='Genoa Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('97000580',wall=(0.66, 0.44, 0.36),roof=(0.6, 0.25, 0.18),trim=(0.85, 0.8, 0.68),accent=(0.35, 0.55, 0.45))

b.walls(4.6)
band(b,4.15,4.55,'brick')
panels(b,0,3,1.2,3.0,1.4,arch=False,doors=())
panels(b,1,3,1.2,3.2,1.6,arch=False,doors=())
panels(b,3,5,0.5,3.5,2.4,mat='glass',doors=(2,))  # north plate-glass storefronts, smoked transoms
panels(b,2,4,0.5,3.5,2.4,mat='glass',doors=(0,))  # east storefronts + corner diagonal entry approx
b.box('roof',0,8.6,4.2,4.6,18.4,1.5)  # red clay tile pent roof north
b.box('roof',8.6,0,4.2,4.6,1.5,18.4)  # tile pent roof east
b.box('accent',0,9.15,0,0.75,17.5,0.35)  # ceramic tile bulkheads green/pink (band)
b.box('accent',9.15,0,0,0.75,0.35,17.5)
b.flat_roof(4.6)
finish(b,4.6,5.3,evidence='Text+photos: 60x60ft 1-story brick Mediterranean, red tile pent roof N/E over flat roof, soldier frieze, plate storefronts, tile bulkheads, corner diagonal entrance.',gaps='Footprint 18x17.4m vs text 60x60ft (18.3m) close.',az=45)
