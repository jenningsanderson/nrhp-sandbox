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
 {'gersId':'46f7d69a-b65d-4730-94b7-bcb5963ae170','version':1,
  'outline':[[-122.6609037,45.5174514],[-122.6609053,45.5175708],[-122.661029,45.51757],[-122.6611564,45.5175692],[-122.6611549,45.5174498],[-122.6609037,45.5174514]]},
]
footprints.use(FOOTPRINTS, name='West, Nathaniel, Buildings')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84003095'; AZ=121
# West, Nathaniel, Buildings, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: two side-by-side brick commercial buildings 1892 Italianate +1896 Streetcar Era, 51x65ft main, corbelled pilasters/bays, belt course, recessed panels, storefront transoms; photo principal east facade both buildings
b=B(REF,wall=(0.58, 0.4, 0.32),roof=(0.35, 0.33, 0.3),trim=(0.8, 0.74, 0.64),accent=(0.25, 0.3, 0.28))
EAVE=10.2; TOTAL=11.0; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,6,0.6,3.4,w=1.6,arch=False,door_at=3)  # edge 0 L=13.2m floor0
panels(b,0,6,4.6,6.8,w=1.0,arch=True,door_at=None)  # edge 0 L=13.2m floor1
panels(b,0,6,7.8,9.8,w=1.0,arch=True,door_at=None)  # edge 0 L=13.2m floor2
panels(b,1,3,0.6,3.4,w=1.6,arch=False,door_at=None)  # edge 1 L=9.6m floor0
panels(b,1,3,4.6,6.8,w=1.0,arch=True,door_at=None)  # edge 1 L=9.6m floor1
panels(b,1,3,7.8,9.8,w=1.0,arch=True,door_at=None)  # edge 1 L=9.6m floor2
panels(b,2,3,0.6,3.4,w=1.6,arch=False,door_at=None)  # edge 2 L=9.9m floor0
panels(b,2,3,4.6,6.8,w=1.0,arch=True,door_at=None)  # edge 2 L=9.9m floor1
panels(b,2,3,7.8,9.8,w=1.0,arch=True,door_at=None)  # edge 2 L=9.9m floor2
panels(b,3,4,0.6,3.4,w=1.6,arch=False,door_at=None)  # edge 3 L=13.2m floor0
panels(b,3,4,4.6,6.8,w=1.0,arch=True,door_at=None)  # edge 3 L=13.2m floor1
panels(b,3,4,7.8,9.8,w=1.0,arch=True,door_at=None)  # edge 3 L=13.2m floor2
panels(b,4,6,0.6,3.4,w=1.6,arch=False,door_at=None)  # edge 4 L=19.6m floor0
panels(b,4,6,4.6,6.8,w=1.0,arch=True,door_at=None)  # edge 4 L=19.6m floor1
panels(b,4,6,7.8,9.8,w=1.0,arch=True,door_at=None)  # edge 4 L=19.6m floor2
band(b,3.7,4.05,'trim',0.16); band(b,9.9,10.55,'trim',0.26)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.box('trim',a[0]+(c[0]-a[0])*0.5+n[0]*0.25,a[1]+(c[1]-a[1])*0.5+n[1]*0.25,0,10.6,0.5,0.5,yaw=yaw)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: two side-by-side brick commercial buildings 1892 Italianate +1896 Streetcar Era, 51x65ft main, corbelled pilasters/bays, belt course, recessed panels, storefront transoms; photo principal east facade both buildings', 'Queue footprint 260m2 height None floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
