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
 {'gersId':'b2122389-d638-4f66-8cc8-d655c62bcbaf','version':4,
  'outline':[[-123.02508,44.3013756],[-123.0251642,44.3013742],[-123.0251624,44.3013186],[-123.0249763,44.3013217],[-123.0249795,44.3014177],[-123.0250814,44.3014159],[-123.02508,44.3013756]]},
]
footprints.use(FOOTPRINTS, name='Wigle, Abraham and Mary, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='03000345'; AZ=121
# Wigle, Abraham and Mary, House, Harrisburg — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: c.1860 Gothic Revival T-plan 1.5st side-gable front +1st rear ell, centered front-facing gable wall dormer, recessed porch + recessed balcony, lap/shingle siding, 4/4 sash, chimneys removed; photos front + rear ell
b=B(REF,wall=(0.78, 0.75, 0.68),roof=(0.32, 0.3, 0.28),trim=(0.92, 0.9, 0.85),accent=(0.25, 0.3, 0.28))
EAVE=4.0; TOTAL=7.2; FRONT=3
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,11,8.5,EAVE,TOTAL,axis='y',over=0.35,yaw=0)
panels(b,0,2,1,2.9,w=1.0,arch=False,door_at=None)  # edge 0 L=6.7m floor0
panels(b,1,2,1,2.9,w=1.0,arch=False,door_at=None)  # edge 1 L=6.1m floor0
panels(b,2,5,1,2.9,w=1.0,arch=False,door_at=None)  # edge 2 L=14.8m floor0
panels(b,3,4,1,2.9,w=1.0,arch=False,door_at=2)  # edge 3 L=10.6m floor0
panels(b,4,3,1,2.9,w=1.0,arch=False,door_at=None)  # edge 4 L=8.1m floor0
panels(b,5,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 5 L=4.5m floor0
shed(b,bcx+5.2,bcy,4.2,3.6,4.6,3.4,1,0)  # indep review: 1st rear ell shed roof, was floating gable slab
b.porch(FRONT,width_frac=0.42,h=3.1,depth=1.7)
band(b,3.15,3.5,'trim',0.22)
finish(b,EAVE,TOTAL,['Nomination: c.1860 Gothic Revival T-plan 1.5st side-gable front +1st rear ell, centered front-facing gable wall dormer, recessed porch + recessed balcony, lap/shingle siding, 4/4 sash, chimneys removed; photos front + rear ell', 'Queue footprint 128m2 height 3.911198377609253 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
