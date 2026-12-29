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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='87001498'; AZ=320
# Broetje, John F. and John H., House, Oak Grove — bespoke manual sculpt, tranche17
# Evidence read/viewed: Queen Anne vernacular farmhouse 1890, 2st frame intersecting gable, drop siding 1st/staggered shingles 2nd, south full porch hip roof tapered columns, polygonal bay+gabled above, east 2 gabled volumes+recessed porch, dominant 4-story water tower north end 1909 battered shingled top. Photos south porch/gable, west tower
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.36, 0.34, 0.32),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=6.4; TOTAL=9.8; FRONT=5  # front edge outward normal [0.02, -1.0], L=12.6m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.28,-1.36,37.88,22.91,EAVE,TOTAL,axis='x',over=0.4,yaw=0.016)  # ridge yaw 1deg, footprint extents 37.9x22.9m
panels(b,0,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 0 L=5.5m floor0
panels(b,0,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 0 L=5.5m floor1
panels(b,1,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=9.0m floor0
panels(b,1,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 1 L=9.0m floor1
panels(b,3,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=3.9m floor0
panels(b,3,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 3 L=3.9m floor1
panels(b,4,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 4 L=4.0m floor0
panels(b,4,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 4 L=4.0m floor1
panels(b,5,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 5 L=12.6m floor0
panels(b,5,3,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 5 L=12.6m floor1
panels(b,6,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 6 L=4.5m floor0
panels(b,6,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 6 L=4.5m floor1
panels(b,10,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 10 L=6.3m floor0
panels(b,10,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 10 L=6.3m floor1
panels(b,12,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 12 L=2.7m floor0
panels(b,12,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 12 L=2.7m floor1
panels(b,13,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 13 L=8.7m floor0
panels(b,13,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 13 L=8.7m floor1
panels(b,14,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 14 L=2.7m floor0
panels(b,14,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 14 L=2.7m floor1
panels(b,16,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 16 L=5.5m floor0
panels(b,16,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 16 L=5.5m floor1
panels(b,18,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 18 L=4.5m floor0
panels(b,18,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 18 L=4.5m floor1
panels(b,20,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 20 L=3.7m floor0
panels(b,20,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 20 L=3.7m floor1
panels(b,23,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 23 L=8.2m floor0
panels(b,23,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 23 L=8.2m floor1
panels(b,24,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 24 L=2.6m floor0
panels(b,24,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 24 L=2.6m floor1
panels(b,26,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 26 L=6.9m floor0
panels(b,26,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 26 L=6.9m floor1
panels(b,27,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 27 L=5.8m floor0
panels(b,27,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 27 L=5.8m floor1
panels(b,28,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 28 L=3.9m floor0
panels(b,28,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 28 L=3.9m floor1
panels(b,30,1,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 30 L=5.2m floor0
panels(b,30,1,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 30 L=5.2m floor1
panels(b,31,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 31 L=10.7m floor0
panels(b,31,3,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 31 L=10.7m floor1
panels(b,32,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 32 L=9.0m floor0
panels(b,32,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 32 L=9.0m floor1
panels(b,34,2,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 34 L=5.5m floor0
panels(b,34,2,4.05,5.55,w=1.00,arch=False,door_at=None)  # edge 34 L=5.5m floor1
band(b,3.3,3.55,'trim',0.10)  # drop/shingle break
b.porch(FRONT,width_frac=0.7,h=3.2,depth=2.1)  # south full porch
tx=b.cx+2.0; ty=max(p[1] for p in b.pts)-2.4; b.box('wall',tx,ty,0,12.6,4.4,4.4); hip_prism(b,tx,ty,4.8,4.8,12.6,14.0,over=0.2)  # 4st water tower north end approx
# Independent review fix (tranche17): four-story water tower was a token box behind the merged footprint; enlarged battered tower mass and columned south porch. Still held for rematch/split.
tx=b.cx+2.0; ty=max(p[1] for p in b.pts)-2.4; b.box('wall',tx,ty,0,13.4,5.0,5.0); hip_prism(b,tx,ty,5.6,5.6,13.4,15.2,over=0.25); porch_cols(b,FRONT,width_frac=0.7,h=3.2,depth=2.1,ncols=5); bay(b,FRONT,t=0.82,w=2.6,depth=0.9,h0=0.3,h1=6.2)
finish(b,EAVE,TOTAL,['Queen Anne vernacular farmhouse 1890, 2st frame intersecting gable, drop siding 1st/staggered shingles 2nd, south full porch hip roof tapered columns, polygonal bay+gabled above, east 2 gabled volumes+recessed porch, dominant 4-story water tower north end 1909 battered shingled top. Photos south porch/gable, west tower', 'Queue footprint 476m2 height None floors None score 77.0 front edge 5 extents 37.9x22.9m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 476m2/37.9x23.4m far oversize vs 2st house+tower; merges adjacent mass/winery-era building, needs rematch/split',mismatch='footprint-oversize-merged',az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
