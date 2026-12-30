#!/usr/bin/env python3
"""MANUAL bespoke model 06000570 - Text+photos: 1912 2-story rusticated concrete-block, 50x99ft, castellated parapet, molded entablature, rock-fa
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
 {'gersId':'71d134c6-d806-4b81-af95-5d02468b5694','version':2,
  'outline':[[-122.7923469,44.7964094],[-122.7927598,44.7964107],[-122.7927625,44.7960006],[-122.7923496,44.7959992],[-122.7923469,44.7964094]]},
]
footprints.use(FOOTPRINTS, name='Deidrich Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('06000570',wall=(0.78, 0.72, 0.62),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.72, 0.6, 0.45))

t=T(b,8,0,90)  # historic 50x99ft block rooted at NE portion of oversize footprint
t.walls(0,0,30.2,15.2,7.4,0,'wall')
t.slab(0,0,30.6,15.6,7.55,'roof')
t.row('+u',0,0,30.2,15.2,3,4.6,6.4,2.2)  # east front upper window groups
t.row('+u',0,0,30.2,15.2,2,0.4,3.4,4.2,mat='glass',doors=(0,1))  # two storefronts
t.row('-v',0,0,30.2,15.2,6,4.8,6.3,1.1)  # Florence St side upper windows
t.row('-v',0,0,30.2,15.2,4,0.8,2.8,1.4,mat='glass',doors=(3,))
[t.box(u,7.75,7.55,8.25,1.5,0.45,'wall') for u in range(-14,15,3)]  # castellated parapet merlons, north
[t.box(u,-7.75,7.55,8.25,1.5,0.45,'wall') for u in range(-14,15,3)]
[t.box(15.25,v,7.55,8.25,0.45,1.5,'wall') for v in range(-6,7,3)]
t.box(15.0,-7.4,0,3.6,0.35,0.35,'accent')  # corner round steel column
finish(b,7.4,8.3,evidence='Text+photos: 1912 2-story rusticated concrete-block, 50x99ft, castellated parapet, molded entablature, rock-face block front/side, large storefronts, upper windows with lintels/keystones.',gaps='HELD: queue footprint 32.8x45.5m/1488m2 is ~3x text 50x99ft/460m2 - merged/oversize; historic block modelled at text dims in NE portion, do not publish as sited until rematch.',az=45,held=True,held_reason='Footprint 1488m2 vs nomination 50x99ft (~460m2): merged/oversize polygon, model rooted at text dimensions in NE portion only',mismatch={'type': 'oversize-merged-footprint', 'queueAreaM2': 1488, 'textDimsFt': '50x99', 'textAreaM2': 460})
