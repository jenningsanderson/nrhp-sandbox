#!/usr/bin/env python3
"""MANUAL bespoke model 88000093 - Text+photos: 7-story pink/white stucco Mediterranean, symmetrical north elevation steel sash, central bay entr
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
 {'gersId':'58ccf79a-750e-40b2-8f15-6076b2ac9e48','version':3,
  'outline':[[-122.7002078,45.5230414],[-122.6998695,45.5228612],[-122.6996368,45.522691],[-122.6995049,45.5227763],[-122.6997831,45.5229848],[-122.7001055,45.5231395],[-122.7002078,45.5230414]]},
]
footprints.use(FOOTPRINTS, name='Envoy Apartment Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('88000093',wall=(0.82, 0.68, 0.6),roof=(0.65, 0.35, 0.25),trim=(0.88, 0.86, 0.8),accent=(0.6, 0.25, 0.18))

b.walls(20.5)
band(b,17.6,18.0,'trim')
band(b,19.9,20.6,'trim')
panels(b,3,8,2.2,4.0,1.15,arch=False,doors=())
panels(b,3,8,5.1,6.9,1.15,arch=False,doors=())
panels(b,3,8,8.0,9.8,1.15,arch=False,doors=())
panels(b,3,8,10.899999999999999,12.7,1.15,arch=False,doors=())
panels(b,3,8,13.8,15.6,1.15,arch=False,doors=())
panels(b,3,8,16.7,18.5,1.15,arch=False,doors=())
panels(b,4,8,2.2,4.0,1.15,arch=False,doors=())
panels(b,4,8,5.1,6.9,1.15,arch=False,doors=())
panels(b,4,8,8.0,9.8,1.15,arch=False,doors=())
panels(b,4,8,10.899999999999999,12.7,1.15,arch=False,doors=())
panels(b,4,8,13.8,15.6,1.15,arch=False,doors=())
panels(b,4,8,16.7,18.5,1.15,arch=False,doors=())
panels(b,0,6,2.2,4.0,1.1,arch=False,doors=())
panels(b,0,6,5.1,6.9,1.1,arch=False,doors=())
panels(b,0,6,8.0,9.8,1.1,arch=False,doors=())
panels(b,0,6,10.899999999999999,12.7,1.1,arch=False,doors=())
panels(b,0,6,13.8,15.6,1.1,arch=False,doors=())
panels(b,0,6,16.7,18.5,1.1,arch=False,doors=())
panels(b,1,5,2.2,4.0,1.1,arch=False,doors=())
panels(b,1,5,5.1,6.9,1.1,arch=False,doors=())
panels(b,1,5,8.0,9.8,1.1,arch=False,doors=())
panels(b,1,5,10.899999999999999,12.7,1.1,arch=False,doors=())
panels(b,1,5,13.8,15.6,1.1,arch=False,doors=())
panels(b,1,5,16.7,18.5,1.1,arch=False,doors=())
t=T(b,4,7,50)
t.walls(0,0,9,3.2,22.6,0,'wall')  # central bay / penthouse with arched windows + sign
t.row('+v',0,0,9,3.2,3,19.2,21.6,1.2,arch=True)
t.box(0,2.2,0,3.4,4.5,1.6,'trim')  # entry, banded Doric columns simplified
t.slab(0,2.4,6.5,2.2,6.2,'trim')  # 2nd-floor balcony
t.box(0,1.8,21.8,23.4,5.5,0.35,'accent')  # neon Envoy sign crowning centre (block form)
b.flat_roof(20.5)
finish(b,20.5,23.0,evidence='Text+photos: 7-story pink/white stucco Mediterranean, symmetrical north elevation steel sash, central bay entry/balconies/eagle pediment/Envoy sign, belt course 6-7, bevelled cornice, red-tile end roofs.',gaps='Queue height 12.0m/6 floors contradicts text/photos 7 stories; modelled ~21m, height discrepancy noted. Hillside footprint irregular.',az=50,height_note='Overture height 12.0m conflicts with 7-story nomination/photos; modelled from text/photos')
