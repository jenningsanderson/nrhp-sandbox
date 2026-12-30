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
 {'gersId':'2d952b39-1945-4c59-b7d0-dba82a02a2f1','version':1,
  'outline':[[-122.6747986,45.5193484],[-122.6748684,45.5192211],[-122.6745019,45.5191224],[-122.6743578,45.5193851],[-122.6747244,45.5194838],[-122.6747986,45.5193484]]},
]
footprints.use(FOOTPRINTS, name='Postal Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='78002321'; AZ=35
# Postal Building, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 4st 100x100ft rust-brown brick off-white terra cotta piers, 20ft bays column/spandrel, flat roof, relieving arches cornice cymatium, light court; photo N/W
b=B(REF,wall=(0.58, 0.36, 0.28),roof=(0.42, 0.4, 0.38),trim=(0.92, 0.87, 0.74),accent=(0.5, 0.38, 0.28))
EAVE=17.0; TOTAL=18.0; FRONT=3  # front edge compass 21deg L=30.6m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,3,0.90,3.96,w=2.2,arch=False,door_at=None)  # edge 0 L=15.1m floor0
panels(b,0,3,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 0 L=15.1m floor1
panels(b,0,3,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 0 L=15.1m floor2
panels(b,0,3,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 0 L=15.1m floor3
panels(b,1,7,0.90,3.96,w=2.2,arch=False,door_at=None)  # edge 1 L=30.6m floor0
panels(b,1,7,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 1 L=30.6m floor1
panels(b,1,7,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 1 L=30.6m floor2
panels(b,1,7,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 1 L=30.6m floor3
panels(b,2,7,0.90,3.96,w=2.2,arch=False,door_at=None)  # edge 2 L=31.1m floor0
panels(b,2,7,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 2 L=31.1m floor1
panels(b,2,7,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 2 L=31.1m floor2
panels(b,2,7,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 2 L=31.1m floor3
panels(b,3,7,0.90,3.96,w=2.2,arch=False,door_at=3)  # edge 3 L=30.6m floor0
panels(b,3,7,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 3 L=30.6m floor1
panels(b,3,7,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 3 L=30.6m floor2
panels(b,3,7,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 3 L=30.6m floor3
panels(b,4,4,0.90,3.96,w=2.2,arch=False,door_at=None)  # edge 4 L=16.0m floor0
panels(b,4,4,5.15,6.80,w=1.15,arch=True,door_at=None)  # edge 4 L=16.0m floor1
panels(b,4,4,9.40,11.05,w=1.15,arch=True,door_at=None)  # edge 4 L=16.0m floor2
panels(b,4,4,13.65,15.30,w=1.15,arch=True,door_at=None)  # edge 4 L=16.0m floor3
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE-0.9,EAVE-0.1,'trim',0.34)
# Independent review (separate agent, tranche7): parapet deck cap + terra-cotta pier/spandrel bands + cornice
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,EAVE-0.85,EAVE-0.2,'trim',0.3)
band2(b,5.4,5.8,'trim',0.16)
band2(b,11.2,11.6,'trim',0.16)
finish(b,EAVE,TOTAL,['4st 100x100ft rust-brown brick off-white terra cotta piers, 20ft bays column/spandrel, flat roof, relieving arches cornice cymatium, light court; photo N/W','Queue footprint 959m2 height 17.9 floors 4 score 140.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
