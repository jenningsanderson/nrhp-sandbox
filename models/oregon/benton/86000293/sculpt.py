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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'83e15a4a-46d5-4e35-9985-e23a1f656c3f','version':2,
  'outline':[[-123.2604389,44.5632331],[-123.2604031,44.5633038],[-123.2607784,44.5634002],[-123.2608142,44.5633294],[-123.2604389,44.5632331]]},
]
footprints.use(FOOTPRINTS, name='Kline, Lewis G., Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='86000293'; AZ=100
# Kline, Lewis G., Building, Corvallis — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st brick/pressed-metal commercial 100ft long, main facade 3 bays prism transom row display windows metal pilasters, intermediate cornice brackets paterae, 2nd recessed panels, metal entablature bracketed cornice, south 5 windows; photos Madison/2nd corner
b=B(REF,wall=(0.66, 0.56, 0.48),roof=(0.38, 0.36, 0.34),trim=(0.88, 0.82, 0.72),accent=(0.25, 0.3, 0.28))
EAVE=8.6; TOTAL=9.5; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,4,0.6,3.9,w=1.5,arch=False,door_at=2)  # edge 0 L=8.3m floor0
panels(b,0,4,5.4,7.7,w=0.95,arch=False,door_at=None)  # edge 0 L=8.3m floor1
panels(b,1,15,0.6,3.9,w=1.5,arch=False,door_at=None)  # edge 1 L=31.6m floor0
panels(b,1,15,5.4,7.7,w=0.95,arch=False,door_at=None)  # edge 1 L=31.6m floor1
panels(b,2,4,0.6,3.9,w=1.5,arch=False,door_at=None)  # edge 2 L=8.3m floor0
panels(b,2,4,5.4,7.7,w=0.95,arch=False,door_at=None)  # edge 2 L=8.3m floor1
panels(b,3,15,0.6,3.9,w=1.5,arch=False,door_at=None)  # edge 3 L=31.6m floor0
panels(b,3,15,5.4,7.7,w=0.95,arch=False,door_at=None)  # edge 3 L=31.6m floor1
band(b,4.25,4.7,'trim',0.2); band(b,8.15,8.95,'trim',0.34)
b.porch(FRONT,width_frac=0.85,h=4.1,depth=1.5)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 2st brick/pressed-metal commercial 100ft long, main facade 3 bays prism transom row display windows metal pilasters, intermediate cornice brackets paterae, 2nd recessed panels, metal entablature bracketed cornice, south 5 windows; photos Madison/2nd corner', 'Queue footprint 265m2 height None floors 2 score 98.4 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
