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
 {'gersId':'2c5ffd1a-ac2c-49fd-8a0c-854e0dbe0610','version':1,
  'outline':[[-122.6427768,45.5367518],[-122.6427763,45.5366911],[-122.6427291,45.5366913],[-122.6427284,45.5366208],[-122.6427166,45.5366209],[-122.6427164,45.5366052],[-122.6425832,45.5366058],[-122.6425833,45.5366212],[-122.6425686,45.5366213],[-122.6425696,45.5367322],[-122.6425533,45.5367323],[-122.6425371,45.5367427],[-122.6425374,45.5367609],[-122.6425556,45.536774],[-122.6425691,45.536774],[-122.6425692,45.5367826],[-122.6425174,45.5367828],[-122.6425177,45.5368237],[-122.6425634,45.5368235],[-122.6425635,45.5368328],[-122.6427386,45.536832],[-122.6427379,45.536752],[-122.6427768,45.5367518]]},
]
footprints.use(FOOTPRINTS, name='Lytle, Robert F., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='83002173'; AZ=35
# Lytle, Robert F., House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Mediterranean Colonial stucco red tile hip colossal Ionic portico loggia dormer chimney
b=B(REF,wall=(0.84, 0.78, 0.68),roof=(0.62, 0.32, 0.22),trim=(0.94, 0.9, 0.84),accent=(0.55, 0.42, 0.25))
EAVE=8.2; TOTAL=10.8; FRONT=20  # front edge chosen by compass 180deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,1,3.4,w=1.2,arch=False,door_at=None)  # edge 0 L=6.7m floor0
panels(b,0,2,5,7.4,w=1.1,arch=False,door_at=None)  # edge 0 L=6.7m floor1
panels(b,1,1,1,3.4,w=1.2,arch=False,door_at=None)  # edge 1 L=3.7m floor0
panels(b,1,1,5,7.4,w=1.1,arch=False,door_at=None)  # edge 1 L=3.7m floor1
panels(b,2,2,1,3.4,w=1.2,arch=False,door_at=None)  # edge 2 L=7.8m floor0
panels(b,2,2,5,7.4,w=1.1,arch=False,door_at=None)  # edge 2 L=7.8m floor1
panels(b,5,3,1,3.4,w=1.2,arch=False,door_at=None)  # edge 5 L=10.4m floor0
panels(b,5,3,5,7.4,w=1.1,arch=False,door_at=None)  # edge 5 L=10.4m floor1
panels(b,8,3,1,3.4,w=1.2,arch=False,door_at=None)  # edge 8 L=12.3m floor0
panels(b,8,3,5,7.4,w=1.1,arch=False,door_at=None)  # edge 8 L=12.3m floor1
panels(b,15,1,1,3.4,w=1.2,arch=False,door_at=None)  # edge 15 L=4.0m floor0
panels(b,15,1,5,7.4,w=1.1,arch=False,door_at=None)  # edge 15 L=4.0m floor1
panels(b,16,1,1,3.4,w=1.2,arch=False,door_at=None)  # edge 16 L=4.5m floor0
panels(b,16,1,5,7.4,w=1.1,arch=False,door_at=None)  # edge 16 L=4.5m floor1
panels(b,17,1,1,3.4,w=1.2,arch=False,door_at=None)  # edge 17 L=3.6m floor0
panels(b,17,1,5,7.4,w=1.1,arch=False,door_at=None)  # edge 17 L=3.6m floor1
panels(b,19,3,1,3.4,w=1.2,arch=False,door_at=None)  # edge 19 L=13.7m floor0
panels(b,19,3,5,7.4,w=1.1,arch=False,door_at=None)  # edge 19 L=13.7m floor1
panels(b,20,2,1,3.4,w=1.2,arch=False,door_at=1)  # edge 20 L=8.8m floor0
panels(b,20,2,5,7.4,w=1.1,arch=False,door_at=None)  # edge 20 L=8.8m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.62,h=7.2,depth=2.6)
for k in range(6):
 t=0.24+0.52*k/5; x=a[0]+(c[0]-a[0])*t+n[0]*2.45; y=a[1]+(c[1]-a[1])*t+n[1]*2.45; b.box('trim',x,y,0,7.2,0.42,0.42)
band(b,7.2,7.75,'trim',0.05)  # entablature (approx, front-weighted in render)
band(b,EAVE+0.05,EAVE+0.55,'trim',0.28)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(1):
 t=0.28+0.44*(k/1 if 1>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+photos Mediterranean Colonial stucco red tile hip colossal Ionic portico loggia dormer chimney', 'Queue footprint 371m2 height 9.9 floors 2 score 140.0 front edge 20'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
