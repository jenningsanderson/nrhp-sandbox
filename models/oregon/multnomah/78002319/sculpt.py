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
 {'gersId':'e00cd221-3f29-4bb0-a55f-7594da76076c','version':1,
  'outline':[[-122.6957225,45.5201126],[-122.6957222,45.5201578],[-122.6959171,45.5201584],[-122.6959173,45.5201267],[-122.6959256,45.5201267],[-122.695926,45.5200544],[-122.695876,45.5200543],[-122.6958762,45.5200249],[-122.69587,45.5200249],[-122.6958701,45.5199941],[-122.6958258,45.519994],[-122.6958259,45.5199825],[-122.6957568,45.5199823],[-122.6957567,45.5199935],[-122.6957391,45.5199935],[-122.6957389,45.5200221],[-122.6957253,45.5200221],[-122.6957251,45.5200631],[-122.6956947,45.520063],[-122.6956944,45.5201125],[-122.6957225,45.5201126]]},
]
footprints.use(FOOTPRINTS, name='Mackenzie, W. R., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='78002319'; AZ=35
# Mackenzie, W. R., House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photo 3st symmetrical low hip central porch balustrade shutters cornice quoins
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.32, 0.3, 0.28),trim=(0.93, 0.9, 0.84),accent=(0.3, 0.32, 0.28))
EAVE=8.4; TOTAL=10.4; FRONT=18  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 0 L=5.0m floor0
panels(b,0,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 0 L=5.0m floor1
panels(b,0,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 0 L=5.0m floor2
panels(b,1,4,1,3.0,w=1.1,arch=False,door_at=None)  # edge 1 L=15.2m floor0
panels(b,1,4,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 1 L=15.2m floor1
panels(b,1,4,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 1 L=15.2m floor2
panels(b,2,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 2 L=3.5m floor0
panels(b,2,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 2 L=3.5m floor1
panels(b,2,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 2 L=3.5m floor2
panels(b,4,2,1,3.0,w=1.1,arch=False,door_at=None)  # edge 4 L=8.0m floor0
panels(b,4,2,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 4 L=8.0m floor1
panels(b,4,2,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 4 L=8.0m floor2
panels(b,5,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 5 L=3.9m floor0
panels(b,5,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 5 L=3.9m floor1
panels(b,5,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 5 L=3.9m floor2
panels(b,6,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 6 L=3.2m floor0
panels(b,6,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 6 L=3.2m floor1
panels(b,6,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 6 L=3.2m floor2
panels(b,8,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 8 L=3.4m floor0
panels(b,8,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 8 L=3.4m floor1
panels(b,8,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 8 L=3.4m floor2
panels(b,9,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 9 L=3.5m floor0
panels(b,9,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 9 L=3.5m floor1
panels(b,9,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 9 L=3.5m floor2
panels(b,11,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 11 L=5.4m floor0
panels(b,11,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 11 L=5.4m floor1
panels(b,11,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 11 L=5.4m floor2
panels(b,16,1,1,3.0,w=1.1,arch=False,door_at=None)  # edge 16 L=4.5m floor0
panels(b,16,1,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 16 L=4.5m floor1
panels(b,16,1,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 16 L=4.5m floor2
panels(b,18,2,1,3.0,w=1.1,arch=False,door_at=1)  # edge 18 L=5.5m floor0
panels(b,18,2,4.4,6.6,w=1.0,arch=False,door_at=None)  # edge 18 L=5.5m floor1
panels(b,18,2,7.2,8.2,w=0.8,arch=False,door_at=None)  # edge 18 L=5.5m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
band(b,EAVE+0.05,EAVE+0.55,'trim',0.28)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(7):
 t=0.06+0.88*k/6; x=a[0]+(c[0]-a[0])*t+n[0]*0.22; y=a[1]+(c[1]-a[1])*t+n[1]*0.22; b.box('trim',x,y,0,EAVE,0.55,0.45,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photo 3st symmetrical low hip central porch balustrade shutters cornice quoins', 'Queue footprint 274m2 height 6.1 floors 2 score 100.0 front edge 18'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
