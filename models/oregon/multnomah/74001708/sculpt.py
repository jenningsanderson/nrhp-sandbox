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
 {'gersId':'02d879b5-29a7-4b5c-a0a5-52f15c7ef4ea','version':1,
  'outline':[[-122.694896,45.5176285],[-122.6948759,45.5176688],[-122.6949482,45.5176885],[-122.6949415,45.5177044],[-122.6950213,45.5177256],[-122.6950256,45.5177178],[-122.6951172,45.5177416],[-122.695155,45.5176568],[-122.6951688,45.5176295],[-122.6951001,45.5176133],[-122.6951058,45.5175992],[-122.6950856,45.517595],[-122.6950887,45.5175882],[-122.6950716,45.517583],[-122.6950665,45.5175722],[-122.6950327,45.5175628],[-122.6950105,45.5175677],[-122.6950068,45.5175726],[-122.6949575,45.5175601],[-122.6949321,45.517606],[-122.6949107,45.5176013],[-122.694896,45.5176285]]},
]
footprints.use(FOOTPRINTS, name='Kamm, Jacob, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='74001708'; AZ=35
# Kamm, Jacob, House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photo Second Empire 2st quoins arched windows bays eyebrow portico bracketed cornice brow dormers mansard
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.3, 0.28, 0.3),trim=(0.94, 0.9, 0.84),accent=(0.35, 0.3, 0.28))
EAVE=6.8; TOTAL=9.5; FRONT=2  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
band(b,EAVE,EAVE+0.5,'trim',0.22)
b.gable_roof(EAVE+0.4,TOTAL,mat='roof',hip=True)
panels(b,0,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 0 L=4.7m floor0
panels(b,0,1,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 0 L=4.7m floor1
panels(b,1,2,1,3.0,w=1.1,arch=False,door_at=None)  # edge 1 L=6.0m floor0
panels(b,1,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 1 L=6.0m floor1
panels(b,3,2,1,3.0,w=1.1,arch=False,door_at=None)  # edge 3 L=6.7m floor0
panels(b,3,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 3 L=6.7m floor1
panels(b,5,2,1,3.0,w=1.1,arch=False,door_at=None)  # edge 5 L=7.6m floor0
panels(b,5,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 5 L=7.6m floor1
panels(b,6,3,1,3.0,w=1.1,arch=False,door_at=None)  # edge 6 L=9.8m floor0
panels(b,6,3,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 6 L=9.8m floor1
panels(b,7,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 7 L=3.2m floor0
panels(b,7,1,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 7 L=3.2m floor1
panels(b,8,2,1,3.0,w=1.1,arch=False,door_at=None)  # edge 8 L=5.6m floor0
panels(b,8,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 8 L=5.6m floor1
panels(b,17,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 17 L=4.1m floor0
panels(b,17,1,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 17 L=4.1m floor1
panels(b,18,2,1,3.0,w=1.1,arch=False,door_at=None)  # edge 18 L=5.4m floor0
panels(b,18,2,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 18 L=5.4m floor1
panels(b,20,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 20 L=3.2m floor0
panels(b,20,1,4.2,6.2,w=1.0,arch=False,door_at=None)  # edge 20 L=3.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.62,h=3.4,depth=2.6)
for k in range(4):
 t=0.24+0.52*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*2.45; y=a[1]+(c[1]-a[1])*t+n[1]*2.45; b.box('trim',x,y,0,3.4,0.42,0.42)
band(b,3.4,3.95,'trim',0.05)  # entablature (approx, front-weighted in render)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(4):
 t=0.28+0.44*(k/3 if 4>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(7):
 t=0.06+0.88*k/6; x=a[0]+(c[0]-a[0])*t+n[0]*0.22; y=a[1]+(c[1]-a[1])*t+n[1]*0.22; b.box('trim',x,y,0,EAVE,0.55,0.45,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photo Second Empire 2st quoins arched windows bays eyebrow portico bracketed cornice brow dormers mansard', 'Queue footprint 284m2 height 7.6 floors 2 score 108.7 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
