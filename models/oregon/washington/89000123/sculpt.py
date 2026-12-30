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
 {'gersId':'f14e7478-e4c6-4891-ae54-8aaae54dad89','version':2,
  'outline':[[-122.851605,45.4909511],[-122.8515802,45.4909489],[-122.8515818,45.49094],[-122.8513764,45.4909218],[-122.8513573,45.4910283],[-122.8514043,45.4910325],[-122.8514063,45.4910215],[-122.8515583,45.491035],[-122.8515597,45.491027],[-122.8515908,45.4910298],[-122.851605,45.4909511]]},
]
footprints.use(FOOTPRINTS, name='Blanton, M. E., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='89000123'; AZ=277
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Blanton House 1912 Craftsman 2.5st weatherboard,rectangular+1st rear gable wing,gable roof boxed eaves dormers N/S,kingpin trusses gable/dormers,brick endwall+ridge chimneys,W front porch,photo N/W+S elevations
b=B(REF,wall=(0.62, 0.66, 0.6),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.2; TOTAL=9.0; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.75,2.3,3.2,4)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): porch widened, dormers 1->2, taller end chimney
finish(b,EAVE,TOTAL,['Blanton House 1912 Craftsman 2.5st weatherboard,rectangular+1st rear gable wing,gable roof boxed eaves dormers N/S,kingpin trusses gable/dormers,brick endwall+ridge chimneys,W front porch,photo N/W+S elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 277'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
