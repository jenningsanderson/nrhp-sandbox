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
 {'gersId':'30269477-96b5-47af-b67f-535b07362ffd','version':2,
  'outline':[[-123.1036806,44.0448573],[-123.1036798,44.0449257],[-123.1037486,44.0449259],[-123.1037494,44.0448575],[-123.1036806,44.0448573]]},
]
footprints.use(FOOTPRINTS, name="Lane County Clerk's Building")
from _t10_helpers import *
from _oregon_finish import finish
REF='83004174'; AZ=270
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Lane County Clerk 1853 Classic Revival 1st 16x20ft prostyle pedimented cornice return,white clapboard,front porch 4 square cols,W face,2 windows side,photo SW front+south side
b=B(REF,wall=(0.93, 0.92, 0.88),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.4; TOTAL=4.9; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.8,w=0.85,arch=False,storefront=False,win_h=1.3)
porch_front(b,FRONT,0.98,1.7,3.25,4)
pediment_front(b,FRONT,3.4,4.85,0.98,1.7)
# Independent review (separate agent, did not sculpt): porch pediment/columns kept, window size reduced toward 16x20ft photo scale
finish(b,EAVE,TOTAL,['Lane County Clerk 1853 Classic Revival 1st 16x20ft prostyle pedimented cornice return,white clapboard,front porch 4 square cols,W face,2 windows side,photo SW front+south side','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
