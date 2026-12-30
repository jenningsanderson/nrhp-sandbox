#!/usr/bin/env python3
"""MANUAL bespoke model 89000049 - Text+photos: 2.5-story Queen Anne/Colonial weatherboard, basalt foundation, cross-axial pedimented gables, sou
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
 {'gersId':'34dec750-5e80-4a46-89b3-27c4016855c1','version':1,
  'outline':[[-120.8497196,44.3014843],[-120.8499084,44.3014847],[-120.849909,44.30129],[-120.8497203,44.3012897],[-120.8497196,44.3014843]]},
]
footprints.use(FOOTPRINTS, name='Elliott, Marion Reed, House')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('89000049',wall=(0.78, 0.72, 0.62),roof=(0.25, 0.22, 0.2),trim=(0.88, 0.86, 0.8),accent=(0.35, 0.45, 0.35))

b.walls(6.6)
band(b,0,0.9,'stone')
panels(b,0,3,1.1,2.9,1.0,arch=False,doors=())
panels(b,0,3,4.1,5.9,1.0,arch=False,doors=())
panels(b,1,4,1.1,2.9,1.0,arch=False,doors=())
panels(b,1,4,4.1,5.9,1.0,arch=False,doors=())
panels(b,3,4,4.1,5.9,1.0,arch=False,doors=())
bay(b,3.5,-11.2,-90)  # south projecting parlor pavilion, 2-story polygonal bay
b.porch(2,width_frac=0.75,h=3.3,depth=2.1)  # wrap veranda, rounded corner simplified
panels(b,2,4,1.1,3.0,1.0,doors=(1,)); panels(b,2,4,4.1,5.9,1.0)
b.chimney(-3,3,10.4)  # dormer removed iter3
b.gable_roof(6.6,9.8,axis=[1,0])
finish(b,6.6,9.8,evidence='Text+photos: 2.5-story Queen Anne/Colonial weatherboard, basalt foundation, cross-axial pedimented gables, south pavilion polygonal bay + wrap veranda Tuscan, tall narrow windows.',gaps='NRHP point 12m from footprint; footprint dims plausible for house, publishable with note.',az=-45)
