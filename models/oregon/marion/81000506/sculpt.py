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
 {'gersId':'0b593b39-5027-4e42-a683-d507e2977ec1','version':1,
  'outline':[[-123.049305,44.924993],[-123.049141,44.92499],[-123.049139,44.925035],[-123.049158,44.925036],[-123.049154,44.925148],[-123.049352,44.925151],[-123.049355,44.925081],[-123.049301,44.92508],[-123.049305,44.924993]]},
]
footprints.use(FOOTPRINTS, name='Cross, Curtis, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000506'; AZ=45
# Cross, Curtis, House, Salem - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Mediterranean 2st stucco, eaveless hip red mission tile, east formal facade, central entry, shutters+iron balconets, solarium south round arch, arcaded loggia north; photos E 1926/construction
# Footprint rooted: queue area 240m2 height None floors None score 75.0 front edge 3 (normal 0deg) GERS 0b593b39-5027-4e42-a683-d507e2977ec1
b=B(REF,wall=(0.9, 0.86, 0.78),roof=(0.66, 0.36, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=8.8; FRONT=3
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-0.08,1.57,16.44,16.74,EAVE,TOTAL,over=0.38,yaw=-0.021,ridge_frac=0.5)  # hip roof longest-edge axis -1deg
panels(b,0,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=12.9m floor0
panels(b,0,4,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 0 L=12.9m floor1
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.0m floor0
panels(b,1,1,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=5.0m floor1
panels(b,3,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 3 L=12.4m floor0
panels(b,3,3,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 3 L=12.4m floor1
panels(b,4,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=15.6m floor0
panels(b,4,4,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 4 L=15.6m floor1
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=7.7m floor0
panels(b,5,2,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 5 L=7.7m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=4.3m floor0
panels(b,6,1,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 6 L=4.3m floor1
panels(b,7,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=9.6m floor0
panels(b,7,3,4.25,5.95,w=1.05,arch=True,door_at=None,doors=None)  # edge 7 L=9.6m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.54,3.76,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.76,4.59,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.88,0.8); b.box('wall',_x,_y,0,3.4,3.4,1.8,yaw=fyaw)  # arcaded loggia wing
_x,_y=_fp(0.88,1.75); b.box('glass',_x,_y,0.5,2.4,1.4,0.18,yaw=fyaw)
# Independent review (tranche18, separate agent, did not sculpt): arcaded loggia/solarium arches absent; twin arched fronts + entry porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
arch_front(b,FRONT,t=0.18,w=3.0,h1=6.0); arch_front(b,FRONT,t=0.82,w=3.0,h1=6.0); porch_cols(b,FRONT,width_frac=0.38,h=3.3,depth=1.9,ncols=4)

finish(b,EAVE,TOTAL,['Mediterranean 2st stucco, eaveless hip red mission tile, east formal facade, central entry, shutters+iron balconets, solarium south round arch, arcaded loggia north; photos E 1926/construction','Queue footprint 240m2 height None floors None score 75.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height None')
