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
 {'gersId':'9b67d3c4-7a6b-42b6-8d24-f01f89ab74c8','version':2,
  'outline':[[-123.1931227,44.8508209],[-123.1931194,44.8509436],[-123.1931664,44.8509442],[-123.1931661,44.8509565],[-123.1932009,44.8509569],[-123.1932013,44.8509417],[-123.1933435,44.8509436],[-123.1933467,44.8508239],[-123.1931227,44.8508209]]},
]
footprints.use(FOOTPRINTS, name='Eldridge, Kersey C., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='88001040'; AZ=175
# Eldridge, Kersey C., House, Independence — bespoke manual sculpt, tranche17
# Evidence read/viewed: Craftsman 1914, large 2st frame, daylight basement concrete, hip roof multiple projecting gables deep eaves brackets exposed rafters composition shingles, lap siding 1st/shingles 2nd beltcourse, projecting gabled porch facade offset east on brick pedestals triple columns, brick exterior chimney right of porch, porte cochere west hip roof, 6/1 sash flower boxes. Photos north front twin gables+porch+chimney
b=B(REF,wall=(0.72, 0.7, 0.6),roof=(0.35, 0.32, 0.3),trim=(0.9, 0.88, 0.82),accent=(0.25, 0.3, 0.28))
EAVE=6.6; TOTAL=9.4; FRONT=5  # front edge outward normal [0.02, 1.0], L=11.2m
b.walls(0.9,mat='stone')  # raised basement/foundation band per nomination/photo
b.walls(EAVE,mat='wall')
hip_prism(b,-2.69,-1.76,14.50,12.24,EAVE,TOTAL,over=0.4,yaw=-0.019,ridge_frac=0.45)
panels(b,0,4,1.75,3.25,w=1.00,arch=False,door_at=None)  # edge 0 L=13.6m floor0
panels(b,0,4,4.60,6.10,w=1.00,arch=False,door_at=None)  # edge 0 L=13.6m floor1
panels(b,1,1,1.75,3.25,w=1.00,arch=False,door_at=None)  # edge 1 L=3.7m floor0
panels(b,1,1,4.60,6.10,w=1.00,arch=False,door_at=None)  # edge 1 L=3.7m floor1
panels(b,3,1,1.75,3.25,w=1.00,arch=False,door_at=None)  # edge 3 L=2.7m floor0
panels(b,3,1,4.60,6.10,w=1.00,arch=False,door_at=None)  # edge 3 L=2.7m floor1
panels(b,5,3,1.75,3.25,w=1.00,arch=False,door_at=1)  # edge 5 L=11.2m floor0
panels(b,5,3,4.60,6.10,w=1.00,arch=False,door_at=None)  # edge 5 L=11.2m floor1
panels(b,6,4,1.75,3.25,w=1.00,arch=False,door_at=None)  # edge 6 L=13.2m floor0
panels(b,6,4,4.60,6.10,w=1.00,arch=False,door_at=None)  # edge 6 L=13.2m floor1
panels(b,7,5,1.75,3.25,w=1.00,arch=False,door_at=None)  # edge 7 L=17.7m floor0
panels(b,7,5,4.60,6.10,w=1.00,arch=False,door_at=None)  # edge 7 L=17.7m floor1
band(b,3.9,4.15,'trim',0.12)  # beltcourse lap/shingle
b.porch(FRONT,width_frac=0.34,h=3.4,depth=2.2)  # gabled porch approx slab
dormer(b,b.cx-3.5,b.cy+4.2,6.2,w=2.6,d=1.6,h=1.8,yaw=0)  # projecting front gable/dormer mass
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); x=a[0]+(c[0]-a[0])*0.78+n[0]*0.45; y=a[1]+(c[1]-a[1])*0.78+n[1]*0.45; b.box('stone',x,y,0,10.2,1.1,0.9,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))  # brick chimney right of porch (stone mat)
# Independent review fix (tranche17): front porch read as a floating slab and projecting front gable was a roof box; rebuilt porch on brick-pedestal columns and added the front gablet.
porch_cols(b,FRONT,width_frac=0.42,h=3.4,depth=2.2,ncols=4,t_off=0.08); gablet(b,FRONT,t=0.62,w=3.0,h0=5.2,h=9.2); bay(b,FRONT,t=0.18,w=2.6,depth=0.9,h0=0.3,h1=6.4)
finish(b,EAVE,TOTAL,['Craftsman 1914, large 2st frame, daylight basement concrete, hip roof multiple projecting gables deep eaves brackets exposed rafters composition shingles, lap siding 1st/shingles 2nd beltcourse, projecting gabled porch facade offset east on brick pedestals triple columns, brick exterior chimney right of porch, porte cochere west hip roof, 6/1 sash flower boxes. Photos north front twin gables+porch+chimney', 'Queue footprint 241m2 height 4.527928352355957 floors None score 77.3 front edge 5 extents 14.5x12.2m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
