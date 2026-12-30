# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'552f881f-d88c-4229-bdc6-545a0542b73e','version':1,
  'outline':[[-122.8189079,45.6413043],[-122.8187204,45.6413593],[-122.8187886,45.6414739],[-122.8189762,45.6414189],[-122.8189079,45.6413043]]},
]
footprints.use(FOOTPRINTS, name='Bybee-Howell House')
from _t10_helpers import *
from _oregon_finish import finish
REF='74001716'; AZ=157
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 1856 Classic Revival 2st white clapboard,low gable,2 brick chimneys,SE facade photo:5-bay front,side 1st porch/balcony with railing,6/6 sash,pedimented gable ends
b=B(REF,wall=(0.93, 0.92, 0.88),roof=(0.3, 0.3, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.4; TOTAL=8.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.55,1.8,3.0,4)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): added upper balcony/railing over porch and belt cornice; chimneys already 2
balconies_front(b,FRONT,2,EAVE,1)
band(b,6.15,6.5,'trim',0.14)
finish(b,EAVE,TOTAL,['1856 Classic Revival 2st white clapboard,low gable,2 brick chimneys,SE facade photo:5-bay front,side 1st porch/balcony with railing,6/6 sash,pedimented gable ends','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 157'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
