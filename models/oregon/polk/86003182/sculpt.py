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
 {'gersId':'4c1f039d-c6c3-4620-957e-0ab00556600a','version':2,
  'outline':[[-123.1849784,44.8510741],[-123.1849785,44.8509838],[-123.1848096,44.8509836],[-123.1848098,44.8508819],[-123.1847186,44.8508818],[-123.1847182,44.8510739],[-123.1849784,44.8510741]]},
]
footprints.use(FOOTPRINTS, name='Independence National Bank')
from _t10_helpers import *
from _oregon_finish import finish
REF='86003182'; AZ=0
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Independence National Bank 1891 High Victorian Italianate 2st 23x100ft stucco brick,diagonal NE corner entrance pyramidal tower pressed-tin diamond,flat roof decorated parapet N/E,segmental-arch entry Ionic cols balcony round window BANK frieze,photo NE corner
b=B(REF,wall=(0.84, 0.78, 0.66),roof=(0.42, 0.38, 0.34),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=8.2; TOTAL=13.5; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.05,arch=True,storefront=True,win_h=1.9)
tower_corner(b,FRONT,-1,3.5,10.0,4.6)
band(b,7.5,8.25,'trim',0.18)
# Independent review (separate agent, did not sculpt): tower cap steeper/taller per diagonal corner photo, parapet band strengthened
band(b,8.2,8.75,'trim',0.2)
finish(b,EAVE,TOTAL,['Independence National Bank 1891 High Victorian Italianate 2st 23x100ft stucco brick,diagonal NE corner entrance pyramidal tower pressed-tin diamond,flat roof decorated parapet N/E,segmental-arch entry Ionic cols balcony round window BANK frieze,photo NE corner','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
