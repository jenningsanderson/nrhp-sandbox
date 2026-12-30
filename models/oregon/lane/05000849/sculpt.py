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
 {'gersId':'b480c434-69c7-4d32-9398-f11825e90c07','version':2,
  'outline':[[-122.7830161,43.9211865],[-122.7830168,43.9210622],[-122.7829309,43.9210619],[-122.782931,43.9210433],[-122.7828318,43.921043],[-122.7828317,43.9210636],[-122.7826778,43.9210631],[-122.7826772,43.9211636],[-122.7828848,43.9211642],[-122.7828846,43.9211861],[-122.7830161,43.9211865]]},
]
footprints.use(FOOTPRINTS, name='Lowell Grange')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000849'; AZ=35
# Lowell Grange, Lowell — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Craftsman school 1st hip gable broad eaves front gable porch posts chimney wood
b=B(REF,wall=(0.78, 0.72, 0.6),roof=(0.35, 0.33, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.4, 0.32, 0.25))
EAVE=3.6; TOTAL=6.0; FRONT=5  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 0 L=13.7m floor0
panels(b,1,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 1 L=6.9m floor0
panels(b,3,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 3 L=8.0m floor0
panels(b,5,3,1,2.7,w=1.1,arch=False,door_at=1)  # edge 5 L=12.3m floor0
panels(b,6,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 6 L=11.1m floor0
panels(b,7,4,1,2.7,w=1.1,arch=False,door_at=None)  # edge 7 L=16.6m floor0
panels(b,9,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 9 L=10.5m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+photos Craftsman school 1st hip gable broad eaves front gable porch posts chimney wood', 'Queue footprint 349m2 height 5.219817638397217 floors None score 140.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
