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
 {'gersId':'3078f2b6-b4a9-49b5-a5cc-952b1712f9d5','version':1,
  'outline':[[-122.6897097,45.5240978],[-122.6897466,45.5240974],[-122.689745,45.5240297],[-122.6897117,45.5240301],[-122.6897102,45.5239652],[-122.6896579,45.5239658],[-122.6896573,45.5239394],[-122.6895918,45.5239401],[-122.689592,45.5239492],[-122.6895095,45.5239501],[-122.6895061,45.5239402],[-122.6894469,45.523941],[-122.6894473,45.5239534],[-122.6893735,45.5239544],[-122.6893751,45.5240137],[-122.6894024,45.5240133],[-122.689403,45.5240373],[-122.6894194,45.5240371],[-122.6894213,45.5241091],[-122.689401,45.5241094],[-122.6894026,45.5241726],[-122.6894517,45.5241719],[-122.689452,45.5241825],[-122.6895124,45.5241818],[-122.6895122,45.5241713],[-122.6896249,45.52417],[-122.6896245,45.5241547],[-122.689711,45.5241537],[-122.6897097,45.5240978]]},
]
footprints.use(FOOTPRINTS, name='Williams, George H., Townhouses')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84003097'; AZ=121
# Williams, George H., Townhouses, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2.5st 3-unit Victorian townhouses 75ft square shiplap, steep hip dormers truncated hips, 2st polygonal/square bays end units, center recessed tower truncated gable, porches chamfered posts; photos E front + south, front + Davis side
b=B(REF,wall=(0.72, 0.68, 0.58),roof=(0.34, 0.32, 0.3),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.3, 0.28))
EAVE=8.6; TOTAL=14.0; FRONT=17
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 0 L=2.9m floor0
panels(b,0,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 0 L=2.9m floor1
panels(b,1,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 1 L=7.5m floor0
panels(b,1,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 1 L=7.5m floor1
panels(b,2,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 2 L=2.6m floor0
panels(b,2,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 2 L=2.6m floor1
panels(b,3,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 3 L=7.2m floor0
panels(b,3,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 3 L=7.2m floor1
panels(b,4,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 4 L=4.1m floor0
panels(b,4,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 4 L=4.1m floor1
panels(b,5,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 5 L=2.9m floor0
panels(b,5,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 5 L=2.9m floor1
panels(b,6,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 6 L=5.1m floor0
panels(b,6,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 6 L=5.1m floor1
panels(b,8,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 8 L=6.4m floor0
panels(b,8,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 8 L=6.4m floor1
panels(b,10,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 10 L=4.6m floor0
panels(b,10,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 10 L=4.6m floor1
panels(b,12,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 12 L=5.8m floor0
panels(b,12,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 12 L=5.8m floor1
panels(b,13,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 13 L=6.6m floor0
panels(b,13,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 13 L=6.6m floor1
panels(b,15,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 15 L=2.7m floor0
panels(b,15,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 15 L=2.7m floor1
panels(b,17,3,1.6,3.8,w=1.1,arch=False,door_at=1)  # edge 17 L=8.0m floor0
panels(b,17,3,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 17 L=8.0m floor1
panels(b,19,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 19 L=7.0m floor0
panels(b,19,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 19 L=7.0m floor1
panels(b,20,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 20 L=3.8m floor0
panels(b,20,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 20 L=3.8m floor1
panels(b,22,1,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 22 L=4.7m floor0
panels(b,22,1,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 22 L=4.7m floor1
panels(b,24,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 24 L=8.8m floor0
panels(b,24,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 24 L=8.8m floor1
panels(b,26,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 26 L=6.7m floor0
panels(b,26,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 26 L=6.7m floor1
panels(b,27,2,1.6,3.8,w=1.1,arch=False,door_at=None)  # edge 27 L=6.2m floor0
panels(b,27,2,5.2,7.6,w=1.1,arch=False,door_at=None)  # edge 27 L=6.2m floor1
band(b,4.5,4.8,'trim',0.14); band(b,8.2,8.6,'trim',0.2)
for dy in (-8,0,8): dormer(b,bcx+11.5,bcy+dy,9.2,w=1.4,d=1.3,h=1.7,yaw=1.57)
for e in (13,17,19): b.porch(e,width_frac=0.75,h=4.2,depth=1.8)
b.box('wall',bcx+12.2,bcy,0,11.2,2.2,4.5); gable_prism(b,bcx+12.2,bcy,2.6,4.9,11.2,13.4,axis='y',over=0.25)
# Independent review fix: steep hip was a huge flat slab overshooting the 75 ft townhouse block and the center tower was an uncapped slab; hip rebuilt footprint-following and tower given its truncated-gable cap.
finish(b,EAVE,TOTAL,['Nomination: 2.5st 3-unit Victorian townhouses 75ft square shiplap, steep hip dormers truncated hips, 2st polygonal/square bays end units, center recessed tower truncated gable, porches chamfered posts; photos E front + south, front + Davis side', 'Queue footprint 611m2 height 13.3 floors None score 130.0 front edge 17'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
