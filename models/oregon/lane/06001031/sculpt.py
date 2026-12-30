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
 {'gersId':'d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d','version':2,
  'outline':[[-123.097954,44.045256],[-123.09779,44.045253],[-123.097785,44.04539],[-123.097949,44.045393],[-123.097954,44.045256]]},
]
footprints.use(FOOTPRINTS, name='Rice Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='06001031'; AZ=135
# Rice Apartments, Eugene - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Colonial Revival Regency apartments 2st red brick, shallow intersecting hips central flat, north symmetrical front, centered door porch hood, paired 6/6 sash, side bays; photos N+W/E
# Footprint rooted: queue area 200m2 height 6.211623191833496 floors None score 75.2 front edge 2 (normal 90deg) GERS d706ca94-b9a9-4d10-b4bd-6eaa40ebb23d
b=B(REF,wall=(0.52, 0.3, 0.22),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.4; TOTAL=7.8; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,1.35,1.48,14.56,12.60,EAVE,TOTAL,over=0.38,yaw=1.544,ridge_frac=0.5)  # hip roof longest-edge axis 88deg
panels(b,0,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=13.1m floor0
panels(b,0,4,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=13.1m floor1
panels(b,1,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=15.1m floor0
panels(b,1,4,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=15.1m floor1
panels(b,2,4,0.85,2.55,w=1.05,arch=False,door_at=2,doors=None)  # edge 2 L=13.1m floor0
panels(b,2,4,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=13.1m floor1
panels(b,3,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=15.1m floor0
panels(b,3,4,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=15.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,5.95,6.22,'trim',0.10)  # cornice/stringcourse
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
# Independent review (tranche18, separate agent, did not sculpt): centered door porch hood and side bays weak; columned entry porch + both side bays added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.36,h=3.25,depth=2.0,ncols=4); bay(b,FRONT,t=0.14,w=2.6,depth=0.95,h0=0.3,h1=EAVE); bay(b,FRONT,t=0.86,w=2.6,depth=0.95,h0=0.3,h1=EAVE)

finish(b,EAVE,TOTAL,['Colonial Revival Regency apartments 2st red brick, shallow intersecting hips central flat, north symmetrical front, centered door porch hood, paired 6/6 sash, side bays; photos N+W/E','Queue footprint 200m2 height 6.211623191833496 floors None score 75.2 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.211623191833496')
