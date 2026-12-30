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
 {'gersId':'69ddcec4-e3ff-4f95-957f-51200e96a562','version':2,
  'outline':[[-122.8895905,45.4888627],[-122.889748,45.4888609],[-122.8897476,45.4888468],[-122.8897572,45.4888467],[-122.8897544,45.4887293],[-122.8896535,45.4887304],[-122.8896547,45.4887815],[-122.8895886,45.4887822],[-122.8895905,45.4888627]]},
]
footprints.use(FOOTPRINTS, name='Masters, Andrew Jackson and Sarah Jane, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='15000615'; AZ=175
# Masters, Andrew Jackson and Sarah Jane, House, Aloha — bespoke manual sculpt, tranche17
# Evidence read/viewed: Classical Revival 1854, 2st symmetrical north front, wide hipped porch entire front 4 turned posts, paired windows, central door sidelights, low-pitched side-gable roof boxed eaves returns composition shingles, wood lap siding, 1st south ell gabled, interior brick chimneys. Photos PDF not digitized; embedded Figures 8-11 in Text
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.36, 0.34, 0.32),trim=(0.96, 0.95, 0.92),accent=(0.25, 0.3, 0.28))
EAVE=6.2; TOTAL=8.2; FRONT=0  # front edge outward normal [-0.02, 1.0], L=12.3m
b.walls(EAVE,mat='wall')
gable_prism(b,0.28,-1.71,13.04,14.54,EAVE,TOTAL,axis='x',over=0.4,yaw=-3.125)  # ridge yaw -179deg, footprint extents 13.0x14.5m
panels(b,0,5,0.85,2.35,w=1.00,arch=False,door_at=2)  # edge 0 L=12.3m floor0
panels(b,0,5,3.95,5.45,w=1.00,arch=False,door_at=None)  # edge 0 L=12.3m floor1
panels(b,3,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=13.0m floor0
panels(b,3,4,3.95,5.45,w=1.00,arch=False,door_at=None)  # edge 3 L=13.0m floor1
panels(b,4,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=7.9m floor0
panels(b,4,3,3.95,5.45,w=1.00,arch=False,door_at=None)  # edge 4 L=7.9m floor1
panels(b,5,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=5.6m floor0
panels(b,5,2,3.95,5.45,w=1.00,arch=False,door_at=None)  # edge 5 L=5.6m floor1
panels(b,6,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=5.2m floor0
panels(b,6,2,3.95,5.45,w=1.00,arch=False,door_at=None)  # edge 6 L=5.2m floor1
panels(b,7,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=8.9m floor0
panels(b,7,3,3.95,5.45,w=1.00,arch=False,door_at=None)  # edge 7 L=8.9m floor1
b.porch(FRONT,width_frac=0.92,h=3.1,depth=2.2)  # full-width hipped porch approx
b.chimney(-3.5,0,9.0); b.chimney(3.5,0,9.0)  # interior brick chimneys near ridge
# Independent review fix (tranche17): full-width hipped front porch (embedded Photos 1-3) was a post-less slab; rebuilt on four turned posts with rail.
porch_cols(b,FRONT,width_frac=0.92,h=3.1,depth=2.2,ncols=4)
finish(b,EAVE,TOTAL,['Classical Revival 1854, 2st symmetrical north front, wide hipped porch entire front 4 turned posts, paired windows, central door sidelights, low-pitched side-gable roof boxed eaves returns composition shingles, wood lap siding, 1st south ell gabled, interior brick chimneys. Photos PDF not digitized; embedded Figures 8-11 in Text', 'Queue footprint 160m2 height 4.667306423187256 floors None score 77.3 front edge 0 extents 13.0x14.5m', 'EMBEDDED-PHOTO: Photos PDF not digitized (placeholder page viewed); Figures 8-11 embedded in Text PDF'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
