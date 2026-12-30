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
 {'gersId':'1c709601-a7cd-4434-947d-d9eca3eaed7c','version':1,
  'outline':[[-122.6649436,45.5154639],[-122.6653341,45.515465],[-122.6653357,45.5151912],[-122.6649452,45.5151901],[-122.6649436,45.5154639]]},
]
footprints.use(FOOTPRINTS, name='International Harvester Company Warehouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000088'; AZ=45
# International Harvester Company Warehouse, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Industrial warehouse 4st solid brick square, flat parapet, east elevator tower gable parapet, NW roof water tower, round-arch ground windows/freight doors, recessed bays paired 6/6 upper; photos S+E/E
# Footprint rooted: queue area 928m2 height 20.7 floors 4 score 75.0 front edge 3 (normal 0deg) GERS 1c709601-a7cd-4434-947d-d9eca3eaed7c
b=B(REF,wall=(0.52, 0.3, 0.22),roof=(0.25, 0.23, 0.22),trim=(0.7, 0.62, 0.52),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=17.2; TOTAL=18.4; FRONT=3
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
b.flat_roof(EAVE)  # flat roof + parapet/fascia, footprint ear-clipped
panels(b,0,7,0.85,2.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 0 L=30.5m floor0
panels(b,0,7,5.15,6.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=30.5m floor1
panels(b,0,7,9.45,11.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=30.5m floor2
panels(b,0,7,13.75,15.45,w=1.05,arch=True,door_at=None,doors=None)  # edge 0 L=30.5m floor3
panels(b,1,7,0.85,2.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=30.3m floor0
panels(b,1,7,5.15,6.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=30.3m floor1
panels(b,1,7,9.45,11.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=30.3m floor2
panels(b,1,7,13.75,15.45,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=30.3m floor3
panels(b,2,7,0.85,2.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=30.5m floor0
panels(b,2,7,5.15,6.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=30.5m floor1
panels(b,2,7,9.45,11.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=30.5m floor2
panels(b,2,7,13.75,15.45,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=30.5m floor3
panels(b,3,7,0.85,2.55,w=1.05,arch=True,door_at=3,doors=None)  # edge 3 L=30.3m floor0
panels(b,3,7,5.15,6.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=30.3m floor1
panels(b,3,7,9.45,11.15,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=30.3m floor2
panels(b,3,7,13.75,15.45,w=1.05,arch=True,door_at=None,doors=None)  # edge 3 L=30.3m floor3
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,16.75,17.02,'trim',0.10)  # cornice/stringcourse
_x,_y=_fp(0.5,0.5); b.box('wall',_x,_y,EAVE,EAVE+3.2,4.2,1.6,yaw=fyaw)  # elevator tower
_x,_y=_fp(0.5,0.5); b.box('trim',_x,_y,EAVE+3.2,EAVE+4.0,2.4,1.2,yaw=fyaw)  # gable parapet cap
prism(b,b.cx-10.97,b.cy+10.29,1.9,EAVE+2.6,EAVE+6.2,mat='accent',n=12)  # roof water tank
cone(b,b.cx-10.97,b.cy+10.29,2.15,EAVE+6.2,EAVE+7.6,mat='roof',n=12)
for _dx,_dy in [(-1.4,-1.4),(1.4,-1.4),(1.4,1.4),(-1.4,1.4)]: b.box('accent',b.cx-10.97+_dx,b.cy+10.29+_dy,EAVE,EAVE+2.7,0.22,0.22)
# Independent review (tranche18, separate agent, did not sculpt): east elevator tower and round-arch freight front weak; elevator tower shaft + arched freight front added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
_x,_y=_fp(0.86,0.4); b.box('brick',_x,_y,0,TOTAL+2.6,4.2,4.2,yaw=_fyaw); arch_front(b,FRONT,t=0.45,w=4.6,h0=0.2,h1=6.2,mat='trim')

finish(b,EAVE,TOTAL,['Industrial warehouse 4st solid brick square, flat parapet, east elevator tower gable parapet, NW roof water tower, round-arch ground windows/freight doors, recessed bays paired 6/6 upper; photos S+E/E','Queue footprint 928m2 height 20.7 floors 4 score 75.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 20.7')
