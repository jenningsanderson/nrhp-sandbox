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
 {'gersId':'74b91205-5c87-4794-a183-c7545b8f63e9','version':2,
  'outline':[[-120.7528022,45.0037359],[-120.7530627,45.0037342],[-120.7530614,45.0036357],[-120.7526562,45.0036383],[-120.7526599,45.0039205],[-120.7528046,45.0039196],[-120.7528022,45.0037359]]},
]
footprints.use(FOOTPRINTS, name='Shaniko Historic District')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003754'; AZ=179
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Shaniko Historic District 19 properties 12.8 acres,wood-frame Western boomtown except brick Columbia Southern Hotel,photo hotel porch/balcony,post office false-front,billiard hall;footprint is one merged block
b=B(REF,wall=(0.8, 0.74, 0.64),roof=(0.4, 0.36, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.8; TOTAL=7.6; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.6,w=1.05,arch=False,storefront=True,win_h=1.5)
porch_front(b,FRONT,0.9,2.2,3.2,8)
crests(b,FRONT,7.3,6)
# Independent review (separate agent, did not sculpt): held confirmed: district merged block, not one building; false-front crests kept on held model
finish(b,EAVE,TOTAL,['Shaniko Historic District 19 properties 12.8 acres,wood-frame Western boomtown except brick Columbia Southern Hotel,photo hotel porch/balcony,post office false-front,billiard hall;footprint is one merged block','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 179'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: district merged block'],materials=None,held=True,held_reason='HELD historic district:19 properties; footprint 583m2 is a merged block,not a single NRHP building',mismatch='district merged block',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
