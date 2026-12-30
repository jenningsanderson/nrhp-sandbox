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
 {'gersId':'3f814b43-1afb-4fa8-bd59-7b9730c7d00e','version':2,
  'outline':[[-123.2403191,44.6316922],[-123.2404583,44.6317062],[-123.2404927,44.631533],[-123.2403535,44.631519],[-123.2403191,44.6316922]]},
]
footprints.use(FOOTPRINTS, name='Lewisburg Hall and Warehouse Company Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000804'; AZ=35
# Lewisburg Hall and Warehouse Company Building, Corvallis — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos vernacular 2st drop siding side gable east porch chimney 4/4 sash knee braces
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.32, 0.3, 0.27),trim=(0.95, 0.93, 0.88),accent=(0.55, 0.3, 0.22))
EAVE=6.2; TOTAL=8.8; FRONT=3  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,1,2.7,w=1.0,arch=False,door_at=None)  # edge 0 L=11.1m floor0
panels(b,0,3,4.2,5.9,w=1.0,arch=False,door_at=None)  # edge 0 L=11.1m floor1
panels(b,1,5,1,2.7,w=1.0,arch=False,door_at=None)  # edge 1 L=19.3m floor0
panels(b,1,5,4.2,5.9,w=1.0,arch=False,door_at=None)  # edge 1 L=19.3m floor1
panels(b,2,3,1,2.7,w=1.0,arch=False,door_at=None)  # edge 2 L=11.1m floor0
panels(b,2,3,4.2,5.9,w=1.0,arch=False,door_at=None)  # edge 2 L=11.1m floor1
panels(b,3,5,1,2.7,w=1.0,arch=False,door_at=2)  # edge 3 L=19.3m floor0
panels(b,3,5,4.2,5.9,w=1.0,arch=False,door_at=None)  # edge 3 L=19.3m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.92,h=3.1,depth=2.4)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+photos vernacular 2st drop siding side gable east porch chimney 4/4 sash knee braces', 'Queue footprint 217m2 height None floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
