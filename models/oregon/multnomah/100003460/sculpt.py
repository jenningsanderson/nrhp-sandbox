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
 {'gersId':'7b663147-c4b8-4354-85d1-782945e9125a','version':3,
  'outline':[[-122.6915465,45.4816152],[-122.691548,45.4815731],[-122.6912919,45.4815688],[-122.691289,45.4816515],[-122.6912761,45.4816513],[-122.6912742,45.481708],[-122.6913456,45.4817093],[-122.6913471,45.4816648],[-122.6913987,45.4816657],[-122.6913982,45.4816818],[-122.6915403,45.4816843],[-122.6915416,45.4816473],[-122.6915596,45.4816476],[-122.6915607,45.4816154],[-122.6915465,45.4816152]]},
]
footprints.use(FOOTPRINTS, name='Kiernan House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='100003460'; AZ=35
# Kiernan House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+embedded photos Italian Villa 1st gray board low hip brackets segmental arch tall windows paired doors porch
b=B(REF,wall=(0.55, 0.56, 0.52),roof=(0.35, 0.34, 0.3),trim=(0.9, 0.88, 0.8),accent=(0.3, 0.35, 0.3))
EAVE=4.6; TOTAL=6.2; FRONT=0  # front edge chosen by compass 180deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,1,1.2,3.8,w=1.1,arch=True,door_at=0)  # edge 0 L=4.7m floor0
panels(b,1,6,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 1 L=20.0m floor0
panels(b,2,3,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 2 L=9.1m floor0
panels(b,4,2,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 4 L=6.3m floor0
panels(b,5,2,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 5 L=5.6m floor0
panels(b,6,1,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 6 L=4.9m floor0
panels(b,7,1,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 7 L=4.0m floor0
panels(b,9,3,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 9 L=11.1m floor0
panels(b,10,1,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 10 L=4.1m floor0
panels(b,12,1,1.2,3.8,w=1.1,arch=True,door_at=None)  # edge 12 L=3.6m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
finish(b,EAVE,TOTAL,['Nomination+embedded photos Italian Villa 1st gray board low hip brackets segmental arch tall windows paired doors porch', 'Queue footprint 264m2 height 6.05955696105957 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
