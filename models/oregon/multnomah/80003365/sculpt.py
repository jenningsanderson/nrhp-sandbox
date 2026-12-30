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
 {'gersId':'295f98db-0158-4fd0-a974-73f370c183ce','version':1,
  'outline':[[-122.6763203,45.517172],[-122.6766718,45.5172672],[-122.6767434,45.5171374],[-122.6763918,45.5170422],[-122.6763203,45.517172]]},
]
footprints.use(FOOTPRINTS, name='Gilbert Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='80003365'; AZ=111
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 4st Romanesque Revival light yellow brick 1893,arched recessed openings S+E uninterrupted to 4th,beveled brick archivolts,hipped attic ends metal/copper roof,storefront awnings,photo E+S elevations fire escape
b=B(REF,wall=(0.76, 0.64, 0.46),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=13.2; TOTAL=15.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,4,EAVE,spacing=3.2,w=1.05,arch=True,storefront=True,win_h=1.9)
band(b,12.7,13.3,'trim',0.14)
awning_front(b,FRONT,3.5,0.96,2.1)
# Independent review (separate agent, did not sculpt): deeper storefront awning and stronger cornice band
band(b,13.25,13.75,'trim',0.2)
finish(b,EAVE,TOTAL,['4st Romanesque Revival light yellow brick 1893,arched recessed openings S+E uninterrupted to 4th,beveled brick archivolts,hipped attic ends metal/copper roof,storefront awnings,photo E+S elevations fire escape','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 111'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
