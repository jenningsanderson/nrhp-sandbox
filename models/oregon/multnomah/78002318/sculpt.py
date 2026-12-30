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
 {'gersId':'89904cd1-5480-46dd-819e-8136f5976cf8','version':1,
  'outline':[[-122.696127,45.5281254],[-122.6961286,45.5281793],[-122.6961949,45.5281783],[-122.6961952,45.5281875],[-122.6963542,45.5281852],[-122.6963525,45.5281271],[-122.6963436,45.5281272],[-122.6963426,45.5280946],[-122.6962612,45.5280957],[-122.696261,45.5280897],[-122.6961963,45.5280907],[-122.6961964,45.5280959],[-122.6961342,45.5280968],[-122.6961332,45.5280614],[-122.6960176,45.5280631],[-122.6960194,45.5281269],[-122.696127,45.5281254]]},
]
footprints.use(FOOTPRINTS, name='Loeb, Nathan, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='78002318'; AZ=35
# Loeb, Nathan, House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Queen Anne shiplap shingle hip dormer 2st porch balcony slant bays arch windows stained glass
b=B(REF,wall=(0.72, 0.64, 0.52),roof=(0.3, 0.28, 0.26),trim=(0.9, 0.85, 0.74),accent=(0.45, 0.3, 0.22))
EAVE=7.2; TOTAL=10.4; FRONT=4  # front edge chosen by compass 180deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,1,3.2,w=1.1,arch=True,door_at=None)  # edge 0 L=6.0m floor0
panels(b,0,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 0 L=6.0m floor1
panels(b,1,2,1,3.2,w=1.1,arch=True,door_at=None)  # edge 1 L=5.2m floor0
panels(b,1,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 1 L=5.2m floor1
panels(b,3,4,1,3.2,w=1.1,arch=True,door_at=None)  # edge 3 L=12.4m floor0
panels(b,3,4,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 3 L=12.4m floor1
panels(b,4,2,1,3.2,w=1.1,arch=True,door_at=1)  # edge 4 L=6.4m floor0
panels(b,4,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 4 L=6.4m floor1
panels(b,6,1,1,3.2,w=1.1,arch=True,door_at=None)  # edge 6 L=3.6m floor0
panels(b,6,1,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 6 L=3.6m floor1
panels(b,7,2,1,3.2,w=1.1,arch=True,door_at=None)  # edge 7 L=6.3m floor0
panels(b,7,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 7 L=6.3m floor1
panels(b,9,1,1,3.2,w=1.1,arch=True,door_at=None)  # edge 9 L=5.0m floor0
panels(b,9,1,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 9 L=5.0m floor1
panels(b,11,1,1,3.2,w=1.1,arch=True,door_at=None)  # edge 11 L=4.9m floor0
panels(b,11,1,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 11 L=4.9m floor1
panels(b,12,1,1,3.2,w=1.1,arch=True,door_at=None)  # edge 12 L=3.9m floor0
panels(b,12,1,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 12 L=3.9m floor1
panels(b,13,3,1,3.2,w=1.1,arch=True,door_at=None)  # edge 13 L=9.0m floor0
panels(b,13,3,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 13 L=9.0m floor1
panels(b,14,2,1,3.2,w=1.1,arch=True,door_at=None)  # edge 14 L=7.1m floor0
panels(b,14,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 14 L=7.1m floor1
panels(b,15,2,1,3.2,w=1.1,arch=True,door_at=None)  # edge 15 L=8.4m floor0
panels(b,15,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 15 L=8.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.5,h=3.2,depth=2.0)
b.porch(FRONT,width_frac=0.5,h=6.4,depth=2.0)  # balcony/second porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(1):
 t=0.28+0.44*(k/1 if 1>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Queen Anne shiplap shingle hip dormer 2st porch balcony slant bays arch windows stained glass', 'Queue footprint 236m2 height 6.1 floors 2 score 100.0 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
