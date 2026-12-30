#!/usr/bin/env python3
"""MANUAL bespoke model 80003366 - Scanned text read + photos: 3-story Italianate brick (queue 1 floor/5m wrong), north 5 shops cast-iron, arcuat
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
 {'gersId':'23f83b65-71a6-4d9f-9c02-13f65bcbe5e7','version':1,
  'outline':[[-122.6777279,45.5263902],[-122.677731,45.5265306],[-122.678082,45.5265268],[-122.678079,45.5263864],[-122.6777279,45.5263902]]},
]
footprints.use(FOOTPRINTS, name='Harlow Block')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('80003366',wall=(0.55, 0.32, 0.24),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(12.2)
band(b,4.15,4.5,'trim')
band(b,11.6,12.3,'trim')
panels(b,1,9,4.8,7.4,1.15,arch=True,doors=())
panels(b,1,9,8.6,11.2,1.15,arch=True,doors=())
panels(b,2,5,4.8,7.4,1.15,arch=True,doors=())
panels(b,2,5,8.6,11.2,1.15,arch=True,doors=())
panels(b,0,5,8.6,11.2,1.15,arch=True,doors=())
panels(b,1,5,0.4,3.9,3.4,mat='glass',doors=(1,))  # five north shops cast-iron pilasters, hotel entrance left of centre
t=T(b,-3,8.2,0); t.pyramid(0,0,5.5,0.7,12.3,13.6,'brick')  # triangular crest HARLOW 82 BLOCK over hotel entry
[b.box('accent',-14.2,0,4.5+i*3.8,4.65+i*3.8,0.9,4.0) for i in range(3)]  # west fire escape landings
b.flat_roof(12.2)
finish(b,12.2,13.2,evidence='Scanned text read + photos: 3-story Italianate brick (queue 1 floor/5m wrong), north 5 shops cast-iron, arcuated upper windows hoodmolds/belts, crowning cornice, triangular crest over hotel entry, west fire escape.',gaps='Queue height/floors contradict nomination/photos; modelled 3 stories ~13m.',az=140,height_note='Overture 1 floor/5.0m conflicts with 3-story nomination/photos')
