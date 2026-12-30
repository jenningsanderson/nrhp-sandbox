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
 {'gersId':'652da229-990b-4a07-b9c5-1d44c2e2340d','version':2,
  'outline':[[-122.6890298,45.526046],[-122.6892415,45.5260413],[-122.6892292,45.5257703],[-122.6890221,45.525775],[-122.6890266,45.5258738],[-122.6890443,45.5258734],[-122.689044,45.5258662],[-122.689092,45.5258651],[-122.6890956,45.5259452],[-122.6890253,45.5259468],[-122.6890298,45.526046]]},
]
footprints.use(FOOTPRINTS, name='Wickersham Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='83002178'; AZ=-58
# Wickersham Apartments, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 5st red face brick Jacobethan U-plan 50x96ft west front 3 bays each side center, 4st galvanized oriel bays over segmental tripartite ground, patterned brick/tile spandrels lozenge, parapet gables, terra-cotta arched entry balconet; photos north/west + west detail
b=B(REF,wall=(0.56, 0.36, 0.3),roof=(0.36, 0.34, 0.32),trim=(0.86, 0.8, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=16.8; TOTAL=18.2; FRONT=1
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,4,0.8,3.2,w=1.15,arch=True,door_at=None)  # edge 0 L=16.5m floor0
panels(b,0,4,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 0 L=16.5m floor1
panels(b,0,4,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 0 L=16.5m floor2
panels(b,0,4,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 0 L=16.5m floor3
panels(b,0,4,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 0 L=16.5m floor4
panels(b,1,7,0.8,3.2,w=1.15,arch=True,door_at=3)  # edge 1 L=30.0m floor0
panels(b,1,7,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 1 L=30.0m floor1
panels(b,1,7,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 1 L=30.0m floor2
panels(b,1,7,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 1 L=30.0m floor3
panels(b,1,7,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 1 L=30.0m floor4
panels(b,2,4,0.8,3.2,w=1.15,arch=True,door_at=None)  # edge 2 L=16.2m floor0
panels(b,2,4,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 2 L=16.2m floor1
panels(b,2,4,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 2 L=16.2m floor2
panels(b,2,4,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 2 L=16.2m floor3
panels(b,2,4,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 2 L=16.2m floor4
panels(b,3,3,0.8,3.2,w=1.15,arch=True,door_at=None)  # edge 3 L=10.9m floor0
panels(b,3,3,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 3 L=10.9m floor1
panels(b,3,3,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 3 L=10.9m floor2
panels(b,3,3,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 3 L=10.9m floor3
panels(b,3,3,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 3 L=10.9m floor4
panels(b,6,1,0.8,3.2,w=1.15,arch=True,door_at=None)  # edge 6 L=3.7m floor0
panels(b,6,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 6 L=3.7m floor1
panels(b,6,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 6 L=3.7m floor2
panels(b,6,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 6 L=3.7m floor3
panels(b,6,1,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 6 L=3.7m floor4
panels(b,7,2,0.8,3.2,w=1.15,arch=True,door_at=None)  # edge 7 L=8.9m floor0
panels(b,7,2,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 7 L=8.9m floor1
panels(b,7,2,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 7 L=8.9m floor2
panels(b,7,2,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 7 L=8.9m floor3
panels(b,7,2,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 7 L=8.9m floor4
panels(b,8,1,0.8,3.2,w=1.15,arch=True,door_at=None)  # edge 8 L=5.5m floor0
panels(b,8,1,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 8 L=5.5m floor1
panels(b,8,1,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 8 L=5.5m floor2
panels(b,8,1,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 8 L=5.5m floor3
panels(b,8,1,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 8 L=5.5m floor4
panels(b,9,3,0.8,3.2,w=1.15,arch=True,door_at=None)  # edge 9 L=11.0m floor0
panels(b,9,3,4.6,7.0,w=1.05,arch=False,door_at=None)  # edge 9 L=11.0m floor1
panels(b,9,3,8.0,10.4,w=1.05,arch=False,door_at=None)  # edge 9 L=11.0m floor2
panels(b,9,3,11.4,13.8,w=1.05,arch=False,door_at=None)  # edge 9 L=11.0m floor3
panels(b,9,3,14.8,16.4,w=1.0,arch=False,door_at=None)  # edge 9 L=11.0m floor4
band(b,3.8,4.2,'trim',0.18); band(b,16.4,17.3,'trim',0.3)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c)
for t in (0.18,0.82):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.8; y=a[1]+(c[1]-a[1])*t+n[1]*0.8; prism(b,x,y,1.35,3.6,16.6,mat='wall',n=8)
b.porch(FRONT,width_frac=0.14,h=3.8,depth=1.3)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 5st red face brick Jacobethan U-plan 50x96ft west front 3 bays each side center, 4st galvanized oriel bays over segmental tripartite ground, patterned brick/tile spandrels lozenge, parapet gables, terra-cotta arched entry balconet; photos north/west + west detail', 'Queue footprint 447m2 height 7.21952486038208 floors 5 score 99.4 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height 7.2m understates 5 stories; eave modelled 16.8m from nomination/photo')
