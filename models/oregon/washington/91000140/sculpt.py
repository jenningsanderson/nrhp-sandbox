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
 {'gersId':'507a96eb-9739-49ba-93df-109dcfc07696','version':1,
  'outline':[[-122.746949,45.4808384],[-122.7469078,45.4807344],[-122.7467859,45.4807579],[-122.746814,45.4808289],[-122.7467927,45.4808329],[-122.7468079,45.480872],[-122.7468292,45.4808678],[-122.7468509,45.4809225],[-122.7469534,45.4809024],[-122.7469296,45.480842],[-122.746949,45.4808384]]},
]
footprints.use(FOOTPRINTS, name='Oleson, Ole and Polly, Farmhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000140'; AZ=135
# Oleson, Ole and Polly, Farmhouse, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne-Eastlake 2st cruciform 40x60ft shiplap, Y-gables, north entry porch+balcony, 2st 3-sided bay, 3 corbelled chimneys; photos N/E
# Footprint rooted: queue area 184m2 height 8.4 floors None score 75.9 front edge 7 (normal 90deg) GERS 507a96eb-9739-49ba-93df-109dcfc07696
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.45, 0.38, 0.3),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.4; TOTAL=9.8; FRONT=7
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,0.10,-1.04,17.77,10.91,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.298)  # main gable longest-edge axis -74deg
gable_prism(b,0.10,-1.04,6.04,8.32,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=0.273)  # cross gable
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=11.9m floor0
panels(b,0,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=11.9m floor1
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=9.9m floor0
panels(b,1,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=9.9m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=8.1m floor0
panels(b,2,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=8.1m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.5m floor0
panels(b,4,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.5m floor1
panels(b,6,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=6.3m floor0
panels(b,6,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=6.3m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 7 L=8.3m floor0
panels(b,7,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=8.3m floor1
panels(b,8,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=6.9m floor0
panels(b,8,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=6.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.33,3.55,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.55,4.38,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.40,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,2.88,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.71,5.50,1.0,0.18,yaw=fyaw)
b.chimney(-1.32-b.cx,4.06-b.cy,10.65)  # chimney 1 on ridge
b.chimney(1.53-b.cx,-6.14-b.cy,10.65)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): entry porch/balcony token-sized; two-tier porch/balcony + side bay added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.72,h=3.2,depth=2.3,ncols=5); porch_cols(b,FRONT,width_frac=0.72,h=6.0,depth=1.45,ncols=5); bay(b,FRONT,t=0.9,w=2.5,depth=0.9,h0=0.3,h1=EAVE)

finish(b,EAVE,TOTAL,['Queen Anne-Eastlake 2st cruciform 40x60ft shiplap, Y-gables, north entry porch+balcony, 2st 3-sided bay, 3 corbelled chimneys; photos N/E','Queue footprint 184m2 height 8.4 floors None score 75.9 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 8.4')
