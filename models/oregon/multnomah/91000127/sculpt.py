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
 {'gersId':'d852f40f-de93-4bf6-b7c7-7f86b452fbf9','version':1,
  'outline':[[-122.7026186,45.5048946],[-122.7026191,45.5049436],[-122.7027152,45.5049427],[-122.7027135,45.5048997],[-122.7027538,45.5048989],[-122.7027528,45.504801],[-122.7026985,45.5048011],[-122.7026985,45.5047648],[-122.7026164,45.5047664],[-122.7026181,45.5048457],[-122.7025861,45.5048463],[-122.7025866,45.5048952],[-122.7026186,45.5048946]]},
]
footprints.use(FOOTPRINTS, name='Flanders, Caroline W. and M. Louise, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000127'; AZ=45
# Flanders, Caroline W. and M. Louise, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): English country 2st cruciform stucco, steep 12/12 cross-gabled shingle roof, east front, 2st gable bay, shed entry cover, massive brick chimney; photos E front
# Footprint rooted: queue area 190m2 height 6.6 floors 2 score 75.3 front edge 8 (normal 0deg) GERS d852f40f-de93-4bf6-b7c7-7f86b452fbf9
b=B(REF,wall=(0.84, 0.79, 0.7),roof=(0.25, 0.23, 0.22),trim=(0.45, 0.36, 0.28),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.4; TOTAL=10.4; FRONT=8
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.67,-0.77,18.54,12.26,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.564)  # main gable longest-edge axis -90deg
gable_prism(b,-0.67,-0.77,6.78,8.68,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=0.007)  # cross gable
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=5.4m floor0
panels(b,0,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=5.4m floor1
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=7.5m floor0
panels(b,1,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=7.5m floor1
panels(b,2,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=4.8m floor0
panels(b,2,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=4.8m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.1m floor0
panels(b,3,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.1m floor1
panels(b,4,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=10.8m floor0
panels(b,4,3,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=10.8m floor1
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=4.2m floor0
panels(b,5,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=4.2m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.0m floor0
panels(b,6,1,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.0m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=6.4m floor0
panels(b,7,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=6.4m floor1
panels(b,8,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 8 L=8.8m floor0
panels(b,8,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=8.8m floor1
panels(b,10,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=5.4m floor0
panels(b,10,2,4.05,5.75,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=5.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
b.chimney(-0.71-b.cx,4.75-b.cy,11.25)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): two-storey gable bay flattened; projecting bay + steep front gablet added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
bay(b,FRONT,t=0.5,w=3.1,depth=1.05,h0=0.3,h1=EAVE); gablet(b,FRONT,t=0.5,w=3.1,h0=5.0,h=TOTAL-0.2)

finish(b,EAVE,TOTAL,['English country 2st cruciform stucco, steep 12/12 cross-gabled shingle roof, east front, 2st gable bay, shed entry cover, massive brick chimney; photos E front','Queue footprint 190m2 height 6.6 floors 2 score 75.3 front edge 8'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.6')
