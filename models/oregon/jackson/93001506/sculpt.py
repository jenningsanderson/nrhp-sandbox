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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='93001506'; AZ=35
# Madden--McCaskey House, Central Point — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos palatial bungalow clapboard central gable dormers porte cochere flat porch deck towering chimney
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.38, 0.34, 0.3),trim=(0.95, 0.93, 0.88),accent=(0.55, 0.3, 0.22))
EAVE=6.4; TOTAL=9.8; FRONT=13  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 0 L=5.6m floor0
panels(b,0,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 0 L=5.6m floor1
panels(b,3,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 3 L=3.2m floor0
panels(b,3,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 3 L=3.2m floor1
panels(b,4,3,1,2.9,w=1.2,arch=False,door_at=None)  # edge 4 L=12.8m floor0
panels(b,4,3,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 4 L=12.8m floor1
panels(b,5,2,1,2.9,w=1.2,arch=False,door_at=None)  # edge 5 L=9.3m floor0
panels(b,5,2,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 5 L=9.3m floor1
panels(b,6,3,1,2.9,w=1.2,arch=False,door_at=None)  # edge 6 L=10.2m floor0
panels(b,6,3,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 6 L=10.2m floor1
panels(b,8,2,1,2.9,w=1.2,arch=False,door_at=None)  # edge 8 L=9.8m floor0
panels(b,8,2,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 8 L=9.8m floor1
panels(b,9,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 9 L=4.2m floor0
panels(b,9,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 9 L=4.2m floor1
panels(b,10,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 10 L=5.3m floor0
panels(b,10,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 10 L=5.3m floor1
panels(b,11,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 11 L=4.1m floor0
panels(b,11,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 11 L=4.1m floor1
panels(b,12,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 12 L=5.2m floor0
panels(b,12,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 12 L=5.2m floor1
panels(b,13,7,1,2.9,w=1.2,arch=False,door_at=3)  # edge 13 L=29.9m floor0
panels(b,13,7,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 13 L=29.9m floor1
panels(b,14,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 14 L=4.6m floor0
panels(b,14,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 14 L=4.6m floor1
panels(b,16,2,1,2.9,w=1.2,arch=False,door_at=None)  # edge 16 L=6.6m floor0
panels(b,16,2,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 16 L=6.6m floor1
panels(b,18,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 18 L=4.1m floor0
panels(b,18,1,4.4,6.0,w=1.0,arch=False,door_at=None)  # edge 18 L=4.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(3):
 t=0.28+0.44*(k/2 if 3>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.42,h=3.3,depth=3.6)
finish(b,EAVE,TOTAL,['Nomination+photos palatial bungalow clapboard central gable dormers porte cochere flat porch deck towering chimney', 'Queue footprint 525m2 height 5.359698295593262 floors None score 100.0 front edge 13'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
