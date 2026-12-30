#!/usr/bin/env python3
"""MANUAL bespoke model 92000132 - Text+photos: 1901 2-story native sandstone 22x40ft Richardsonian Romanesque, west arched plate windows/door st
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
 {'gersId':'47a389af-971e-4e46-bc2b-f16fb0643068','version':2,
  'outline':[[-117.2400123,43.9815066],[-117.2400132,43.981441],[-117.2396185,43.9814381],[-117.2396176,43.9815037],[-117.2400123,43.9815066]]},
]
footprints.use(FOOTPRINTS, name='First Bank of Vale')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('92000132',wall=(0.72, 0.62, 0.5),roof=(0.55, 0.54, 0.5),trim=(0.85, 0.8, 0.68),accent=(0.55, 0.32, 0.24))

t=T(b,0,0,-1)
t.walls(-9.7,0,12.2,7.3,7.0,0,'wall')  # 1901 sandstone bank 22x40ft, west front
t.slab(-9.7,0,12.6,7.7,7.35,'roof')
t.walls(6.1,0,18.3,7.3,4.6,0,'stone')  # 1980 cinderblock rear addition 22x60ft, plainer/lower
t.slab(6.1,0,18.7,7.7,4.85,'roof')
t.row('-u',-9.7,0,12.2,7.3,3,0.3,3.4,1.7,arch=True,doors=(2,))  # 2 arched plate windows + arched door, stained lunettes
t.row('-u',-9.7,0,12.2,7.3,2,4.5,6.5,1.2,arch=True)  # upper transomed sash, Romanesque arches
t.row('-v',-9.7,0,12.2,7.3,3,4.5,6.3,1.0); t.row('+v',-9.7,0,12.2,7.3,3,4.5,6.3,1.0)
[t.box(u,0,7.35,8.3,0.65,0.65,'brick') for u in (-14,-11,-8,-5.5)]  # 4 brick chimneys
t.box(-15.9,0,7.35,8.0,0.5,3.2,'trim')  # offset sandstone cap toward centre
finish(b,7.0,7.8,evidence='Text+photos: 1901 2-story native sandstone 22x40ft Richardsonian Romanesque, west arched plate windows/door stained lunettes, upper sash granite lintels, 4 chimneys; rear 1980 cinderblock 22x60ft addition in footprint, modelled lower/plainer.',gaps='North side obscured by neighbour; rear addition labelled non-historic in evidence.',az=125)
