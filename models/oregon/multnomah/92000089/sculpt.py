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
 {'gersId':'8b52f3bc-dd1f-4562-824c-044959efa9c1','version':1,
  'outline':[[-122.6886318,45.5256259],[-122.6886311,45.5256098],[-122.6886281,45.5255368],[-122.6885547,45.5255383],[-122.6885539,45.5255176],[-122.6886263,45.5255162],[-122.6886237,45.5254527],[-122.6885516,45.5254541],[-122.6885506,45.5254299],[-122.6886204,45.5254285],[-122.688617,45.5253459],[-122.6884203,45.5253498],[-122.6884318,45.5256299],[-122.6886318,45.5256259]]},
]
footprints.use(FOOTPRINTS, name='Lauer Apartment Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92000089'; AZ=35
# Lauer Apartment Building, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Colonial Revival grey weatherboard black trim low hip east 6 bays entries polygonal bays Tuscan portals chimneys
b=B(REF,wall=(0.58, 0.6, 0.62),roof=(0.35, 0.33, 0.3),trim=(0.15, 0.15, 0.16),accent=(0.55, 0.3, 0.22))
EAVE=6.4; TOTAL=8.2; FRONT=11  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,1,2,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 1 L=8.1m floor0
panels(b,1,2,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 1 L=8.1m floor1
panels(b,2,1,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 2 L=5.7m floor0
panels(b,2,1,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 2 L=5.7m floor1
panels(b,4,1,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 4 L=5.6m floor0
panels(b,4,1,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 4 L=5.6m floor1
panels(b,5,2,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 5 L=7.0m floor0
panels(b,5,2,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 5 L=7.0m floor1
panels(b,6,1,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 6 L=5.6m floor0
panels(b,6,1,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 6 L=5.6m floor1
panels(b,8,1,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 8 L=5.4m floor0
panels(b,8,1,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 8 L=5.4m floor1
panels(b,9,2,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 9 L=9.1m floor0
panels(b,9,2,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 9 L=9.1m floor1
panels(b,10,4,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 10 L=15.3m floor0
panels(b,10,4,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 10 L=15.3m floor1
panels(b,11,7,0.8,2.8,w=1.2,arch=False,door_at=3)  # edge 11 L=31.0m floor0
panels(b,11,7,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 11 L=31.0m floor1
panels(b,12,4,0.8,2.8,w=1.2,arch=False,door_at=None)  # edge 12 L=15.6m floor0
panels(b,12,4,4.2,6.0,w=1.2,arch=False,door_at=None)  # edge 12 L=15.6m floor1
for _dx,_dy in [(-3, 0), (3, 0), (-6, 2), (6, 2)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(6):
 t=(k+1)/7; x=a[0]+(c[0]-a[0])*t+n[0]*0.5; y=a[1]+(c[1]-a[1])*t+n[1]*0.5; b.box('wall',x,y,3.2,6.1,2.0,1.0,yaw=yaw); b.box('glass',x+n[0]*0.53,y+n[1]*0.53,3.7,5.7,1.5,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Colonial Revival grey weatherboard black trim low hip east 6 bays entries polygonal bays Tuscan portals chimneys', 'Queue footprint 455m2 height None floors 2 score 119.6 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
