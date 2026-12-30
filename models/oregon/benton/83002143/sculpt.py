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
 {'gersId':'80be9b58-e06e-49ec-be77-49b905df5736','version':2,
  'outline':[[-123.2603337,44.5683635],[-123.2602768,44.5683488],[-123.2602318,44.5684376],[-123.260252,44.5684428],[-123.2602365,44.5684734],[-123.2603242,44.568496],[-123.2603252,44.5684941],[-123.2603912,44.5685111],[-123.2604298,44.568435],[-123.2603773,44.5684215],[-123.2603964,44.5683838],[-123.2603318,44.5683672],[-123.2603337,44.5683635]]},
]
footprints.use(FOOTPRINTS, name='Woodward, Elias, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='83002143'; AZ=95
# Woodward, Elias, House, Corvallis — bespoke manual sculpt, tranche17
# Evidence read/viewed: Rural Gothic 1871, 2st plank L plan main 20x40ft long N-S east principal, kitchen ell west north, steep gable ridge long axis cross gable south wing, wall dormer over front porch shed dormer, gabled 2st bay south, weatherboards, scalloped vergeboards east gable, bracketed bay, delicate front porch columns, brick chimneys/foundation. Photos east porch dormer bay
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.4, 0.37, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=5.8; TOTAL=9.4; FRONT=1  # front edge outward normal [0.94, -0.34], L=10.4m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.58,0.56,13.49,12.93,EAVE,TOTAL,axis='x',over=0.4,yaw=2.793)  # ridge yaw 160deg, footprint extents 13.5x12.9m
panels(b,0,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=4.8m floor0
panels(b,0,1,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 0 L=4.8m floor1
panels(b,1,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 1 L=10.4m floor0
panels(b,1,3,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 1 L=10.4m floor1
panels(b,3,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=3.6m floor0
panels(b,3,1,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 3 L=3.6m floor1
panels(b,4,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=7.4m floor0
panels(b,4,2,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 4 L=7.4m floor1
panels(b,5,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=5.6m floor0
panels(b,5,2,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 5 L=5.6m floor1
panels(b,6,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=9.0m floor0
panels(b,6,3,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 6 L=9.0m floor1
panels(b,7,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=4.4m floor0
panels(b,7,1,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 7 L=4.4m floor1
panels(b,8,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 8 L=4.4m floor0
panels(b,8,1,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 8 L=4.4m floor1
panels(b,9,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 9 L=5.4m floor0
panels(b,9,2,3.75,5.25,w=1.00,arch=False,door_at=None)  # edge 9 L=5.4m floor1
b.porch(FRONT,width_frac=0.42,h=3.2,depth=1.9)  # front porch
dormer(b,b.cx+3.4,b.cy,6.4,w=1.8,d=1.5,h=1.9,yaw=-1.57)  # gable wall dormer over porch
b.chimney(-1,3,10.2); b.chimney(-1,-3,10.2)
# Independent review fix (tranche17): delicate front porch, wall dormer and gabled south bay were a slab/box; added columned porch, bay and gablet.
porch_cols(b,FRONT,width_frac=0.42,h=3.2,depth=1.9,ncols=3); bay(b,FRONT,t=0.85,w=2.6,depth=0.9,h0=0.3,h1=5.6); gablet(b,FRONT,t=0.42,w=2.0,h0=5.2,h=9.2)
finish(b,EAVE,TOTAL,['Rural Gothic 1871, 2st plank L plan main 20x40ft long N-S east principal, kitchen ell west north, steep gable ridge long axis cross gable south wing, wall dormer over front porch shed dormer, gabled 2st bay south, weatherboards, scalloped vergeboards east gable, bracketed bay, delicate front porch columns, brick chimneys/foundation. Photos east porch dormer bay', 'Queue footprint 176m2 height 4.839049339294434 floors None score 76.8 front edge 1 extents 13.5x12.9m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
