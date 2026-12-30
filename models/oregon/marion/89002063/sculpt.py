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
 {'gersId':'f560d228-4015-4834-9cd9-009ce6bf6fc2','version':2,
  'outline':[[-123.024279,44.938422],[-123.024221,44.938411],[-123.024208,44.938449],[-123.024152,44.938439],[-123.02411,44.938559],[-123.024224,44.938579],[-123.024279,44.938422]]},
]
footprints.use(FOOTPRINTS, name='Collins, George, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='89002063'; AZ=175
# Collins, George, House, Salem — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne-Eastlake 2st+full attic daylight basement, 28x55ft, cedar steep 12/12 roof 3 gables brackets dentils, north gable sunburst, east 2st bay chimney, fishscale shingles 2nd/drop siding 1st, brick foundation, north main 1st+2nd porches double doors. Photos north porches/gable, east bay
b=B(REF,wall=(0.76, 0.68, 0.56),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.88, 0.8),accent=(0.25, 0.3, 0.28))
EAVE=6.6; TOTAL=10.8; FRONT=4  # front edge outward normal [0.24, 0.97], L=9.3m
b.walls(1.1,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
gable_prism(b,1.24,2.37,17.98,9.31,EAVE,TOTAL,axis='x',over=0.4,yaw=4.471)  # ridge yaw 256deg, footprint extents 18.0x9.3m
panels(b,0,1,1.95,3.45,w=1.00,arch=False,door_at=None)  # edge 0 L=4.7m floor0
panels(b,0,1,4.70,6.20,w=1.00,arch=False,door_at=None)  # edge 0 L=4.7m floor1
panels(b,1,1,1.95,3.45,w=1.00,arch=False,door_at=None)  # edge 1 L=4.3m floor0
panels(b,1,1,4.70,6.20,w=1.00,arch=False,door_at=None)  # edge 1 L=4.3m floor1
panels(b,2,1,1.95,3.45,w=1.00,arch=False,door_at=None)  # edge 2 L=4.5m floor0
panels(b,2,1,4.70,6.20,w=1.00,arch=False,door_at=None)  # edge 2 L=4.5m floor1
panels(b,3,4,1.95,3.45,w=1.00,arch=False,door_at=None)  # edge 3 L=13.7m floor0
panels(b,3,4,4.70,6.20,w=1.00,arch=False,door_at=None)  # edge 3 L=13.7m floor1
panels(b,4,3,1.95,3.45,w=1.00,arch=False,door_at=1)  # edge 4 L=9.3m floor0
panels(b,4,3,4.70,6.20,w=1.00,arch=False,door_at=None)  # edge 4 L=9.3m floor1
panels(b,5,6,1.95,3.45,w=1.00,arch=False,door_at=None)  # edge 5 L=17.9m floor0
panels(b,5,6,4.70,6.20,w=1.00,arch=False,door_at=None)  # edge 5 L=17.9m floor1
band(b,4.2,4.45,'trim',0.12)  # keyhole ornament course
b.porch(FRONT,width_frac=0.62,h=3.6,depth=1.9); b.porch(FRONT,width_frac=0.62,h=6.4,depth=1.9)  # double front porches (upper slab)
dormer(b,b.cx,b.cy+3.4,7.0,w=2.2,d=1.6,h=2.0,yaw=0)  # north gable sunburst dormer approx
b.chimney(3.5,0,11.4)  # east bay chimney
# Independent review fix (tranche17): double north porches were stacked slabs and east two-story bay/chimney read weakly; added columned porches and bay.
porch_cols(b,FRONT,width_frac=0.62,h=3.6,depth=1.9,ncols=4); bay(b,FRONT,t=0.88,w=2.4,depth=0.9,h0=0.3,h1=6.4); gablet(b,FRONT,t=0.5,w=2.4,h0=6.0,h=10.2)
finish(b,EAVE,TOTAL,['Queen Anne-Eastlake 2st+full attic daylight basement, 28x55ft, cedar steep 12/12 roof 3 gables brackets dentils, north gable sunburst, east 2st bay chimney, fishscale shingles 2nd/drop siding 1st, brick foundation, north main 1st+2nd porches double doors. Photos north porches/gable, east bay', 'Queue footprint 147m2 height 7.025500774383545 floors None score 77.1 front edge 4 extents 18.0x9.3m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
