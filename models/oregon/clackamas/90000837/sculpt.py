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
 {'gersId':'16290898-714b-4138-abc4-03568825d30b','version':2,
  'outline':[[-122.6703134,45.4091101],[-122.6704399,45.4091082],[-122.6704371,45.409015],[-122.6704184,45.4090153],[-122.670418,45.4090047],[-122.6703219,45.4090059],[-122.6703223,45.4090166],[-122.6703106,45.4090168],[-122.6703134,45.4091101]]},
]
footprints.use(FOOTPRINTS, name='Mathieson--Worthington House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90000837'; AZ=170
# Mathieson--Worthington House, Lake Oswego — bespoke manual sculpt, tranche17
# Evidence read/viewed: Vernacular 1884, 2st rectangular shiplap single-wall, raised concrete/parged brick basement, north front McVey, encircling 2nd-story veranda turned posts Eastlake brackets balusters wide overhanging roof mirrored 1st porch concrete piers, shallow full-height side attachments, double-hung plain surrounds egg-and-dart front door. Photos north double veranda/gable, south stair veranda
b=B(REF,wall=(0.84, 0.79, 0.69),roof=(0.42, 0.38, 0.34),trim=(0.94, 0.91, 0.85),accent=(0.25, 0.3, 0.28))
EAVE=6.2; TOTAL=8.6; FRONT=0  # front edge outward normal [-0.02, 1.0], L=9.9m
b.walls(0.7,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
gable_prism(b,-0.70,1.37,9.89,8.50,EAVE,TOTAL,axis='x',over=0.4,yaw=1.592)  # ridge yaw 91deg, footprint extents 11.5x9.9m
panels(b,0,3,1.55,3.15,w=1.00,arch=False,door_at=1)  # edge 0 L=9.9m floor0
panels(b,0,3,5.05,6.65,w=1.00,arch=False,door_at=None)  # edge 0 L=9.9m floor1
panels(b,1,3,1.55,3.15,w=1.00,arch=False,door_at=None)  # edge 1 L=10.3m floor0
panels(b,1,3,5.05,6.65,w=1.00,arch=False,door_at=None)  # edge 1 L=10.3m floor1
panels(b,4,2,1.55,3.15,w=1.00,arch=False,door_at=None)  # edge 4 L=7.5m floor0
panels(b,4,2,5.05,6.65,w=1.00,arch=False,door_at=None)  # edge 4 L=7.5m floor1
panels(b,7,3,1.55,3.15,w=1.00,arch=False,door_at=None)  # edge 7 L=10.3m floor0
panels(b,7,3,5.05,6.65,w=1.00,arch=False,door_at=None)  # edge 7 L=10.3m floor1
b.porch(FRONT,width_frac=0.95,h=3.2,depth=1.7)  # mirrored first-level veranda
b.porch(FRONT,width_frac=0.95,h=6.1,depth=1.7)  # encircling second-story veranda front run
band(b,3.15,3.4,'trim',0.10)  # veranda floor band
# Independent review fix (tranche17): encircling two-story veranda was stacked slabs without posts/rails; rebuilt both levels on turned posts with rails.
porch_cols(b,FRONT,width_frac=0.95,h=3.2,depth=1.7,ncols=6); porch_cols(b,FRONT,width_frac=0.95,h=6.1,depth=1.7,ncols=6); porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.8,h=6.1,depth=1.6,ncols=4)
finish(b,EAVE,TOTAL,['Vernacular 1884, 2st rectangular shiplap single-wall, raised concrete/parged brick basement, north front McVey, encircling 2nd-story veranda turned posts Eastlake brackets balusters wide overhanging roof mirrored 1st porch concrete piers, shallow full-height side attachments, double-hung plain surrounds egg-and-dart front door. Photos north double veranda/gable, south stair veranda', 'Queue footprint Nonem2 height None floors None score 76.5 front edge 0 extents 11.5x9.9m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
