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
 {'gersId':'49bfbc84-0883-43ed-a235-bd2c58c74744','version':4,
  'outline':[[-121.1839633,45.597913],[-121.1840323,45.5979537],[-121.1840746,45.5979186],[-121.1840056,45.5978779],[-121.1839633,45.597913]]},
]
footprints.use(FOOTPRINTS, name='Fulton--Taylor House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='93000920'; AZ=85
# Fulton--Taylor House, The Dalles — bespoke manual sculpt, tranche17
# Evidence read/viewed: Vernacular Gothic/Craftsman T plan: front west 1.5st 31x16ft side gable 25x7 porch shed dormer, rear 1st ell 32x16 gable side porch south, clapboard transom/sidelights. Photos west front porch/dormer, rear gable/side porch
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.4, 0.37, 0.34),trim=(0.96, 0.94, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=4.6; TOTAL=7.8; FRONT=1  # front edge outward normal [-0.76, 0.65], L=5.1m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.87,0.06,6.62,4.78,EAVE,TOTAL,axis='x',over=0.4,yaw=2.445)  # ridge yaw 140deg, footprint extents 7.0x5.1m
panels(b,0,3,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 0 L=7.0m floor0
panels(b,1,2,0.85,2.55,w=1.00,arch=False,door_at=1)  # edge 1 L=5.1m floor0
panels(b,2,3,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 2 L=7.0m floor0
panels(b,3,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 3 L=5.1m floor0
b.porch(FRONT,width_frac=0.8,h=3.0,depth=1.8)  # west front porch
dormer(b,b.cx-2.0,b.cy,5.2,w=2.4,d=1.4,h=1.4,yaw=1.57)  # shed dormer
# Independent review fix (tranche17): west front porch/shed dormer were floating slabs on the fragment footprint; added columned porch and dormer mass. Still held as fragment.
porch_cols(b,FRONT,width_frac=0.85,h=3.0,depth=1.8,ncols=3); gablet(b,FRONT,t=0.5,w=1.8,h0=4.2,h=7.4)
finish(b,EAVE,TOTAL,['Vernacular Gothic/Craftsman T plan: front west 1.5st 31x16ft side gable 25x7 porch shed dormer, rear 1st ell 32x16 gable side porch south, clapboard transom/sidelights. Photos west front porch/dormer, rear gable/side porch', 'Queue footprint 36m2 height 7.555285453796387 floors None score 76.6 front edge 1 extents 7.0x5.1m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint only 36m2/8.7x8.4m fragment vs T-plan house front 31x16ft + rear ell 32x16ft (~93m2 excl porches); needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
