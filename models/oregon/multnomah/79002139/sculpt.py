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
 {'gersId':'b7d5943e-9aa2-4ad0-9fe8-f6a6e55e84fc','version':1,
  'outline':[[-122.687114,45.5064117],[-122.6872088,45.5063556],[-122.6871227,45.5062837],[-122.6870279,45.5063399],[-122.687114,45.5064117]]},
]
footprints.use(FOOTPRINTS, name='Piggott, Charles, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='79002139'; AZ=135
# Piggott, Charles, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Piggott Castle Romanesque castellated brick 2-3st, north front, 3st round corner bay, arcuated 3rd story, polygonal west bay, crenellated parapet; photos N/W+E
# Footprint rooted: queue area 101m2 height 9.3 floors 3 score 76.1 front edge 0 (normal 90deg) GERS b7d5943e-9aa2-4ad0-9fe8-f6a6e55e84fc
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.25, 0.23, 0.22),trim=(0.7, 0.62, 0.52),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=9.3; TOTAL=10.1; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
b.flat_roof(EAVE)  # flat roof + parapet/fascia, footprint ear-clipped
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 0 L=9.7m floor0
panels(b,0,3,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=9.7m floor1
panels(b,0,3,7.05,8.75,w=1.05,arch=True,door_at=None,doors=None)  # edge 0 L=9.7m floor2
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.4m floor0
panels(b,1,3,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.4m floor1
panels(b,1,3,7.05,8.75,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=10.4m floor2
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.7m floor0
panels(b,2,3,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.7m floor1
panels(b,2,3,7.05,8.75,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=9.7m floor2
panels(b,3,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=10.4m floor0
panels(b,3,3,3.95,5.65,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=10.4m floor1
panels(b,3,3,7.05,8.75,w=1.05,arch=True,door_at=None,doors=None)  # edge 3 L=10.4m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,8.85,9.12,'trim',0.10)  # cornice/stringcourse
for _t in [i/14 for i in range(15)]:
 _x,_y=_fp(_t,0.15); b.box('trim',_x,_y,EAVE,EAVE+0.55,0.55,0.3,yaw=fyaw)  # crenellation
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.55,0,9.30,mat='wall',n=12)  # round/polygonal bay
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,1.1,4.19,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,5.39,8.40,1.0,0.18,yaw=fyaw)
# Independent review (tranche18, separate agent, did not sculpt): crenellated parapet and round corner bay missing; parapet band, projecting bay and arched front added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
band2(b,EAVE-0.45,EAVE+0.35,'trim',0.20); bay(b,FRONT,t=0.78,w=3.2,depth=1.1,h0=0.3,h1=EAVE); arch_front(b,FRONT,t=0.35,w=3.0,h1=7.6)

finish(b,EAVE,TOTAL,['Piggott Castle Romanesque castellated brick 2-3st, north front, 3st round corner bay, arcuated 3rd story, polygonal west bay, crenellated parapet; photos N/W+E','Queue footprint 101m2 height 9.3 floors 3 score 76.1 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 9.3')
