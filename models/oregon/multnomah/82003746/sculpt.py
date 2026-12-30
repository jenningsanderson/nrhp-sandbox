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
 {'gersId':'9385250b-041c-4071-82be-884e94b2021a','version':1,
  'outline':[[-122.6738626,45.5195675],[-122.6742045,45.5196578],[-122.6742769,45.5195232],[-122.673935,45.5194329],[-122.6739289,45.5194441],[-122.673869,45.5195555],[-122.6738626,45.5195675]]},
]
footprints.use(FOOTPRINTS, name='Waldo Block')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003746'; AZ=21
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Waldo Block 1886 3st 95x100ft brick cast-iron,storefronts+upper entry Washington St,arched upper windows,bracketed cornice,photo historic Washington St SE corner (building at right,arched bays)
b=B(REF,wall=(0.6, 0.44, 0.36),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13.8; TOTAL=14.7; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=True,storefront=True,win_h=1.9)
band(b,4.4,4.9,'trim',0.16)
band(b,13.0,13.9,'trim',0.2)
# Independent review (separate agent, did not sculpt): bracketed cornice strengthened
band(b,13.85,14.45,'trim',0.24)
finish(b,EAVE,TOTAL,['Waldo Block 1886 3st 95x100ft brick cast-iron,storefronts+upper entry Washington St,arched upper windows,bracketed cornice,photo historic Washington St SE corner (building at right,arched bays)','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 21'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
