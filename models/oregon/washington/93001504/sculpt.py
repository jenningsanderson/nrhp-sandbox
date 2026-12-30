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
 {'gersId':'f048c828-b27c-4cf0-9da4-b60175a6c34c','version':1,
  'outline':[[-122.921895,45.530659],[-122.9219024,45.5307109],[-122.9221585,45.5306929],[-122.9221489,45.5306253],[-122.9221015,45.5306286],[-122.9220958,45.530589],[-122.9219079,45.5306022],[-122.9218973,45.5305276],[-122.9217989,45.5305345],[-122.9218099,45.5306114],[-122.9218028,45.5306119],[-122.9218104,45.530665],[-122.921895,45.530659]]},
]
footprints.use(FOOTPRINTS, name='Ray, Harold Wass, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='93001504'; AZ=35
# Ray, Harold Wass, House, Hillsboro — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2st Prairie/Arts&Crafts 30x70ft truncated hip, brick 1st board-batten 2nd horizontal band windows eaves, 1st wings, massive corbelled W chimney smaller E, shed portico N; photo N
b=B(REF,wall=(0.78, 0.62, 0.48),roof=(0.38, 0.35, 0.32),trim=(0.93, 0.89, 0.82),accent=(0.55, 0.38, 0.28))
EAVE=6.8; TOTAL=9.2; FRONT=1  # front edge compass 354deg L=20.1m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=5.8m floor0
panels(b,0,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 0 L=5.8m floor1
panels(b,1,6,0.90,2.55,w=1.05,arch=False,door_at=3)  # edge 1 L=20.1m floor0
panels(b,1,6,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 1 L=20.1m floor1
panels(b,2,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=7.5m floor0
panels(b,2,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 2 L=7.5m floor1
panels(b,3,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=3.7m floor0
panels(b,3,1,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 3 L=3.7m floor1
panels(b,4,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=4.4m floor0
panels(b,4,1,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 4 L=4.4m floor1
panels(b,5,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=14.7m floor0
panels(b,5,4,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 5 L=14.7m floor1
panels(b,6,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=8.3m floor0
panels(b,6,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 6 L=8.3m floor1
panels(b,7,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=7.7m floor0
panels(b,7,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 7 L=7.7m floor1
panels(b,8,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=8.5m floor0
panels(b,8,3,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 8 L=8.5m floor1
panels(b,10,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 10 L=5.9m floor0
panels(b,10,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 10 L=5.9m floor1
panels(b,11,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=6.6m floor0
panels(b,11,2,4.30,5.95,w=1.05,arch=False,door_at=None)  # edge 11 L=6.6m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.chimney(x=3.9,y=0,h=9.649999999999999)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): 1st wing roof slabs at lower height + massive corbelled end chimney + shed entry hood; brick/board-batten band
band2(b,3.35,3.75,'trim',0.2)
chimney_at(b,b.cx-7.5,b.cy,TOTAL+1.1,s=1.35)
porch_cols(b,FRONT,0.3,3.0,1.7,2,rail=False)
finish(b,EAVE,TOTAL,['2st Prairie/Arts&Crafts 30x70ft truncated hip, brick 1st board-batten 2nd horizontal band windows eaves, 1st wings, massive corbelled W chimney smaller E, shed portico N; photo N','Queue footprint 329m2 height 8.4 floors None score 118.7 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
