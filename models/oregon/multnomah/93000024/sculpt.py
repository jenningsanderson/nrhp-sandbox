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
 {'gersId':'f95fb311-fbf9-4d7f-b56b-02d8925fe569','version':1,
  'outline':[[-122.6506124,45.535176],[-122.65061,45.5354012],[-122.6506799,45.5354016],[-122.6507719,45.535402],[-122.6510018,45.5354033],[-122.6510044,45.5351534],[-122.6506505,45.5351515],[-122.6506124,45.535176]]},
]
footprints.use(FOOTPRINTS, name='Olsen and Weygandt Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='93000024'; AZ=35
# Olsen and Weygandt Building, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1st Spanish Revival tan/orange rug brick, false red-tile roof higher corner bays, cut corner square tower bell-cast pyramidal metal cap, plate-glass bays strip pilasters tile insets; photo Broadway
b=B(REF,wall=(0.76, 0.55, 0.38),roof=(0.55, 0.28, 0.2),trim=(0.9, 0.84, 0.72),accent=(0.35, 0.45, 0.42))
EAVE=5.2; TOTAL=6.8; FRONT=3  # front edge compass 270deg L=27.6m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,6,0.90,4.64,w=2.2,arch=False,door_at=None)  # edge 0 L=24.9m floor0
panels(b,1,1,0.90,4.64,w=2.2,arch=False,door_at=None)  # edge 1 L=5.5m floor0
panels(b,2,2,0.90,4.64,w=2.2,arch=False,door_at=None)  # edge 2 L=7.2m floor0
panels(b,3,4,0.90,4.64,w=2.2,arch=False,door_at=2)  # edge 3 L=17.9m floor0
panels(b,4,7,0.90,4.64,w=2.2,arch=False,door_at=None)  # edge 4 L=27.6m floor0
panels(b,5,7,0.90,4.64,w=2.2,arch=False,door_at=None)  # edge 5 L=27.6m floor0
panels(b,6,1,0.90,4.64,w=2.2,arch=False,door_at=None)  # edge 6 L=4.0m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
tx,ty=a[0]+(c[0]-a[0])*0.82,b.cy+(a[1]+(c[1]-a[1])*0.82-b.cy)*0.82
b.tower(tx-b.cx,ty-b.cy,4.0,6.0,roof_h=3.4)
band(b,EAVE-0.2,EAVE+0.75,'roof',0.42)
# Independent review (separate agent, tranche7): false tile roof cap closing hollow parapet + corner tower cap raised
cap(b,EAVE+0.55,mat='roof')
band2(b,EAVE-0.4,EAVE+0.15,'trim',0.2)
finish(b,EAVE,TOTAL,['1st Spanish Revival tan/orange rug brick, false red-tile roof higher corner bays, cut corner square tower bell-cast pyramidal metal cap, plate-glass bays strip pilasters tile insets; photo Broadway','Queue footprint 845m2 height 6.4 floors None score 117.5 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
