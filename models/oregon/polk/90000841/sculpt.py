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
 {'gersId':'63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd','version':2,
  'outline':[[-123.0603045,44.9394935],[-123.0603256,44.9395156],[-123.0602568,44.9395486],[-123.0603135,44.9396079],[-123.0605655,44.9394872],[-123.060507,44.939426],[-123.0604232,44.9394662],[-123.0604038,44.9394459],[-123.0603045,44.9394935]]},
]
footprints.use(FOOTPRINTS, name='West Salem City Hall, Old')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90000841'; AZ=-116
# West Salem City Hall, Old, Salem — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st+basement red brick 28x78ft PWA city hall, parapet hiding low asphalt roof, front pilasters 5 symmetrical bays cast-concrete caps, north main entrance; photos north front + north/west
b=B(REF,wall=(0.55, 0.32, 0.26),roof=(0.35, 0.33, 0.3),trim=(0.82, 0.78, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=7.2; TOTAL=7.9; FRONT=3
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab)
panels(b,0,1,1,2.9,w=1.3,arch=False,door_at=None)  # edge 0 L=3.0m floor0
panels(b,0,1,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 0 L=3.0m floor1
panels(b,1,1,1,2.9,w=1.3,arch=False,door_at=None)  # edge 1 L=6.5m floor0
panels(b,1,1,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 1 L=6.5m floor1
panels(b,2,2,1,2.9,w=1.3,arch=False,door_at=None)  # edge 2 L=7.9m floor0
panels(b,2,2,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 2 L=7.9m floor1
panels(b,3,5,1,2.9,w=1.3,arch=False,door_at=2)  # edge 3 L=23.9m floor0
panels(b,3,5,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 3 L=23.9m floor1
panels(b,4,2,1,2.9,w=1.3,arch=False,door_at=None)  # edge 4 L=8.2m floor0
panels(b,4,2,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 4 L=8.2m floor1
panels(b,5,2,1,2.9,w=1.3,arch=False,door_at=None)  # edge 5 L=8.0m floor0
panels(b,5,2,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 5 L=8.0m floor1
panels(b,6,1,1,2.9,w=1.3,arch=False,door_at=None)  # edge 6 L=2.7m floor0
panels(b,6,1,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 6 L=2.7m floor1
panels(b,7,2,1,2.9,w=1.3,arch=False,door_at=None)  # edge 7 L=9.4m floor0
panels(b,7,2,4.3,6.4,w=1.3,arch=False,door_at=None)  # edge 7 L=9.4m floor1
band(b,6.9,7.55,'trim',0.2)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(6):
 t=k/5; x=a[0]+(c[0]-a[0])*t+n[0]*0.22; y=a[1]+(c[1]-a[1])*t+n[1]*0.22; b.box('wall',x,y,0,7.3,0.55,0.45,yaw=yaw)
b.porch(FRONT,width_frac=0.18,h=3.4,depth=1.2)
finish(b,EAVE,TOTAL,['Nomination: 2st+basement red brick 28x78ft PWA city hall, parapet hiding low asphalt roof, front pilasters 5 symmetrical bays cast-concrete caps, north main entrance; photos north front + north/west', 'Queue footprint 221m2 height 6.224597454071045 floors 2 score 119.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
