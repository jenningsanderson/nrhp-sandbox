#!/usr/bin/env python3
"""MANUAL bespoke model 77001112 - Scanned text read + photos: 50x100ft 6-story 90ft+ rust-brown pressed brick, off-white terra-cotta trim, east 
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
 {'gersId':'175f2eb6-9942-411d-869a-3111d90be7b4','version':1,
  'outline':[[-122.6752288,45.5191689],[-122.675158,45.5192979],[-122.6755237,45.5193963],[-122.6755944,45.5192673],[-122.6752288,45.5191689]]},
]
footprints.use(FOOTPRINTS, name='Hamilton Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('77001112',wall=(0.52, 0.36, 0.3),roof=(0.25, 0.22, 0.2),trim=(0.86, 0.8, 0.68),accent=(0.42, 0.26, 0.2))

b.walls(25.0)
band(b,7.6,8.2,'trim')
band(b,23.8,25.2,'trim')
panels(b,0,4,8.6,11.4,1.9,arch=False,doors=())
panels(b,0,4,12.7,15.5,1.9,arch=False,doors=())
panels(b,0,4,16.799999999999997,19.6,1.9,arch=False,doors=())
panels(b,0,4,20.9,23.7,1.9,arch=False,doors=())
panels(b,0,4,0.4,7.2,2.4,mat='glass',doors=(0,2))  # ground storefront granite columns, recessed lobby south bay
panels(b,0,4,4.6,7.0,1.9)  # second-floor paired sash terra-cotta surround
b.box('trim',7.9,0,15.8,17.0,0.35,4.5)  # HAMILTON name panel at 4th floor line (approx east)
b.flat_roof(25.0)
finish(b,25.0,26.4,evidence='Scanned text read + photos: 50x100ft 6-story 90ft+ rust-brown pressed brick, off-white terra-cotta trim, east 4 equal bays paired sash, granite ground columns Greek Ionic, frieze festoons, grand modillion cornice, name panel.',gaps='Side walls party walls to Dekum/Masonic, plain; light court rear not modelled.',az=55)
