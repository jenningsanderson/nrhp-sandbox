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
 {'gersId':'1c19a545-eb96-4bc5-b52f-ae5c33737e2b','version':3,
  'outline':[[-122.9148475,42.3770772],[-122.914943,42.3770293],[-122.9148582,42.3769371],[-122.9147628,42.376985],[-122.9148475,42.3770772]]},
]
footprints.use(FOOTPRINTS, name='Faber, Edward Charles, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='97000138'; AZ=315
# Faber, Edward Charles, House, Central Point - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne Homestead 2st 26x40ft clapboard white, front gable jettied shingle peak, east cross-gable 2st bay, full hip porch Tuscan columns, central chimney; photo c1915
# Footprint rooted: queue area 118m2 height 6.365697383880615 floors None score 75.5 front edge 2 (normal -90deg) GERS 1c19a545-eb96-4bc5-b52f-ae5c33737e2b
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.4; TOTAL=9.4; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.09,-1.55,11.85,9.16,EAVE,TOTAL,axis='x',over=0.38,yaw=-0.977)  # gable ridge -56deg
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=9.5m floor0
panels(b,0,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=9.5m floor1
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=12.3m floor0
panels(b,1,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=12.3m floor1
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 2 L=9.5m floor0
panels(b,2,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.5m floor1
panels(b,3,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=12.3m floor0
panels(b,3,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=12.3m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.40,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,2.88,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.71,5.50,1.0,0.18,yaw=fyaw)
b.chimney(-2.04-b.cx,1.30-b.cy,10.25)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): full hip porch token-sized and jettied front gable weak; full columned porch + gablet added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.96,h=3.2,depth=2.45,ncols=6); gablet(b,FRONT,t=0.5,w=3.0,h0=5.0,h=TOTAL-0.3)

finish(b,EAVE,TOTAL,['Queen Anne Homestead 2st 26x40ft clapboard white, front gable jettied shingle peak, east cross-gable 2st bay, full hip porch Tuscan columns, central chimney; photo c1915','Queue footprint 118m2 height 6.365697383880615 floors None score 75.5 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.365697383880615')
