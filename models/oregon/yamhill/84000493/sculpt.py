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
 {'gersId':'740c53ac-00ad-419a-8aba-87f5c535d1f8','version':2,
  'outline':[[-122.972377,45.303333],[-122.972377,45.303422],[-122.972572,45.303422],[-122.972572,45.303333],[-122.972377,45.303333]]},
]
footprints.use(FOOTPRINTS, name='Smith, John T., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='84000493'; AZ=85
# Smith, John T., House, Newberg — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne Cottage 1904, 1.5st frame E-W axis west front College, U porch front within rectangular foundation turned posts, main roof 1:1 pitch gables N/S/E cedar shingles, siding, 2 brick chimneys, tile foundation. Photos west porch/gable chimney, south gable
b=B(REF,wall=(0.78, 0.7, 0.6),roof=(0.42, 0.39, 0.36),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.3, 0.28))
EAVE=4.6; TOTAL=8.4; FRONT=2  # front edge outward normal [-1.0, -0.0], L=9.8m
b.walls(EAVE,mat='wall')
gable_prism(b,-1.53,0.98,14.35,9.25,EAVE,TOTAL,axis='x',over=0.4,yaw=3.142)  # ridge yaw 180deg, footprint extents 15.3x9.8m
panels(b,0,3,0.85,2.65,w=1.00,arch=False,door_at=None)  # edge 0 L=9.8m floor0
panels(b,1,5,0.85,2.65,w=1.00,arch=False,door_at=None)  # edge 1 L=15.3m floor0
panels(b,2,3,0.85,2.65,w=1.00,arch=False,door_at=1)  # edge 2 L=9.8m floor0
panels(b,3,5,0.85,2.65,w=1.00,arch=False,door_at=None)  # edge 3 L=15.3m floor0
b.porch(FRONT,width_frac=0.85,h=3.2,depth=2.0)  # U front porch west run
dormer(b,b.cx-3.6,b.cy,5.4,w=2.2,d=1.6,h=1.9,yaw=1.57)  # front gable approx
b.chimney(1.5,0.5,9.2); b.chimney(-2.5,0,9.2)
# Independent review fix (tranche17): U-shaped front porch within the foundation was one slab; added columned front/side runs and front gablet.
porch_cols(b,FRONT,width_frac=0.85,h=3.2,depth=2.0,ncols=4); porch_cols(b,(FRONT+1)%len(b.edges()),width_frac=0.65,h=3.2,depth=1.8,ncols=3); gablet(b,FRONT,t=0.5,w=2.6,h0=4.2,h=8.2)
finish(b,EAVE,TOTAL,['Queen Anne Cottage 1904, 1.5st frame E-W axis west front College, U porch front within rectangular foundation turned posts, main roof 1:1 pitch gables N/S/E cedar shingles, siding, 2 brick chimneys, tile foundation. Photos west porch/gable chimney, south gable', 'Queue footprint 151m2 height 5.272306442260742 floors None score 76.7 front edge 2 extents 15.3x9.8m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
