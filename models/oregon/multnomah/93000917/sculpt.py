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
 {'gersId':'a65c4997-5765-4b44-896d-14db084515c6','version':2,
  'outline':[[-122.6936286,45.5118639],[-122.6936039,45.5119104],[-122.6936462,45.5119223],[-122.693628,45.5119569],[-122.6937715,45.5119953],[-122.6938365,45.5118756],[-122.6936902,45.5118363],[-122.6936694,45.5118749],[-122.6936286,45.5118639]]},
]
footprints.use(FOOTPRINTS, name='Long, A. G., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='93000917'; AZ=95
# Long, A. G., House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Colonial Revival 1908, 2.5st+basement, 35x42ft rectangular +1st east porch, large hip roof 4 dormers (1 gable 3 hip), modillions, stone exterior chimney north, weatherboard, multi-pane sash, east front central flat-roof porch boxed columns triplets, tripartite oriel above porch. Photos east front gable dormer, north stone chimney
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.38, 0.36, 0.34),trim=(0.95, 0.94, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=6.9; TOTAL=9.8; FRONT=0  # front edge outward normal [0.94, -0.35], L=5.5m
b.walls(EAVE,mat='wall')
hip_prism(b,-2.53,1.15,12.22,13.42,EAVE,TOTAL,over=0.4,yaw=-1.937,ridge_frac=0.45)
panels(b,0,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 0 L=5.5m floor0
panels(b,0,3,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 0 L=5.5m floor1
panels(b,1,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=3.6m floor0
panels(b,1,1,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 1 L=3.6m floor1
panels(b,2,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=4.1m floor0
panels(b,2,1,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 2 L=4.1m floor1
panels(b,3,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=12.0m floor0
panels(b,3,3,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 3 L=12.0m floor1
panels(b,4,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=14.2m floor0
panels(b,4,4,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 4 L=14.2m floor1
panels(b,5,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 5 L=12.2m floor0
panels(b,5,3,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 5 L=12.2m floor1
panels(b,6,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=4.6m floor0
panels(b,6,1,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 6 L=4.6m floor1
panels(b,7,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 7 L=3.4m floor0
panels(b,7,1,4.30,5.80,w=1.00,arch=False,door_at=None)  # edge 7 L=3.4m floor1
b.porch(FRONT,width_frac=0.36,h=3.2,depth=2.0)  # central flat porch
dormer(b,b.cx+4.6,b.cy,7.4,w=2.4,d=1.8,h=1.9,yaw=-1.57)  # front gable dormer
dormer(b,b.cx,b.cy+4.4,7.4,w=1.6,d=1.4,h=1.5,yaw=0); dormer(b,b.cx,b.cy-4.4,7.4,w=1.6,d=1.4,h=1.5,yaw=3.14)  # hip dormers approx
b.box('stone',b.cx,b.cy+6.2,0,10.6,1.4,1.0)  # north stone chimney
# Independent review fix (tranche17): east flat-roof porch was a slab on two posts and the tripartite oriel above it was absent; added triplet-column porch and oriel bay.
porch_cols(b,FRONT,width_frac=0.75,h=3.2,depth=2.0,ncols=4); bay(b,FRONT,t=0.5,w=3.2,depth=0.8,h0=3.5,h1=6.7)
finish(b,EAVE,TOTAL,['Colonial Revival 1908, 2.5st+basement, 35x42ft rectangular +1st east porch, large hip roof 4 dormers (1 gable 3 hip), modillions, stone exterior chimney north, weatherboard, multi-pane sash, east front central flat-roof porch boxed columns triplets, tripartite oriel above porch. Photos east front gable dormer, north stone chimney', 'Queue footprint 192m2 height 7.265072822570801 floors 3 score 77.3 front edge 0 extents 12.2x13.4m'],['Footprint 192m2 vs 35x42ft main block 137m2 includes porch/deck extents; modelled on footprint', 'Unseen elevations undocumented'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
