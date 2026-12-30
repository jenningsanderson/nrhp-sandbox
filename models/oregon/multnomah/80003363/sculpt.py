#!/usr/bin/env python3
"""MANUAL bespoke model 80003363 - Text+photos: 100x100ft 8-story Richardsonian Romanesque, stone rusticated arched base, brick upper tall arched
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
 {'gersId':'0c5dd042-4204-4cb8-9b90-e5106f7010c0','version':1,
  'outline':[[-122.6755237,45.5193963],[-122.675158,45.5192979],[-122.6750172,45.5195547],[-122.6753828,45.5196532],[-122.6755237,45.5193963]]},
]
footprints.use(FOOTPRINTS, name='Dekum, The')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('80003363',wall=(0.5, 0.36, 0.3),roof=(0.25, 0.22, 0.2),trim=(0.68, 0.58, 0.48),accent=(0.42, 0.26, 0.2))

b.walls(36.5)
band(b,6.9,7.5,'stone')
band(b,35.9,36.6,'trim')
panels(b,0,5,1.0,6.4,2.2,arch=True,doors=())
panels(b,1,5,1.0,6.4,2.2,arch=True,doors=())
panels(b,2,5,1.0,6.4,2.2,arch=True,doors=())
panels(b,3,5,1.0,6.4,2.2,arch=True,doors=())
panels(b,0,5,8.2,11.0,1.5,arch=True,doors=())
panels(b,0,5,12.299999999999999,15.1,1.5,arch=True,doors=())
panels(b,0,5,16.4,19.2,1.5,arch=True,doors=())
panels(b,0,5,20.5,23.299999999999997,1.5,arch=True,doors=())
panels(b,0,5,24.599999999999998,27.4,1.5,arch=True,doors=())
panels(b,1,5,8.2,11.0,1.5,arch=True,doors=())
panels(b,1,5,12.299999999999999,15.1,1.5,arch=True,doors=())
panels(b,1,5,16.4,19.2,1.5,arch=True,doors=())
panels(b,1,5,20.5,23.299999999999997,1.5,arch=True,doors=())
panels(b,1,5,24.599999999999998,27.4,1.5,arch=True,doors=())
panels(b,2,5,8.2,11.0,1.5,arch=True,doors=())
panels(b,2,5,12.299999999999999,15.1,1.5,arch=True,doors=())
panels(b,2,5,16.4,19.2,1.5,arch=True,doors=())
panels(b,2,5,20.5,23.299999999999997,1.5,arch=True,doors=())
panels(b,2,5,24.599999999999998,27.4,1.5,arch=True,doors=())
panels(b,3,5,8.2,11.0,1.5,arch=True,doors=())
panels(b,3,5,12.299999999999999,15.1,1.5,arch=True,doors=())
panels(b,3,5,16.4,19.2,1.5,arch=True,doors=())
panels(b,3,5,20.5,23.299999999999997,1.5,arch=True,doors=())
panels(b,3,5,24.599999999999998,27.4,1.5,arch=True,doors=())
panels(b,0,7,29.5,31.8,1.1,arch=False,doors=())
panels(b,1,7,29.5,31.8,1.1,arch=False,doors=())
panels(b,2,7,29.5,31.8,1.1,arch=False,doors=())
panels(b,3,7,29.5,31.8,1.1,arch=False,doors=())
panels(b,0,7,33.2,35.5,1.1,arch=False,doors=())
panels(b,1,7,33.2,35.5,1.1,arch=False,doors=())
panels(b,2,7,33.2,35.5,1.1,arch=False,doors=())
panels(b,3,7,33.2,35.5,1.1,arch=False,doors=())
b.walls(7.0,0,'stone',b._offset(0.18))  # rusticated stone base, 2 stories
b.flat_roof(36.5)
finish(b,36.5,38.3,evidence='Text+photos: 100x100ft 8-story Richardsonian Romanesque, stone rusticated arched base, brick upper tall arched bays, smaller top-floor windows, heavy cornice; footprint matches quarter block.',gaps='Light well/skylight interior not modelled; bay count from photos.',az=35)
