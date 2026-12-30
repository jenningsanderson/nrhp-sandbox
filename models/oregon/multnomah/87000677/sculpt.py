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
 {'gersId':'c8db64bb-63ea-43af-9bef-9f410bb06d93','version':2,
  'outline':[[-122.6978325,45.5171927],[-122.6977885,45.5172077],[-122.6977913,45.5172217],[-122.6975891,45.5172945],[-122.6976843,45.5174509],[-122.6978891,45.517389],[-122.6978535,45.5173317],[-122.697891,45.5173216],[-122.6978696,45.5172876],[-122.6979336,45.5172707],[-122.6978883,45.5171948],[-122.6978373,45.517202],[-122.6978325,45.5171927]]},
]
footprints.use(FOOTPRINTS, name='Honeyman, David T. and Nan Wood, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000677'; AZ=35
# Honeyman, David T. and Nan Wood, House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination: 2st+attic Colonial Revival weatherboards low truncated hip full-length 2st portico 6 Composite columns entablature attic balustrade tripartite French doors 12/12 sash photo east
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.3, 0.32),trim=(0.97, 0.95, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=7.6; TOTAL=9.2; FRONT=3  # front edge chosen by compass 20deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,1,1,2.8,w=1.2,arch=False,door_at=None)  # edge 0 L=3.8m floor0
panels(b,0,1,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 0 L=3.8m floor1
panels(b,2,5,1,2.8,w=1.2,arch=False,door_at=None)  # edge 2 L=17.7m floor0
panels(b,2,5,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 2 L=17.7m floor1
panels(b,3,5,1,2.8,w=1.2,arch=False,door_at=2)  # edge 3 L=18.8m floor0
panels(b,3,5,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 3 L=18.8m floor1
panels(b,4,5,1,2.8,w=1.2,arch=False,door_at=None)  # edge 4 L=17.4m floor0
panels(b,4,5,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 4 L=17.4m floor1
panels(b,5,2,1,2.8,w=1.2,arch=False,door_at=None)  # edge 5 L=6.9m floor0
panels(b,5,2,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 5 L=6.9m floor1
panels(b,7,1,1,2.8,w=1.2,arch=False,door_at=None)  # edge 7 L=4.1m floor0
panels(b,7,1,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 7 L=4.1m floor1
panels(b,8,1,1,2.8,w=1.2,arch=False,door_at=None)  # edge 8 L=5.3m floor0
panels(b,8,1,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 8 L=5.3m floor1
panels(b,9,3,1,2.8,w=1.2,arch=False,door_at=None)  # edge 9 L=9.1m floor0
panels(b,9,3,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 9 L=9.1m floor1
panels(b,10,1,1,2.8,w=1.2,arch=False,door_at=None)  # edge 10 L=4.1m floor0
panels(b,10,1,4.2,6.2,w=1.1,arch=False,door_at=None)  # edge 10 L=4.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.62,h=7.2,depth=2.6)
for k in range(6):
 t=0.24+0.52*k/5; x=a[0]+(c[0]-a[0])*t+n[0]*2.45; y=a[1]+(c[1]-a[1])*t+n[1]*2.45; b.box('trim',x,y,0,7.2,0.42,0.42)
band(b,7.2,7.75,'trim',0.05)  # entablature (approx, front-weighted in render)
band(b,EAVE+0.05,EAVE+0.55,'trim',0.28)
finish(b,EAVE,TOTAL,['Nomination: 2st+attic Colonial Revival weatherboards low truncated hip full-length 2st portico 6 Composite columns entablature attic balustrade tripartite French doors 12/12 sash photo east', 'Queue footprint 436m2 height 5.431212902069092 floors 3 score 140.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
