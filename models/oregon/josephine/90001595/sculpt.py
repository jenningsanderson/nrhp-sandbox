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
 {'gersId':'3ad2451a-0cd1-49b5-ba2d-b54890028fdd','version':2,
  'outline':[[-123.318947,42.4470618],[-123.3190194,42.4470635],[-123.3190223,42.4469943],[-123.3189741,42.4469932],[-123.3189784,42.4468923],[-123.3188541,42.4468895],[-123.3188456,42.4470892],[-123.3189458,42.4470915],[-123.318947,42.4470618]]},
]
footprints.use(FOOTPRINTS, name='Fetzner, Joseph, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90001595'; AZ=55
# Fetzner, Joseph, House, Grants Pass — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne-Eastlake cottage 1894, 1.5st rectangular 67x28ft brick perimeter foundation, shiplap/drop siding, west bay 2 large windows diagonal door pent hood brackets, wrap veranda brick columns spindle/scroll, multi-level hip shake roof 3 hip dormers 2 corbie chimneys Swedish gambrel to north gable, casement half-story. Photos historic veranda/hip, gambrel side
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.44, 0.4, 0.36),trim=(0.95, 0.93, 0.89),accent=(0.25, 0.3, 0.28))
EAVE=4.2; TOTAL=7.4; FRONT=3  # front edge outward normal [-1.0, 0.03], L=11.2m
b.walls(0.8,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
hip_prism(b,0.99,-2.64,19.45,12.48,EAVE,TOTAL,over=0.4,yaw=1.539,ridge_frac=0.45)
panels(b,0,2,1.65,3.55,w=1.00,arch=False,door_at=None)  # edge 0 L=6.0m floor0
panels(b,1,2,1.65,3.55,w=1.00,arch=False,door_at=None)  # edge 1 L=7.7m floor0
panels(b,2,1,1.65,3.55,w=1.00,arch=False,door_at=None)  # edge 2 L=4.0m floor0
panels(b,3,3,1.65,3.55,w=1.00,arch=False,door_at=1)  # edge 3 L=11.2m floor0
panels(b,4,3,1.65,3.55,w=1.00,arch=False,door_at=None)  # edge 4 L=10.2m floor0
panels(b,5,6,1.65,3.55,w=1.00,arch=False,door_at=None)  # edge 5 L=22.1m floor0
panels(b,6,2,1.65,3.55,w=1.00,arch=False,door_at=None)  # edge 6 L=8.2m floor0
panels(b,7,1,1.65,3.55,w=1.00,arch=False,door_at=None)  # edge 7 L=3.3m floor0
b.porch(FRONT,width_frac=0.8,h=3.3,depth=2.1)  # wrap veranda front run
dormer(b,b.cx-3.4,b.cy+2.0,5.0,w=1.7,d=1.4,h=1.5,yaw=1.57); dormer(b,b.cx,b.cy-3.4,5.0,w=1.7,d=1.4,h=1.5,yaw=3.14)  # hip dormers
b.chimney(-2,3,8.2); b.chimney(2,-3,8.2)  # corbie-capped chimneys
# Independent review fix (tranche17): wrap veranda on brick columns and hip dormers were a slab/tiny boxes; added columned veranda runs and west bay.
porch_cols(b,FRONT,width_frac=0.85,h=3.3,depth=2.1,ncols=4); porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.7,h=3.3,depth=1.9,ncols=3); bay(b,FRONT,t=0.2,w=2.6,depth=0.9,h0=0.3,h1=4.0)
finish(b,EAVE,TOTAL,['Queen Anne-Eastlake cottage 1894, 1.5st rectangular 67x28ft brick perimeter foundation, shiplap/drop siding, west bay 2 large windows diagonal door pent hood brackets, wrap veranda brick columns spindle/scroll, multi-level hip shake roof 3 hip dormers 2 corbie chimneys Swedish gambrel to north gable, casement half-story. Photos historic veranda/hip, gambrel side', 'Queue footprint 251m2 height 3.4262256622314453 floors None score 76.7 front edge 3 extents 22.1x14.2m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
