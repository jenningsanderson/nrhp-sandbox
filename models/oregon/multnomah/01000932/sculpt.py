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
 {'gersId':'762e3fd9-7a41-4e4d-87bd-0aa57171cc0b','version':1,
  'outline':[[-122.4444761,45.4973415],[-122.4444751,45.4974477],[-122.4446046,45.4974483],[-122.4446057,45.4973421],[-122.4444761,45.4973415]]},
]
footprints.use(FOOTPRINTS, name='Hughes, Dr. Herbert H., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='01000932'; AZ=35
# Hughes, Dr. Herbert H., House, Gresham — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 1922 Colonial 1.5st square wood shingle side gable eyebrow dormers arched entry porch Doric posts brick chimney
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.35, 0.33, 0.3),trim=(0.96, 0.94, 0.9),accent=(0.55, 0.28, 0.2))
EAVE=3.4; TOTAL=6.9; FRONT=3  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,4,1,2.6,w=1.2,arch=False,door_at=None)  # edge 0 L=11.7m floor0
panels(b,1,3,1,2.6,w=1.2,arch=False,door_at=None)  # edge 1 L=10.1m floor0
panels(b,2,4,1,2.6,w=1.2,arch=False,door_at=None)  # edge 2 L=11.7m floor0
panels(b,3,3,1,2.6,w=1.2,arch=False,door_at=1)  # edge 3 L=10.1m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(2):
 t=0.28+0.44*(k/1 if 2>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+photos 1922 Colonial 1.5st square wood shingle side gable eyebrow dormers arched entry porch Doric posts brick chimney', 'Queue footprint 119m2 height 6.9 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
