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
 {'gersId':'1808dee8-3c8d-40cb-895d-3d2e63ed18ca','version':2,
  'outline':[[-123.0627646,44.0466121],[-123.0628892,44.046662],[-123.0629316,44.0466073],[-123.0628826,44.0465877],[-123.0629048,44.0465589],[-123.0628293,44.0465287],[-123.0627646,44.0466121]]},
]
footprints.use(FOOTPRINTS, name='Williams, C. S., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='88001037'; AZ=320
# Williams, C. S., House, Eugene — bespoke manual sculpt, tranche17
# Evidence read/viewed: Tudor English Cottage 1.5st stucco concrete block, L plan dining projecting north octagonal, steep L roof ridge E-W 3 inset gable dormers false half-timber, jerkinhead south leg, south front Garden Ave, 6-light casements pairs, tall stair window east. Photos SW/SE steep roof dormers white stucco
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.34, 0.32, 0.3),trim=(0.4, 0.32, 0.26),accent=(0.25, 0.3, 0.28))
EAVE=3.7; TOTAL=7.8; FRONT=4  # front edge outward normal [-0.48, -0.88], L=6.9m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.54,-0.03,11.44,10.58,EAVE,TOTAL,axis='x',over=0.4,yaw=2.636)  # ridge yaw 151deg, footprint extents 11.4x10.6m
panels(b,0,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=11.4m floor0
panels(b,1,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=6.9m floor0
panels(b,2,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=4.5m floor0
panels(b,3,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=3.6m floor0
panels(b,4,2,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 4 L=6.9m floor0
panels(b,5,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=10.6m floor0
dormer(b,b.cx,b.cy-2.2,4.2,w=1.5,d=1.2,h=1.5,yaw=3.14); dormer(b,b.cx+2.6,b.cy,4.2,w=1.4,d=1.2,h=1.4,yaw=-1.57)  # inset gable dormers S/E seated in slope
b.chimney(-2.5,1.5,8.6)
# Independent review fix (tranche17): inset gable dormers were holes in the steep roof slope; added front gablet dormer over the entrance and arched entry.
gablet(b,FRONT,t=0.5,w=2.2,h0=3.2,h=7.4); arch_front(b,FRONT,t=0.5,w=1.8,h0=0.2,h1=3.1)
finish(b,EAVE,TOTAL,['Tudor English Cottage 1.5st stucco concrete block, L plan dining projecting north octagonal, steep L roof ridge E-W 3 inset gable dormers false half-timber, jerkinhead south leg, south front Garden Ave, 6-light casements pairs, tall stair window east. Photos SW/SE steep roof dormers white stucco', 'Queue footprint 105m2 height 7.680430889129639 floors None score 77.1 front edge 4 extents 11.4x10.6m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
