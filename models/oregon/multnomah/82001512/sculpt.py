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
 {'gersId':'a022c18e-1f3a-4ad6-88e7-46f7e0ca1038','version':1,
  'outline':[[-122.6741396,45.5197783],[-122.6737977,45.519688],[-122.673726,45.5198213],[-122.6740679,45.5199116],[-122.6741396,45.5197783]]},
]
footprints.use(FOOTPRINTS, name='Grand Stable Building and Adjacent Commercial Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='82001512'; AZ=21
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Grand Stable 1886-87 High Victorian Italianate 4st brick cast-iron,7-bay E facade symmetrical wide central bay,string courses bracketed cornice parapet central pediment,arched windows,adjacent commercial building included,photo facade horses + 1982
b=B(REF,wall=(0.62, 0.46, 0.38),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=15.8; TOTAL=16.8; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,4,EAVE,spacing=3.4,w=1.05,arch=True,storefront=True,win_h=2.0)
pediment_front(b,FRONT,15.8,17.4,0.3,0.5)
band(b,4.6,5.1,'trim',0.16)
band(b,14.9,15.85,'trim',0.2)
# Independent review (separate agent, did not sculpt): held confirmed: adjacent commercial building merged in footprint; central pediment kept
finish(b,EAVE,TOTAL,['Grand Stable 1886-87 High Victorian Italianate 4st brick cast-iron,7-bay E facade symmetrical wide central bay,string courses bracketed cornice parapet central pediment,arched windows,adjacent commercial building included,photo facade horses + 1982','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 21'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: two buildings merged'],materials=None,held=True,held_reason='HELD listing is Grand Stable + Adjacent Commercial Building (two buildings);footprint single merged rectangle 452m2 cannot separate facades/heights',mismatch='two buildings merged',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
