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
 {'gersId':'36da845c-40d9-403b-ade1-ba390c7ff8ae','version':2,
  'outline':[[-124.058917,44.633247],[-124.058833,44.633285],[-124.058969,44.633436],[-124.05915,44.633354],[-124.059055,44.633249],[-124.058958,44.633293],[-124.058917,44.633247]]},
]
footprints.use(FOOTPRINTS, name='Roper, Charles and Theresa, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='81000500'; AZ=235
# Roper, Charles and Theresa, House, Newport — bespoke manual sculpt, tranche17
# Evidence read/viewed: Hilan Castle 1912-13, 3-story castellated Gothic, shiplap gray white trim, 3rd story cedar shingles, flat tarred roof crenellated parapet merlons/embrasures, belt cornices, tall narrow windows grouped threes, square turret/overhanging bay center NW facade, polygonal rounded corner bay west corner, conservatory SE rear, chimneys low hidden. Photos NW/SW elevations crenellations
b=B(REF,wall=(0.62, 0.63, 0.6),roof=(0.3, 0.3, 0.3),trim=(0.92, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=9.2; TOTAL=10.0; FRONT=2  # front edge outward normal [-0.53, 0.85], L=17.0m
b.walls(EAVE,mat='wall')
b.flat_roof(EAVE)
panels(b,0,3,0.85,2.75,w=0.75,arch=False,door_at=None)  # edge 0 L=7.9m floor0
panels(b,0,3,3.92,5.82,w=0.75,arch=False,door_at=None)  # edge 0 L=7.9m floor1
panels(b,0,3,6.98,8.85,w=0.75,arch=False,door_at=None)  # edge 0 L=7.9m floor2
panels(b,1,8,0.85,2.75,w=0.75,arch=False,door_at=None)  # edge 1 L=19.9m floor0
panels(b,1,8,3.92,5.82,w=0.75,arch=False,door_at=None)  # edge 1 L=19.9m floor1
panels(b,1,8,6.98,8.85,w=0.75,arch=False,door_at=None)  # edge 1 L=19.9m floor2
panels(b,2,7,0.85,2.75,w=0.75,arch=False,door_at=3)  # edge 2 L=17.0m floor0
panels(b,2,7,3.92,5.82,w=0.75,arch=False,door_at=None)  # edge 2 L=17.0m floor1
panels(b,2,7,6.98,8.85,w=0.75,arch=False,door_at=None)  # edge 2 L=17.0m floor2
panels(b,3,5,0.85,2.75,w=0.75,arch=False,door_at=None)  # edge 3 L=13.8m floor0
panels(b,3,5,3.92,5.82,w=0.75,arch=False,door_at=None)  # edge 3 L=13.8m floor1
panels(b,3,5,6.98,8.85,w=0.75,arch=False,door_at=None)  # edge 3 L=13.8m floor2
panels(b,4,3,0.85,2.75,w=0.75,arch=False,door_at=None)  # edge 4 L=9.1m floor0
panels(b,4,3,3.92,5.82,w=0.75,arch=False,door_at=None)  # edge 4 L=9.1m floor1
panels(b,4,3,6.98,8.85,w=0.75,arch=False,door_at=None)  # edge 4 L=9.1m floor2
panels(b,5,2,0.85,2.75,w=0.75,arch=False,door_at=None)  # edge 5 L=6.0m floor0
panels(b,5,2,3.92,5.82,w=0.75,arch=False,door_at=None)  # edge 5 L=6.0m floor1
panels(b,5,2,6.98,8.85,w=0.75,arch=False,door_at=None)  # edge 5 L=6.0m floor2
band(b,3.1,3.35,'trim',0.12); band(b,6.2,6.45,'trim',0.12); band(b,EAVE-0.1,EAVE+0.55,'wall',0.18)  # belt cornices + parapet
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; b.box('wall',mx+n[0]*0.7,my+n[1]*0.7,3.4,9.4,2.6,1.4,yaw=math.atan2(c[1]-a[1],c[0]-a[0])); b.box('glass',mx+n[0]*1.35,my+n[1]*1.35,4.2,8.6,1.6,0.15,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))  # square turret/overhanging bay NW
for i,(a,c) in enumerate(b.edges()):
 n,L=b.outward(a,c)
 for k in range(int(L//1.6)):
  t=(k+0.5)/max(1,int(L//1.6)); b.box('wall',a[0]+(c[0]-a[0])*t+n[0]*0.15,a[1]+(c[1]-a[1])*t+n[1]*0.15,EAVE+0.45,EAVE+1.05,0.85,0.35,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))  # merlons
# Independent review fix (tranche17): polygonal rounded corner bay/battlemented balcony at the west corner was missing; added it and corbelled the square NW turret bay.
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); prism(b,a[0]+(c[0]-a[0])*0.04+n[0]*0.6,a[1]+(c[1]-a[1])*0.04+n[1]*0.6,1.9,3.2,9.5,mat='wall',n=10); band(b,9.35,9.7,'trim',0.16)
finish(b,EAVE,TOTAL,['Hilan Castle 1912-13, 3-story castellated Gothic, shiplap gray white trim, 3rd story cedar shingles, flat tarred roof crenellated parapet merlons/embrasures, belt cornices, tall narrow windows grouped threes, square turret/overhanging bay center NW facade, polygonal rounded corner bay west corner, conservatory SE rear, chimneys low hidden. Photos NW/SW elevations crenellations', 'Queue footprint 284m2 height 7.27677059173584 floors None score 77.4 front edge 2 extents 24.9x20.8m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
