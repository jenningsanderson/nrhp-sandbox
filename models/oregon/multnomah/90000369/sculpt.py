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
 {'gersId':'493454be-09a6-454f-8d91-3a715d2678b0','version':1,
  'outline':[[-122.6920048,45.5126197],[-122.6921218,45.5126513],[-122.6921375,45.5126227],[-122.6921614,45.5126292],[-122.692184,45.512588],[-122.6921626,45.5125823],[-122.6921671,45.5125742],[-122.692107,45.512558],[-122.6921088,45.5125548],[-122.6919663,45.5125164],[-122.6919442,45.5125567],[-122.6919764,45.5125654],[-122.6919595,45.512596],[-122.6920103,45.5126097],[-122.6920048,45.5126197]]},
]
footprints.use(FOOTPRINTS, name='Jacobberger, Josef, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000369'; AZ=35
# Jacobberger, Josef, House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Arts Crafts gray shingles steep double cross gables cantilever bay brackets recessed entry porch 2st balcony
b=B(REF,wall=(0.55, 0.55, 0.52),roof=(0.3, 0.28, 0.26),trim=(0.85, 0.8, 0.7),accent=(0.35, 0.25, 0.18))
EAVE=6.2; TOTAL=9.8; FRONT=0  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,1,2.7,w=1.0,arch=False,door_at=1)  # edge 0 L=9.8m floor0
panels(b,0,3,4,5.7,w=1.0,arch=False,door_at=None)  # edge 0 L=9.8m floor1
panels(b,1,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 1 L=3.4m floor0
panels(b,1,1,4,5.7,w=1.0,arch=False,door_at=None)  # edge 1 L=3.4m floor1
panels(b,3,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 3 L=4.9m floor0
panels(b,3,1,4,5.7,w=1.0,arch=False,door_at=None)  # edge 3 L=4.9m floor1
panels(b,6,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 6 L=5.0m floor0
panels(b,6,1,4,5.7,w=1.0,arch=False,door_at=None)  # edge 6 L=5.0m floor1
panels(b,8,3,1,2.7,w=1.0,arch=False,door_at=None)  # edge 8 L=11.9m floor0
panels(b,8,3,4,5.7,w=1.0,arch=False,door_at=None)  # edge 8 L=11.9m floor1
panels(b,9,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 9 L=4.8m floor0
panels(b,9,1,4,5.7,w=1.0,arch=False,door_at=None)  # edge 9 L=4.8m floor1
panels(b,11,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 11 L=3.6m floor0
panels(b,11,1,4,5.7,w=1.0,arch=False,door_at=None)  # edge 11 L=3.6m floor1
panels(b,12,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 12 L=4.2m floor0
panels(b,12,1,4,5.7,w=1.0,arch=False,door_at=None)  # edge 12 L=4.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Arts Crafts gray shingles steep double cross gables cantilever bay brackets recessed entry porch 2st balcony', 'Queue footprint 151m2 height 8.9 floors 3 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
