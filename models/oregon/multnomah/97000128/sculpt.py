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
 {'gersId':'cf7ba33c-19fd-4df8-9d6c-1acae56eaf44','version':1,
  'outline':[[-122.690561,45.5281381],[-122.6909012,45.5281344],[-122.6908955,45.5278837],[-122.6905542,45.5278875],[-122.6905566,45.5279916],[-122.6907815,45.5279891],[-122.6907824,45.5280298],[-122.6905586,45.5280323],[-122.690561,45.5281381]]},
]
footprints.use(FOOTPRINTS, name='Olympic Apartment Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='97000128'; AZ=89
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Olympic Apartments Spanish Colonial Revival 3st U-shaped RC,primary 19th Ave symmetrical legs 42ft courtyard entry,heavy Spanish applique mission parapet crests tile insets,photo E+S facades fire escapes
b=B(REF,wall=(0.86, 0.8, 0.68),roof=(0.45, 0.38, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=10.8; TOTAL=11.7; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
crests(b,FRONT,11.45,4)
band(b,10.1,10.85,'trim',0.15)
# Independent review (separate agent, did not sculpt): mission parapet crests raised/enlarged per E facade
band(b,10.8,11.35,'trim',0.2)
finish(b,EAVE,TOTAL,['Olympic Apartments Spanish Colonial Revival 3st U-shaped RC,primary 19th Ave symmetrical legs 42ft courtyard entry,heavy Spanish applique mission parapet crests tile insets,photo E+S facades fire escapes','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 89'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
