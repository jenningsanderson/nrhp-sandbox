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
 {'gersId':'98b90bdf-6dff-424c-bd1f-290b08f0bc2c','version':2,
  'outline':[[-124.0666134,44.7605096],[-124.0667367,44.7605978],[-124.0668212,44.7605383],[-124.0666674,44.7604282],[-124.0666341,44.7604517],[-124.0666646,44.7604736],[-124.0666134,44.7605096]]},
]
footprints.use(FOOTPRINTS, name='Look-Out on Cape Foulweather, The')
from _t10_helpers import *
from _oregon_finish import finish
REF='14001159'; AZ=45
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Look-Out Cape Foulweather 1937 Minimal Traditional front-gabled bi-level 2 concrete volumes stepped rear,metal-shingle gable roofs eave-less,center entrance off-center gabled bay stone chimney front,embedded photos white walls red metal roof grey gable
b=B(REF,wall=(0.92, 0.91, 0.88),roof=(0.58, 0.3, 0.28),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.6; TOTAL=6.8; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=4.0,w=0.9,arch=False,storefront=False,win_h=1.5)
bay_front(b,FRONT,1,EAVE,0.68,2.7)
chimneys(b,1,TOTAL+0.4,mat='stone')
# Independent review (separate agent, did not sculpt): windows reduced, gabled bay narrowed, stone chimney taller per embedded photos
finish(b,EAVE,TOTAL,['Look-Out Cape Foulweather 1937 Minimal Traditional front-gabled bi-level 2 concrete volumes stepped rear,metal-shingle gable roofs eave-less,center entrance off-center gabled bay stone chimney front,embedded photos white walls red metal roof grey gable','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 45'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
