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
 {'gersId':'2639b595-d41a-4b7d-b9eb-62b7b8451d71','version':2,
  'outline':[[-123.081671,45.217821],[-123.081742,45.217791],[-123.081693,45.217734],[-123.081756,45.217707],[-123.081682,45.21762],[-123.081548,45.217676],[-123.081671,45.217821]]},
]
footprints.use(FOOTPRINTS, name='Hole House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='87000367'; AZ=45
# Hole House, Dayton — bespoke manual sculpt, tranche17
# Evidence read/viewed: Vernacular 1910, irregular 2st 3 bays SE front Ferry, horizontal boards, medium gable boxed eaves returns center hipped, 1/1 sash, L hip porch 5 boxed truncated posts, central door, 37x30ft+18x20 rear addition. Photo front porch/hip-gable
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.4, 0.37),trim=(0.95, 0.93, 0.89),accent=(0.25, 0.3, 0.28))
EAVE=6.0; TOTAL=8.6; FRONT=4  # front edge outward normal [0.51, -0.86], L=12.2m
b.walls(EAVE,mat='wall')
hip_prism(b,0.32,-2.04,16.49,10.74,EAVE,TOTAL,over=0.4,yaw=2.113,ridge_frac=0.45)
panels(b,0,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=6.5m floor0
panels(b,0,2,3.85,5.35,w=1.00,arch=False,door_at=None)  # edge 0 L=6.5m floor1
panels(b,1,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=7.4m floor0
panels(b,1,2,3.85,5.35,w=1.00,arch=False,door_at=None)  # edge 1 L=7.4m floor1
panels(b,2,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=5.8m floor0
panels(b,2,2,3.85,5.35,w=1.00,arch=False,door_at=None)  # edge 2 L=5.8m floor1
panels(b,3,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=11.2m floor0
panels(b,3,3,3.85,5.35,w=1.00,arch=False,door_at=None)  # edge 3 L=11.2m floor1
panels(b,4,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 4 L=12.2m floor0
panels(b,4,3,3.85,5.35,w=1.00,arch=False,door_at=None)  # edge 4 L=12.2m floor1
panels(b,5,6,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=18.7m floor0
panels(b,5,6,3.85,5.35,w=1.00,arch=False,door_at=None)  # edge 5 L=18.7m floor1
b.porch(FRONT,width_frac=0.85,h=3.2,depth=2.0)  # L hip porch front run
b.chimney(0,2,9.3)
# Independent review fix (tranche17): L-shaped hip porch on five boxed posts was one slab; added columned front and side porch runs.
porch_cols(b,FRONT,width_frac=0.85,h=3.2,depth=2.0,ncols=5); porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.7,h=3.2,depth=1.9,ncols=3)
finish(b,EAVE,TOTAL,['Vernacular 1910, irregular 2st 3 bays SE front Ferry, horizontal boards, medium gable boxed eaves returns center hipped, 1/1 sash, L hip porch 5 boxed truncated posts, central door, 37x30ft+18x20 rear addition. Photo front porch/hip-gable', 'Queue footprint 187m2 height 4.8850226402282715 floors None score 76.9 front edge 4 extents 16.5x10.7m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
