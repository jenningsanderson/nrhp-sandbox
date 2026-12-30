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
 {'gersId':'2466be03-9c89-42f4-b5f6-84928e60044d','version':1,
  'outline':[[-122.605664,45.357556],[-122.6055201,45.3574916],[-122.6054438,45.3575759],[-122.6055877,45.3576402],[-122.605664,45.357556]]},
]
footprints.use(FOOTPRINTS, name='Barclay, Dr. Forbes, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='74001676'; AZ=87
# Barclay, Dr. Forbes, House, Oregon City — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: frame house front SE central door sidelights/transom 2 windows each side, medium-pitch gable extending unbroken over front/rear porches, 2 brick chimneys third points rear slope, restored original appearance; photos SW side + SE front porch
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.42, 0.4, 0.38),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=5.4; TOTAL=8.8; FRONT=1
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,14.5,12,EAVE,TOTAL,axis='x',over=0.35,yaw=-0.56)
panels(b,0,4,1,2.9,w=0.95,arch=False,door_at=None)  # edge 0 L=13.3m floor0
panels(b,0,4,3.9,5.2,w=0.85,arch=False,door_at=None)  # edge 0 L=13.3m floor1
panels(b,1,4,1,2.9,w=0.95,arch=False,door_at=2)  # edge 1 L=11.1m floor0
panels(b,1,4,3.9,5.2,w=0.85,arch=False,door_at=None)  # edge 1 L=11.1m floor1
panels(b,2,4,1,2.9,w=0.95,arch=False,door_at=None)  # edge 2 L=13.3m floor0
panels(b,2,4,3.9,5.2,w=0.85,arch=False,door_at=None)  # edge 2 L=13.3m floor1
panels(b,3,4,1,2.9,w=0.95,arch=False,door_at=None)  # edge 3 L=11.1m floor0
panels(b,3,4,3.9,5.2,w=0.85,arch=False,door_at=None)  # edge 3 L=11.1m floor1
b.porch(FRONT,width_frac=0.92,h=3.5,depth=2.0)
b.box('brick',bcx-3,bcy+2,6.5,9.4,0.8,0.8,yaw=-0.56); b.box('brick',bcx+4,bcy-1,6.5,9.4,0.8,0.8,yaw=-0.56)
finish(b,EAVE,TOTAL,['Nomination: frame house front SE central door sidelights/transom 2 windows each side, medium-pitch gable extending unbroken over front/rear porches, 2 brick chimneys third points rear slope, restored original appearance; photos SW side + SE front porch', 'Queue footprint 148m2 height 8.8 floors None score 99.4 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
