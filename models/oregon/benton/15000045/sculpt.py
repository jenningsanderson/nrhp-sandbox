#!/usr/bin/env python3
"""MANUAL bespoke model 15000045 - Scanned nomination text read as page images + embedded photos: c.1857 one-story wing + c.1866 1.5-story uprigh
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
 {'gersId':'170b9be5-5823-47fa-ab24-f3bed91b13f7','version':2,
  'outline':[[-123.2589249,44.5700568],[-123.2588215,44.5700344],[-123.2587825,44.5701257],[-123.258886,44.5701481],[-123.2589249,44.5700568]]},
]
footprints.use(FOOTPRINTS, name='Gorman, Hannah and Eliza, House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('15000045',wall=(0.88, 0.86, 0.8),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.8, 0.68),accent=(0.55, 0.32, 0.24))

t=T(b,0,0,-17)
t.walls(-1.8,0,7.6,5.2,3.0,0,'wall'); t.gable(-1.8,0,7.6,5.2,3.0,5.0,axis='u')  # 1857 one-story wing, side gable N-S ridge approx
t.walls(3.4,0,4.6,6.4,5.2,0,'wall'); t.gable(3.4,0,4.6,6.4,5.2,7.6,axis='v')  # c.1866 1.5-story upright, steep front gable west
t.row('-u',3.4,0,4.6,6.4,2,0.3,2.7,1.0,doors=(0,))  # west front door + paired sash
t.row('-u',3.4,0,4.6,6.4,1,3.6,5.0,0.9)  # upper sash / former balcony door
t.row('-v',-1.8,0,7.6,5.2,3,0.9,2.6,0.95); t.row('+v',-1.8,0,7.6,5.2,2,0.9,2.6,0.95)
t.box(0.8,0,4.2,8.0,1.0,1.0,'accent')  # large internal brick chimney at wing/upright junction
t.slab(-5.2,0,2.2,5.0,2.7,'roof')  # west porch roof integrated in gable slope
finish(b,5.2,7.4,evidence='Scanned nomination text read as page images + embedded photos: c.1857 one-story wing + c.1866 1.5-story upright Gothic Revival upright-and-wing, weatherboard/shiplap, steep upright gable, brick chimney, west porches.',gaps='Boarded windows modelled glazed; garage non-contributing omitted.',az=125)
