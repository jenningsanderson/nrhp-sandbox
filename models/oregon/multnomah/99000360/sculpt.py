#!/usr/bin/env python3
"""MANUAL bespoke model 99000360 - Nomination text+photos: 2-story brick Romanesque Revival, 3-bay primary elevation, central paired round arches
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
 {'gersId':'331c2fad-e2a4-4848-bf65-3efdef62c121','version':2,
  'outline':[[-122.6750013,45.5412227],[-122.6750017,45.5410963],[-122.6749022,45.5410961],[-122.6747038,45.5410959],[-122.6747034,45.5412766],[-122.6749174,45.5412768],[-122.6749172,45.5413174],[-122.6750011,45.5413176],[-122.6750013,45.5412227]]},
]
footprints.use(FOOTPRINTS, name='Davis Block')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('99000360',wall=(0.42, 0.26, 0.2),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.55, 0.32, 0.24))

b.walls(7.6)
band(b,3.6,3.95,'trim')
band(b,7.15,7.6,'brick')
panels(b,3,3,4.3,6.6,1.5,arch=True,doors=())
panels(b,4,4,4.3,6.6,1.4,arch=True,doors=())
panels(b,1,3,4.3,6.2,1.2,arch=True,doors=())
panels(b,2,3,4.3,6.2,1.2,arch=True,doors=())
panels(b,3,3,0.4,3.3,3.2,mat='glass',doors=(1,))
panels(b,4,4,0.4,3.3,2.6,mat='glass',doors=(0,))
panels(b,3,2,4.5,6.4,1.0,mat='glass',arch=True,ts=[0.42,0.58])  # central paired round arches
b.flat_roof(7.6)
finish(b,7.6,8.4,evidence='Nomination text+photos: 2-story brick Romanesque Revival, 3-bay primary elevation, central paired round arches upper, cast-iron storefronts, dentil band, corbelled cornice; Albina side round-arch upper windows.',gaps='Rear/west elevations partly documented; west solid brick left plain.',az=40)
