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
 {'gersId':'5a00693c-e38e-40c7-96bf-b8214bfaf21d','version':3,
  'outline':[[-122.8778237,42.3274579],[-122.8776757,42.3275306],[-122.8777055,42.327564],[-122.8777123,42.3275717],[-122.8777357,42.3275979],[-122.8778579,42.3275379],[-122.8778495,42.3275285],[-122.8778608,42.327523],[-122.8778314,42.32749],[-122.8778446,42.3274836],[-122.877846,42.3274829],[-122.8778281,42.3274629],[-122.8778237,42.3274579]]},
]
footprints.use(FOOTPRINTS, name='Shone-Charley House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='84000131'; AZ=130
# Shone-Charley House, Medford — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne/Eastlake 1898, 1st rectangular steep hip roof gable ends N/S + east gable projection, lower hip kitchen wing/porch west, horizontal/vertical wood panels Eastlake ornament dentils, brick foundation, 2 front doors, porch onion dome lost 1920s, ridge cresting finials originally. Photos historic/SE/NE gables bay porch
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.38, 0.35, 0.32),trim=(0.95, 0.93, 0.89),accent=(0.25, 0.3, 0.28))
EAVE=4.6; TOTAL=8.0; FRONT=1  # front edge outward normal [0.83, 0.55], L=4.4m
b.walls(0.9,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
hip_prism(b,1.65,1.49,13.43,8.22,EAVE,TOTAL,over=0.4,yaw=0.583,ridge_frac=0.45)
panels(b,0,5,1.75,3.75,w=1.00,arch=False,door_at=None)  # edge 0 L=14.6m floor0
panels(b,1,1,1.75,3.75,w=1.00,arch=False,door_at=0)  # edge 1 L=4.4m floor0
panels(b,3,1,1.75,3.75,w=1.00,arch=False,door_at=None)  # edge 3 L=3.5m floor0
panels(b,4,4,1.75,3.75,w=1.00,arch=False,door_at=None)  # edge 4 L=12.0m floor0
panels(b,7,1,1.75,3.75,w=1.00,arch=False,door_at=None)  # edge 7 L=4.4m floor0
panels(b,9,1,1.75,3.75,w=1.00,arch=False,door_at=None)  # edge 9 L=2.7m floor0
band(b,1.0,1.25,'trim',0.12); band(b,4.25,4.5,'trim',0.12)  # Eastlake panel bands
b.porch(FRONT,width_frac=0.5,h=3.4,depth=1.9)  # front porch (onion dome lost, not rebuilt)
dormer(b,b.cx+3.0,b.cy+2.0,5.8,w=2.2,d=1.6,h=1.9,yaw=-0.78)  # east gable projection seated higher
b.chimney(-2,2,8.7)
# Independent review fix (tranche17): east gable projection and front porch were weak under the hip slab; added gablet, columned porch and bay.
gablet(b,FRONT,t=0.5,w=2.6,h0=3.8,h=7.8); porch_cols(b,FRONT,width_frac=0.9,h=3.4,depth=1.9,ncols=3); bay(b,FRONT,t=0.15,w=2.2,depth=0.8,h0=0.3,h1=4.4)
finish(b,EAVE,TOTAL,['Queen Anne/Eastlake 1898, 1st rectangular steep hip roof gable ends N/S + east gable projection, lower hip kitchen wing/porch west, horizontal/vertical wood panels Eastlake ornament dentils, brick foundation, 2 front doors, porch onion dome lost 1920s, ridge cresting finials originally. Photos historic/SE/NE gables bay porch', 'Queue footprint 122m2 height 6.279916286468506 floors None score 77.0 front edge 1 extents 13.4x8.2m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
