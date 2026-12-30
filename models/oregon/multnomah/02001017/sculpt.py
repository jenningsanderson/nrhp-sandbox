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
 {'gersId':'aa8822ad-b2cb-4421-b828-ab663fbc7198','version':1,
  'outline':[[-122.6602066,45.5557424],[-122.660207,45.5557904],[-122.6602812,45.5557901],[-122.6602812,45.5557882],[-122.6603244,45.555788],[-122.6603243,45.5557763],[-122.6603349,45.5557762],[-122.6603346,45.5557402],[-122.6603458,45.5557401],[-122.6603453,45.5556967],[-122.6603304,45.5556967],[-122.6603299,45.5556505],[-122.6602022,45.5556511],[-122.660203,45.5557424],[-122.6602066,45.5557424]]},
]
footprints.use(FOOTPRINTS, name='Armstrong, Alfred J. and Georgia A., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='02001017'; AZ=180
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 1.5st Queen Anne 1894-95 parged brick foundation,drop+cut-shingle siding,square SE corner tower,hipped roof projecting gables,S face,photo wraparound porch tower pyramidal cap
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.32, 0.3, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.6; TOTAL=8.6; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,1,3.4,8.2,3.2)
porch_front(b,FRONT,0.95,2.2,3.0,6)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL-0.6)
# Independent review (separate agent, did not sculpt): taller SE tower with steeper pyramidal cap, wider wraparound porch
finish(b,EAVE,TOTAL,['1.5st Queen Anne 1894-95 parged brick foundation,drop+cut-shingle siding,square SE corner tower,hipped roof projecting gables,S face,photo wraparound porch tower pyramidal cap','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
