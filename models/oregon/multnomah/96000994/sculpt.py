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
 {'gersId':'7b4c99c8-71b9-401a-aab8-2f07d8efa272','version':1,
  'outline':[[-122.6774162,45.5188432],[-122.6770442,45.5187443],[-122.6769742,45.5188736],[-122.6769054,45.5190005],[-122.6772774,45.5190994],[-122.6774162,45.5188432]]},
]
footprints.use(FOOTPRINTS, name='Kress Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='96000994'; AZ=201
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# 5st steel-frame cream glazed terra cotta 1928 flat roof,rectangular,1st storefronts recessed entrances plate glass multi-light transoms wood cornice,W 3 entrances+Morrison several,photo SW corner + cornice KRESS
b=B(REF,wall=(0.88, 0.83, 0.72),roof=(0.45, 0.42, 0.38),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=19; TOTAL=20; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,5,EAVE,spacing=3.4,w=1.05,arch=False,storefront=True,win_h=1.7)
band(b,4.4,5.0,'trim',0.16)
band(b,18.2,19.1,'trim',0.2)
# Independent review (separate agent, did not sculpt): stronger terra-cotta cornice band
band(b,19.0,19.7,'trim',0.24)
crests(b,FRONT,19.6,5)
finish(b,EAVE,TOTAL,['5st steel-frame cream glazed terra cotta 1928 flat roof,rectangular,1st storefronts recessed entrances plate glass multi-light transoms wood cornice,W 3 entrances+Morrison several,photo SW corner + cornice KRESS','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 201'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
