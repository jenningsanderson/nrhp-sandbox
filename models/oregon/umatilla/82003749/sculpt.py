#!/usr/bin/env python3
"""MANUAL bespoke model 82003749 - Scanned text read + photos: main 50x100ft 2-story + adjoining 1-story, Italianate brick corbel cornice pedimen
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
 {'gersId':'5f9c3eab-d571-4e31-b9e7-79ef4e8da85f','version':1,
  'outline':[[-118.7864545,45.6725902],[-118.786599,45.6728226],[-118.7867754,45.672769],[-118.7866531,45.6725714],[-118.7866306,45.672536],[-118.7864545,45.6725902]]},
]
footprints.use(FOOTPRINTS, name='Hamley and Company Leather Goods Store')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('82003749',wall=(0.55, 0.32, 0.24),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(8.2)
band(b,4.0,4.35,'trim')
band(b,7.7,8.2,'brick')
panels(b,0,8,4.8,7.0,1.25,arch=True,doors=())
panels(b,1,4,4.8,7.0,1.2,arch=True,doors=())
panels(b,4,5,4.8,7.0,1.2,arch=True,doors=())
panels(b,0,6,0.4,3.7,2.8,mat='glass',doors=(2,3))  # north storefronts under wooden canopy
# canopy simplified to storefront band iter2
[t.box(u,0,8.2,9.3,3.2,0.55,'brick') for u in (-8,0,8)] if False else None
# parapet crests simplified to cornice band iter3
b.flat_roof(8.2)
finish(b,8.2,9.2,evidence='Scanned text read + photos: main 50x100ft 2-story + adjoining 1-story, Italianate brick corbel cornice pedimented parapet, segmental upper windows strip pilasters, storefront canopy, east segmental side.',gaps='Excluded westerly single-story portion simplified; footprint merges volumes.',az=35)
