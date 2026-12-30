#!/usr/bin/env python3
"""MANUAL bespoke model 76001584 - Text+photos: 1948 12-story glass/aluminum slab, green-tinted glass, anodized spandrels, expressed frame, groun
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
 {'gersId':'10573b93-5485-4593-89ff-0dfad9d2a7d1','version':1,
  'outline':[[-122.6782165,45.5208741],[-122.678355,45.520622],[-122.6782277,45.5205877],[-122.6779973,45.5205255],[-122.6777135,45.5210423],[-122.6779438,45.5211044],[-122.6780712,45.5211387],[-122.6781299,45.5210318],[-122.6782165,45.5208741]]},
]
footprints.use(FOOTPRINTS, name='Equitable Building')
from _oregon_helpers import T, panels, band
from _oregon_finish import finish

def dormer(b,x,y,h,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,1.7,1.5,h+1.5,h-0.7,'wall'); t.gable(0,0,1.7,1.5,h+1.5,h+2.5,axis='v')
    t.row('+v',0,0,1.7,1.5,1,h+0.1,h+1.25,0.85)
def bay(b,x,y,yaw_deg):
    t=T(b,x,y,yaw_deg); t.walls(0,0,3.4,1.7,6.1,0,'wall'); t.hip(0,0,3.4,1.7,6.1,7.0)
    t.row('+v',0,0,3.4,1.7,3,1.15,2.95,0.85); t.row('+v',0,0,3.4,1.7,3,4.15,5.85,0.85)

b=B('76001584',wall=(0.32, 0.45, 0.42),roof=(0.55, 0.54, 0.5),trim=(0.72, 0.74, 0.72),accent=(0.3, 0.42, 0.48))

b.walls(47.0)
band(b,3.9,4.35,'trim')
band(b,7.449999999999999,7.8999999999999995,'trim')
band(b,11.0,11.45,'trim')
band(b,14.549999999999999,14.999999999999998,'trim')
band(b,18.099999999999998,18.549999999999997,'trim')
band(b,21.65,22.1,'trim')
band(b,25.199999999999996,25.65,'trim')
band(b,28.749999999999996,29.199999999999996,'trim')
band(b,32.3,32.75,'trim')
band(b,35.85,36.3,'trim')
band(b,39.4,39.85,'trim')
band(b,42.949999999999996,43.4,'trim')
panels(b,3,18,4.5,7.0,1.9,arch=False,doors=())
panels(b,3,18,8.05,10.55,1.9,arch=False,doors=())
panels(b,3,18,11.6,14.1,1.9,arch=False,doors=())
panels(b,3,18,15.149999999999999,17.65,1.9,arch=False,doors=())
panels(b,3,18,18.7,21.2,1.9,arch=False,doors=())
panels(b,3,18,22.25,24.75,1.9,arch=False,doors=())
panels(b,3,18,25.799999999999997,28.299999999999997,1.9,arch=False,doors=())
panels(b,3,18,29.349999999999998,31.849999999999998,1.9,arch=False,doors=())
panels(b,3,18,32.9,35.4,1.9,arch=False,doors=())
panels(b,3,18,36.45,38.95,1.9,arch=False,doors=())
panels(b,3,18,40.0,42.5,1.9,arch=False,doors=())
panels(b,0,8,4.5,7.0,1.8,arch=False,doors=())
panels(b,0,8,8.05,10.55,1.8,arch=False,doors=())
panels(b,0,8,11.6,14.1,1.8,arch=False,doors=())
panels(b,0,8,15.149999999999999,17.65,1.8,arch=False,doors=())
panels(b,0,8,18.7,21.2,1.8,arch=False,doors=())
panels(b,0,8,22.25,24.75,1.8,arch=False,doors=())
panels(b,0,8,25.799999999999997,28.299999999999997,1.8,arch=False,doors=())
panels(b,0,8,29.349999999999998,31.849999999999998,1.8,arch=False,doors=())
panels(b,0,8,32.9,35.4,1.8,arch=False,doors=())
panels(b,0,8,36.45,38.95,1.8,arch=False,doors=())
panels(b,0,8,40.0,42.5,1.8,arch=False,doors=())
panels(b,7,5,4.5,7.0,1.8,arch=False,doors=())
panels(b,7,5,8.05,10.55,1.8,arch=False,doors=())
panels(b,7,5,11.6,14.1,1.8,arch=False,doors=())
panels(b,7,5,15.149999999999999,17.65,1.8,arch=False,doors=())
panels(b,7,5,18.7,21.2,1.8,arch=False,doors=())
panels(b,7,5,22.25,24.75,1.8,arch=False,doors=())
panels(b,7,5,25.799999999999997,28.299999999999997,1.8,arch=False,doors=())
panels(b,7,5,29.349999999999998,31.849999999999998,1.8,arch=False,doors=())
panels(b,7,5,32.9,35.4,1.8,arch=False,doors=())
panels(b,7,5,36.45,38.95,1.8,arch=False,doors=())
panels(b,7,5,40.0,42.5,1.8,arch=False,doors=())
panels(b,4,5,4.5,7.0,1.8,arch=False,doors=())
panels(b,4,5,8.05,10.55,1.8,arch=False,doors=())
panels(b,4,5,11.6,14.1,1.8,arch=False,doors=())
panels(b,4,5,15.149999999999999,17.65,1.8,arch=False,doors=())
panels(b,4,5,18.7,21.2,1.8,arch=False,doors=())
panels(b,4,5,22.25,24.75,1.8,arch=False,doors=())
panels(b,4,5,25.799999999999997,28.299999999999997,1.8,arch=False,doors=())
panels(b,4,5,29.349999999999998,31.849999999999998,1.8,arch=False,doors=())
panels(b,4,5,32.9,35.4,1.8,arch=False,doors=())
panels(b,4,5,36.45,38.95,1.8,arch=False,doors=())
panels(b,4,5,40.0,42.5,1.8,arch=False,doors=())
b.walls(3.9,0,'glass',b._offset(-0.7))  # ground floor set back behind piloti (approx inset)
# piloti expressed by inset ground floor
b.box('accent',0,-14,3.4,3.75,16.0,2.2)  # marquee on 6th Ave (approx position)
t=T(b,0,0,-21); t.box(0,0,47.0,49.6,14.0,9.0,'trim')  # penthouse aligned to slab
b.flat_roof(47.0)
finish(b,47.0,50.0,evidence='Text+photos: 1948 12-story glass/aluminum slab, green-tinted glass, anodized spandrels, expressed frame, ground set back on piloti, marquee, flat roof.',gaps='Queue 14 floors/59m vs text 12 stories; modelled 12 stories + penthouse, discrepancy noted.',az=-35,height_note='Overture 14 floors/59m conflicts with 12-story nomination; modelled from text/photos')
