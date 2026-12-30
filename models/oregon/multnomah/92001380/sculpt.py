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
 {'gersId':'dfbf85f0-cb6b-4e45-adf3-8d91698ff9f5','version':1,
  'outline':[[-122.6313687,45.5303902],[-122.63137,45.5302639],[-122.6312066,45.5302631],[-122.6312047,45.5304509],[-122.6311799,45.5304507],[-122.6311797,45.5304798],[-122.6310912,45.5304794],[-122.6310882,45.5308334],[-122.631244,45.5308341],[-122.6312464,45.530542],[-122.6312806,45.5305422],[-122.6312805,45.530559],[-122.6314586,45.5305599],[-122.6314588,45.5305323],[-122.6317404,45.5305337],[-122.6317409,45.5304863],[-122.6317861,45.5304865],[-122.6317884,45.5302646],[-122.6316148,45.5302637],[-122.6316134,45.5303914],[-122.6313687,45.5303902]]},
]
footprints.use(FOOTPRINTS, name="Mann, Anna Lewis, Old People's Home")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92001380'; AZ=35
# Mann, Anna Lewis, Old People's Home, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Tudor Elizabethan red brick U steep gables parapet bay windows sun porches cast stone
b=B(REF,wall=(0.54, 0.3, 0.22),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.84, 0.76),accent=(0.35, 0.3, 0.25))
EAVE=9.2; TOTAL=12.8; FRONT=8  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,1,3.0,w=1.2,arch=False,door_at=None)  # edge 0 L=14.0m floor0
panels(b,0,3,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 0 L=14.0m floor1
panels(b,0,3,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 0 L=14.0m floor2
panels(b,1,3,1,3.0,w=1.2,arch=False,door_at=None)  # edge 1 L=12.7m floor0
panels(b,1,3,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 1 L=12.7m floor1
panels(b,1,3,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 1 L=12.7m floor2
panels(b,2,5,1,3.0,w=1.2,arch=False,door_at=None)  # edge 2 L=20.8m floor0
panels(b,2,5,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 2 L=20.8m floor1
panels(b,2,5,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 2 L=20.8m floor2
panels(b,4,1,1,3.0,w=1.2,arch=False,door_at=None)  # edge 4 L=3.2m floor0
panels(b,4,1,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 4 L=3.2m floor1
panels(b,4,1,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 4 L=3.2m floor2
panels(b,5,2,1,3.0,w=1.2,arch=False,door_at=None)  # edge 5 L=6.9m floor0
panels(b,5,2,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 5 L=6.9m floor1
panels(b,5,2,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 5 L=6.9m floor2
panels(b,6,9,1,3.0,w=1.2,arch=False,door_at=None)  # edge 6 L=39.1m floor0
panels(b,6,9,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 6 L=39.1m floor1
panels(b,6,9,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 6 L=39.1m floor2
panels(b,7,3,1,3.0,w=1.2,arch=False,door_at=None)  # edge 7 L=12.1m floor0
panels(b,7,3,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 7 L=12.1m floor1
panels(b,7,3,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 7 L=12.1m floor2
panels(b,8,8,1,3.0,w=1.2,arch=False,door_at=4)  # edge 8 L=32.3m floor0
panels(b,8,8,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 8 L=32.3m floor1
panels(b,8,8,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 8 L=32.3m floor2
panels(b,11,3,1,3.0,w=1.2,arch=False,door_at=None)  # edge 11 L=13.9m floor0
panels(b,11,3,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 11 L=13.9m floor1
panels(b,11,3,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 11 L=13.9m floor2
panels(b,13,5,1,3.0,w=1.2,arch=False,door_at=None)  # edge 13 L=22.0m floor0
panels(b,13,5,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 13 L=22.0m floor1
panels(b,13,5,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 13 L=22.0m floor2
panels(b,14,1,1,3.0,w=1.2,arch=False,door_at=None)  # edge 14 L=5.2m floor0
panels(b,14,1,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 14 L=5.2m floor1
panels(b,14,1,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 14 L=5.2m floor2
panels(b,15,1,1,3.0,w=1.2,arch=False,door_at=None)  # edge 15 L=3.5m floor0
panels(b,15,1,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 15 L=3.5m floor1
panels(b,15,1,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 15 L=3.5m floor2
panels(b,16,6,1,3.0,w=1.2,arch=False,door_at=None)  # edge 16 L=24.5m floor0
panels(b,16,6,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 16 L=24.5m floor1
panels(b,16,6,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 16 L=24.5m floor2
panels(b,17,3,1,3.0,w=1.2,arch=False,door_at=None)  # edge 17 L=13.5m floor0
panels(b,17,3,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 17 L=13.5m floor1
panels(b,17,3,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 17 L=13.5m floor2
panels(b,18,3,1,3.0,w=1.2,arch=False,door_at=None)  # edge 18 L=14.1m floor0
panels(b,18,3,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 18 L=14.1m floor1
panels(b,18,3,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 18 L=14.1m floor2
panels(b,19,5,1,3.0,w=1.2,arch=False,door_at=None)  # edge 19 L=19.1m floor0
panels(b,19,5,4.6,7.0,w=1.2,arch=False,door_at=None)  # edge 19 L=19.1m floor1
panels(b,19,5,7.8,9.0,w=0.9,arch=False,door_at=None)  # edge 19 L=19.1m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Tudor Elizabethan red brick U steep gables parapet bay windows sun porches cast stone', 'Queue footprint 1579m2 height 12.8 floors None score 100.0 front edge 8'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
