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
 {'gersId':'af0375c3-611a-44a6-afa1-e1a74f6dc698','version':2,
  'outline':[[-123.3283573,42.4452223],[-123.3284172,42.4450997],[-123.3283674,42.4450864],[-123.3283794,42.4450619],[-123.3283082,42.4450429],[-123.3282987,42.4450622],[-123.3282334,42.4450448],[-123.3281859,42.445142],[-123.328256,42.4451606],[-123.328241,42.4451913],[-123.3283573,42.4452223]]},
]
footprints.use(FOOTPRINTS, name='Lundburg, George H., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000365'; AZ=35
# Lundburg, George H., House, Grants Pass — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Craftsman 2.5st siding hip bracket eaves central dormer porch triple columns deck polygonal bay chimneys
b=B(REF,wall=(0.86, 0.82, 0.74),roof=(0.32, 0.3, 0.27),trim=(0.94, 0.91, 0.85),accent=(0.45, 0.35, 0.28))
EAVE=6.6; TOTAL=9.4; FRONT=3  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,4,1,2.9,w=1.2,arch=False,door_at=None)  # edge 0 L=14.4m floor0
panels(b,0,4,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 0 L=14.4m floor1
panels(b,1,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 1 L=4.3m floor0
panels(b,1,1,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 1 L=4.3m floor1
panels(b,3,2,1,2.9,w=1.2,arch=False,door_at=1)  # edge 3 L=6.2m floor0
panels(b,3,2,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 3 L=6.2m floor1
panels(b,5,2,1,2.9,w=1.2,arch=False,door_at=None)  # edge 5 L=5.7m floor0
panels(b,5,2,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 5 L=5.7m floor1
panels(b,6,3,1,2.9,w=1.2,arch=False,door_at=None)  # edge 6 L=11.4m floor0
panels(b,6,3,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 6 L=11.4m floor1
panels(b,7,2,1,2.9,w=1.2,arch=False,door_at=None)  # edge 7 L=6.1m floor0
panels(b,7,2,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 7 L=6.1m floor1
panels(b,8,1,1,2.9,w=1.2,arch=False,door_at=None)  # edge 8 L=3.6m floor0
panels(b,8,1,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 8 L=3.6m floor1
panels(b,9,3,1,2.9,w=1.2,arch=False,door_at=None)  # edge 9 L=10.1m floor0
panels(b,9,3,4.4,6.2,w=1.1,arch=False,door_at=None)  # edge 9 L=10.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.5,h=3.2,depth=2.0)
b.porch(FRONT,width_frac=0.5,h=6.4,depth=2.0)  # balcony/second porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(1):
 t=0.28+0.44*(k/1 if 1>1 else 0.5); x=a[0]+(c[0]-a[0])*t+n[0]*0.15; y=a[1]+(c[1]-a[1])*t+n[1]*0.15; dormer(b,x,y,EAVE-0.55,w=1.15,d=1.3,h=1.15,yaw=yaw+math.pi/2)
for _dx,_dy in [(-3, 0), (3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.28,0.72):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,0.7,min(EAVE-0.4,6.2),1.9,0.95,yaw=yaw); b.box('glass',x+n[0]*0.5,y+n[1]*0.5,1.4,min(EAVE-1.0,5.4),1.25,0.12,yaw=yaw)
finish(b,EAVE,TOTAL,['Nomination+photos Craftsman 2.5st siding hip bracket eaves central dormer porch triple columns deck polygonal bay chimneys', 'Queue footprint 235m2 height 5.611296653747559 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
