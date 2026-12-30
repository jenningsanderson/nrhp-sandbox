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
 {'gersId':'306bfebd-71cb-4b85-bbb6-3c74080fa4f7','version':1,
  'outline':[[-122.6798831,45.5207607],[-122.6798987,45.5207316],[-122.6799771,45.5205855],[-122.6796046,45.5204873],[-122.6792393,45.5203911],[-122.6792115,45.5204429],[-122.6790968,45.5206565],[-122.6795117,45.5207658],[-122.6798346,45.5208509],[-122.6798831,45.5207607]]},
]
footprints.use(FOOTPRINTS, name='Morgan Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='96001003'; AZ=20
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Morgan 1913 8st+mezzanine E-plan light courts,red tapestry brick+cream terra cotta,base 1st/mezz/2nd terra cotta rusticated cols glass,central 2st segmental-arch entrance Washington,Chicago windows 2nd,rusticated 3rd-4th belt,photo N/W/E elevations heavy cornice
b=B(REF,wall=(0.55, 0.36, 0.3),roof=(0.4, 0.37, 0.34),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=28; TOTAL=29.2; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,8,EAVE,spacing=3.8,w=1.05,arch=False,storefront=True,win_h=1.6)
band(b,0,8.0,'trim',0.13)
band(b,12.5,13.4,'trim',0.16)
band(b,26.8,28.1,'trim',0.22)
# Independent review (separate agent, did not sculpt): terra-cotta base lowered to 1st/mezz/2nd (~8m) so brick shaft dominates as photo
finish(b,EAVE,TOTAL,['Morgan 1913 8st+mezzanine E-plan light courts,red tapestry brick+cream terra cotta,base 1st/mezz/2nd terra cotta rusticated cols glass,central 2st segmental-arch entrance Washington,Chicago windows 2nd,rusticated 3rd-4th belt,photo N/W/E elevations heavy cornice','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 20'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
