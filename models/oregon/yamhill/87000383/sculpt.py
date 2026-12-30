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
 {'gersId':'dc3a7c6d-95c8-41d3-a17e-d8337efc027a','version':2,
  'outline':[[-123.0777888,45.220527],[-123.0779128,45.22046],[-123.077792,45.2203492],[-123.077668,45.2204163],[-123.0777888,45.220527]]},
]
footprints.use(FOOTPRINTS, name='Londershausen House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='87000383'; AZ=160
# Londershausen House, Dayton — bespoke manual sculpt, tranche17
# Evidence read/viewed: Craftsman Bungalow 1921, rectangular 1.5st (photo 2st front) 34x36ft 3 bays, horizontal tongue-groove siding, gable boxed eaves, shed dormers front/rear (photo diamond window), 4/4 sash grouped threes, entry sidelights, front porch 4 turned columns. Photo front porch/diamond/gable
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.36, 0.34, 0.32),trim=(0.96, 0.94, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=5.6; TOTAL=8.4; FRONT=0  # front edge outward normal [-0.61, 0.8], L=12.2m
b.walls(EAVE,mat='wall')
gable_prism(b,-0.03,-1.96,14.01,11.01,EAVE,TOTAL,axis='x',over=0.4,yaw=-0.913)  # ridge yaw -52deg, footprint extents 14.0x11.0m
panels(b,0,3,0.85,2.35,w=1.00,arch=False,door_at=1)  # edge 0 L=12.2m floor0
panels(b,0,3,3.65,5.15,w=1.00,arch=False,door_at=None)  # edge 0 L=12.2m floor1
panels(b,1,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 1 L=15.5m floor0
panels(b,1,4,3.65,5.15,w=1.00,arch=False,door_at=None)  # edge 1 L=15.5m floor1
panels(b,2,3,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 2 L=12.2m floor0
panels(b,2,3,3.65,5.15,w=1.00,arch=False,door_at=None)  # edge 2 L=12.2m floor1
panels(b,3,4,0.85,2.35,w=1.00,arch=False,door_at=None)  # edge 3 L=15.5m floor0
panels(b,3,4,3.65,5.15,w=1.00,arch=False,door_at=None)  # edge 3 L=15.5m floor1
b.porch(FRONT,width_frac=0.8,h=3.1,depth=2.0)  # front porch turned columns
dormer(b,b.cx,b.cy+3.0,6.2,w=1.6,d=1.3,h=1.4,yaw=0)  # shed/diamond dormer approx
# Independent review fix (tranche17): front porch turned columns and wide shed dormer were a slab and a roof hole; added four-column porch and shed dormer mass.
porch_cols(b,FRONT,width_frac=0.8,h=3.1,depth=2.0,ncols=4); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); b.box('wall',(a[0]+c[0])/2-n[0]*1.2,(a[1]+c[1])/2-n[1]*1.2,5.9,7.5,4.6,1.8,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
finish(b,EAVE,TOTAL,['Craftsman Bungalow 1921, rectangular 1.5st (photo 2st front) 34x36ft 3 bays, horizontal tongue-groove siding, gable boxed eaves, shed dormers front/rear (photo diamond window), 4/4 sash grouped threes, entry sidelights, front porch 4 turned columns. Photo front porch/diamond/gable', 'Queue footprint 190m2 height 4.18241024017334 floors None score 77.0 front edge 0 extents 14.0x11.0m'],['Footprint 190m2 rotated square vs 34x36ft (114m2) house; includes porch/adjacent extent, modelled on footprint', 'Unseen elevations undocumented'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
