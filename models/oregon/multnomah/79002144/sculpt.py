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
 {'gersId':'19c5613d-f2ee-44ff-9a68-0eda26aebb7c','version':2,
  'outline':[[-122.680785,45.5154476],[-122.6811182,45.5155362],[-122.6811326,45.5155096],[-122.6811515,45.5155146],[-122.6811652,45.5154893],[-122.6811443,45.5154837],[-122.6811831,45.5154121],[-122.6811746,45.5154099],[-122.6811589,45.5154057],[-122.6812153,45.5153018],[-122.6809082,45.5152201],[-122.680785,45.5154476]]},
]
footprints.use(FOOTPRINTS, name='University Club')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='79002144'; AZ=99
# University Club, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: Jacobean dark-red brick 4st, east 3-bay + south facades cast-stone trim, gabled slate roofs, oriel/slant bays, round-arch entry; photos ext looking NW/west
b=B(REF,wall=(0.45, 0.23, 0.19),roof=(0.26, 0.28, 0.31),trim=(0.76, 0.71, 0.63),accent=(0.25, 0.3, 0.28))
EAVE=12.8; TOTAL=15.4; FRONT=10
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,27,24,EAVE,TOTAL,axis='x',over=0.35,yaw=1.206)  # ridge parallel to front edge 10
panels(b,0,9,1,2.9,w=1.1,arch=False,door_at=None)  # edge 0 L=27.8m floor0
panels(b,0,9,4.1,6.3,w=1.1,arch=False,door_at=None)  # edge 0 L=27.8m floor1
panels(b,0,9,7.3,9.5,w=1.1,arch=False,door_at=None)  # edge 0 L=27.8m floor2
panels(b,0,9,10.3,12.2,w=1.0,arch=False,door_at=None)  # edge 0 L=27.8m floor3
panels(b,1,1,1,2.9,w=1.1,arch=False,door_at=None)  # edge 1 L=3.1m floor0
panels(b,1,1,4.1,6.3,w=1.1,arch=False,door_at=None)  # edge 1 L=3.1m floor1
panels(b,1,1,7.3,9.5,w=1.1,arch=False,door_at=None)  # edge 1 L=3.1m floor2
panels(b,1,1,10.3,12.2,w=1.0,arch=False,door_at=None)  # edge 1 L=3.1m floor3
panels(b,3,1,1,2.9,w=1.1,arch=False,door_at=None)  # edge 3 L=3.0m floor0
panels(b,3,1,4.1,6.3,w=1.1,arch=False,door_at=None)  # edge 3 L=3.0m floor1
panels(b,3,1,7.3,9.5,w=1.1,arch=False,door_at=None)  # edge 3 L=3.0m floor2
panels(b,3,1,10.3,12.2,w=1.0,arch=False,door_at=None)  # edge 3 L=3.0m floor3
panels(b,5,3,1,2.9,w=1.1,arch=False,door_at=None)  # edge 5 L=8.5m floor0
panels(b,5,3,4.1,6.3,w=1.1,arch=False,door_at=None)  # edge 5 L=8.5m floor1
panels(b,5,3,7.3,9.5,w=1.1,arch=False,door_at=None)  # edge 5 L=8.5m floor2
panels(b,5,3,10.3,12.2,w=1.0,arch=False,door_at=None)  # edge 5 L=8.5m floor3
panels(b,8,4,1,2.9,w=1.1,arch=False,door_at=None)  # edge 8 L=12.3m floor0
panels(b,8,4,4.1,6.3,w=1.1,arch=False,door_at=None)  # edge 8 L=12.3m floor1
panels(b,8,4,7.3,9.5,w=1.1,arch=False,door_at=None)  # edge 8 L=12.3m floor2
panels(b,8,4,10.3,12.2,w=1.0,arch=False,door_at=None)  # edge 8 L=12.3m floor3
panels(b,9,9,1,2.9,w=1.1,arch=False,door_at=None)  # edge 9 L=25.6m floor0
panels(b,9,9,4.1,6.3,w=1.1,arch=False,door_at=None)  # edge 9 L=25.6m floor1
panels(b,9,9,7.3,9.5,w=1.1,arch=False,door_at=None)  # edge 9 L=25.6m floor2
panels(b,9,9,10.3,12.2,w=1.0,arch=False,door_at=None)  # edge 9 L=25.6m floor3
panels(b,10,9,1,2.9,w=1.1,arch=False,door_at=4)  # edge 10 L=26.9m floor0
panels(b,10,9,4.1,6.3,w=1.1,arch=False,door_at=None)  # edge 10 L=26.9m floor1
panels(b,10,9,7.3,9.5,w=1.1,arch=False,door_at=None)  # edge 10 L=26.9m floor2
panels(b,10,9,10.3,12.2,w=1.0,arch=False,door_at=None)  # edge 10 L=26.9m floor3
a,c=b.edges()[FRONT]; n,L=b.outward(a,c)
for t in (0.22,0.5,0.78):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.55; y=a[1]+(c[1]-a[1])*t+n[1]*0.55; b.box('wall',x,y,3.6,12.4,2.4,1.1,yaw=math.atan2(c[1]-a[1],c[0]-a[0])); b.box('glass',x+n[0]*0.35,y+n[1]*0.35,4.0,12.0,1.7,0.5,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
band(b,3.55,3.85,'trim',0.12)
b.porch(FRONT,width_frac=0.18,h=3.4,depth=1.4)
b.chimney(0,-2,16.2); b.chimney(-6,-8,16.2)  # indep review: chimneys seated on roof (one floated off the wedge footprint)
# Independent review fix: Section 7/photos: gabled slate roofs, not the flat-looking hip slab; main roof rebuilt as footprint-following gable (oriel bays/round-arch entry retained).
finish(b,EAVE,TOTAL,['Nomination: Jacobean dark-red brick 4st, east 3-bay + south facades cast-stone trim, gabled slate roofs, oriel/slant bays, round-arch entry; photos ext looking NW/west', 'Queue footprint 729m2 height 15.1 floors 3 score 140.0 front edge 10'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
