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
 {'gersId':'196edbb9-e48b-46ab-836f-da80b4bd6f94','version':1,
  'outline':[[-122.7063001,45.5308758],[-122.7063261,45.5309023],[-122.7063651,45.5309177],[-122.7064158,45.5308898],[-122.7064218,45.5308964],[-122.7064965,45.5308424],[-122.7064767,45.5308279],[-122.7065122,45.530803],[-122.706451,45.5307583],[-122.7064415,45.5307625],[-122.7064099,45.5307375],[-122.7064025,45.5307444],[-122.7063712,45.5307301],[-122.7063507,45.5307454],[-122.7063213,45.5307311],[-122.7062278,45.5307922],[-122.7062318,45.5307962],[-122.7062036,45.5308129],[-122.7062037,45.5308156],[-122.7062218,45.5308369],[-122.7062611,45.530859],[-122.7062762,45.5308534],[-122.7063018,45.5308704],[-122.7063001,45.5308758]]},
]
footprints.use(FOOTPRINTS, name='Honeyman, Walter B. & Myrtle E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='14000598'; AZ=35
# Honeyman, Walter B. & Myrtle E., House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+embedded photos Tudor 2.5st 3-bay clapboard ground false half-timber upper jerkinhead 3 front dormers entry portico corbelled chimney multipane
b=B(REF,wall=(0.42, 0.3, 0.22),roof=(0.32, 0.3, 0.28),trim=(0.25, 0.18, 0.14),accent=(0.75, 0.68, 0.55))
EAVE=6.4; TOTAL=9.6; FRONT=20  # front edge chosen by compass 45deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,1,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 0 L=3.6m floor0
panels(b,0,1,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 0 L=3.6m floor1
panels(b,1,1,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 1 L=3.5m floor0
panels(b,1,1,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 1 L=3.5m floor1
panels(b,2,1,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 2 L=5.0m floor0
panels(b,2,1,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 2 L=5.0m floor1
panels(b,4,2,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 4 L=8.3m floor0
panels(b,4,2,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 4 L=8.3m floor1
panels(b,6,1,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 6 L=3.9m floor0
panels(b,6,1,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 6 L=3.9m floor1
panels(b,7,2,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 7 L=6.9m floor0
panels(b,7,2,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 7 L=6.9m floor1
panels(b,9,1,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 9 L=3.7m floor0
panels(b,9,1,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 9 L=3.7m floor1
panels(b,14,3,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 14 L=9.9m floor0
panels(b,14,3,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 14 L=9.9m floor1
panels(b,18,1,0.9,2.6,w=1.1,arch=False,door_at=None)  # edge 18 L=3.9m floor0
panels(b,18,1,3.8,5.6,w=1.0,arch=False,door_at=None)  # edge 18 L=3.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.62,h=3.4,depth=2.6)
for k in range(4):
 t=0.24+0.52*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*2.45; y=a[1]+(c[1]-a[1])*t+n[1]*2.45; b.box('trim',x,y,0,3.4,0.42,0.42)
band(b,3.4,3.95,'trim',0.05)  # entablature (approx, front-weighted in render)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(3):
 t=0.28+0.44*(k/2 if 3>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
band(b,3.2,6.3,'accent',0.07)  # half-timber upper field (infill tone)
finish(b,EAVE,TOTAL,['Nomination+embedded photos Tudor 2.5st 3-bay clapboard ground false half-timber upper jerkinhead 3 front dormers entry portico corbelled chimney multipane', 'Queue footprint 297m2 height 8.1 floors 2 score 100.0 front edge 20'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
