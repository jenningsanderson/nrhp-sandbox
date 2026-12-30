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
 {'gersId':'b85f8f75-e734-4dbf-9969-618c0a74da98','version':1,
  'outline':[[-122.6930951,45.5255368],[-122.6932457,45.5255343],[-122.6932375,45.5252949],[-122.6928875,45.5253007],[-122.6928957,45.5255408],[-122.6930489,45.5255383],[-122.6930432,45.5253695],[-122.6930893,45.5253687],[-122.6930951,45.5255368]]},
]
footprints.use(FOOTPRINTS, name='Eugene Apartments')
from _t10_helpers import *
from _oregon_finish import finish
REF='94001023'; AZ=359
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Eugene Apartments 1930 Spanish Revival cement stucco,3-4st U/court,mission parapet crests,arched loggia entry,balconies,photo N facade + court arched bays entry Moorish arches
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.42, 0.36, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=11.5; TOTAL=12.4; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,4,EAVE,spacing=3.2,w=1.05,arch=True,storefront=False,win_h=1.5)
crests(b,FRONT,12.1,5)
balconies_front(b,FRONT,4,EAVE,2)
band(b,10.8,11.55,'trim',0.15)
# Independent review (separate agent, did not sculpt): mission crests enlarged, balconies reduced count to photo rhythm
finish(b,EAVE,TOTAL,['Eugene Apartments 1930 Spanish Revival cement stucco,3-4st U/court,mission parapet crests,arched loggia entry,balconies,photo N facade + court arched bays entry Moorish arches','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 359'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
