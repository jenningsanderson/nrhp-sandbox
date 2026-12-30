#!/usr/bin/env python3
"""MANUAL bespoke model 89000059 - Text+photos: 9-story, buff terra-cotta 2-story arched base, orange-brown brick shaft, corner paired + inner tr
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
 {'gersId':'089db15e-763f-4b5a-b3e7-745321ee237f','version':1,
  'outline':[[-122.6785819,45.5202125],[-122.67896,45.520313],[-122.6791031,45.5200487],[-122.6787609,45.5199578],[-122.678725,45.5199482],[-122.6785819,45.5202125]]},
]
footprints.use(FOOTPRINTS, name='Electric Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('89000059',wall=(0.62, 0.42, 0.3),roof=(0.25, 0.22, 0.2),trim=(0.85, 0.78, 0.65),accent=(0.42, 0.26, 0.2))

b.walls(31.5)
band(b,6.7,7.2,'trim')
band(b,30.6,31.6,'trim')
panels(b,0,5,1.0,6.2,2.0,arch=True,doors=())
panels(b,1,5,1.0,6.2,2.0,arch=True,doors=())
panels(b,2,5,1.0,6.2,2.0,arch=True,doors=())
panels(b,3,5,1.0,6.2,2.0,arch=True,doors=())
panels(b,4,5,1.0,6.2,2.0,arch=True,doors=())
panels(b,0,5,8.6,11.0,1.5,arch=False,doors=())
panels(b,0,5,12.0,14.4,1.5,arch=False,doors=())
panels(b,0,5,15.399999999999999,17.8,1.5,arch=False,doors=())
panels(b,0,5,18.799999999999997,21.2,1.5,arch=False,doors=())
panels(b,0,5,22.2,24.6,1.5,arch=False,doors=())
panels(b,0,5,25.6,28.0,1.5,arch=False,doors=())
panels(b,1,5,8.6,11.0,1.5,arch=False,doors=())
panels(b,1,5,12.0,14.4,1.5,arch=False,doors=())
panels(b,1,5,15.399999999999999,17.8,1.5,arch=False,doors=())
panels(b,1,5,18.799999999999997,21.2,1.5,arch=False,doors=())
panels(b,1,5,22.2,24.6,1.5,arch=False,doors=())
panels(b,1,5,25.6,28.0,1.5,arch=False,doors=())
panels(b,2,5,8.6,11.0,1.5,arch=False,doors=())
panels(b,2,5,12.0,14.4,1.5,arch=False,doors=())
panels(b,2,5,15.399999999999999,17.8,1.5,arch=False,doors=())
panels(b,2,5,18.799999999999997,21.2,1.5,arch=False,doors=())
panels(b,2,5,22.2,24.6,1.5,arch=False,doors=())
panels(b,2,5,25.6,28.0,1.5,arch=False,doors=())
panels(b,3,5,8.6,11.0,1.5,arch=False,doors=())
panels(b,3,5,12.0,14.4,1.5,arch=False,doors=())
panels(b,3,5,15.399999999999999,17.8,1.5,arch=False,doors=())
panels(b,3,5,18.799999999999997,21.2,1.5,arch=False,doors=())
panels(b,3,5,22.2,24.6,1.5,arch=False,doors=())
panels(b,3,5,25.6,28.0,1.5,arch=False,doors=())
panels(b,4,5,8.6,11.0,1.5,arch=False,doors=())
panels(b,4,5,12.0,14.4,1.5,arch=False,doors=())
panels(b,4,5,15.399999999999999,17.8,1.5,arch=False,doors=())
panels(b,4,5,18.799999999999997,21.2,1.5,arch=False,doors=())
panels(b,4,5,22.2,24.6,1.5,arch=False,doors=())
panels(b,4,5,25.6,28.0,1.5,arch=False,doors=())
b.walls(6.7,0,'trim',b._offset(0.16))  # buff rusticated terra-cotta base, 2 stories
b.box('accent',8,-14,3.2,3.55,7.0,1.8)  # marquee over Alder entrance
[b.box('accent',-12+i*0,12,4.5+i*3.4,4.65+i*3.4,4.2,0.9) for i in range(7)]  # fire-escape landings, centre bay
b.flat_roof(31.5)
finish(b,31.5,33.0,evidence='Text+photos: 9-story, buff terra-cotta 2-story arched base, orange-brown brick shaft, corner paired + inner triple windows, cartouches, wide dentilled cornice, fire escapes, marquee.',gaps='Cartouche ornament simplified to cornice band.',az=-35)
