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
 {'gersId':'85b953de-5e22-48f9-832e-436593efad9f','version':1,
  'outline':[[-123.1122147,45.5201615],[-123.1122121,45.5202729],[-123.1125708,45.5202769],[-123.1125734,45.5201655],[-123.1122147,45.5201615]]},
]
footprints.use(FOOTPRINTS, name='Woods and Caples General Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='85003028'; AZ=119
# Woods and Caples General Store, Forest Grove — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st Italianate brick store east facade 3 projecting 2nd-floor bays paired sash, storefront diagonal entry, brick pilasters modillions, dentiled beltcourse, bracketed cornice pent roof, detached warehouse rear; photos principal east facade
b=B(REF,wall=(0.58, 0.4, 0.33),roof=(0.36, 0.34, 0.32),trim=(0.84, 0.79, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=8.8; TOTAL=9.6; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,3,0.6,3.6,w=2.0,arch=False,door_at=1)  # edge 0 L=12.3m floor0
panels(b,0,3,5.0,7.8,w=1.2,arch=False,door_at=None)  # edge 0 L=12.3m floor1
panels(b,1,7,0.6,3.6,w=2.0,arch=False,door_at=None)  # edge 1 L=28.0m floor0
panels(b,1,7,5.0,7.8,w=1.2,arch=False,door_at=None)  # edge 1 L=28.0m floor1
panels(b,2,3,0.6,3.6,w=2.0,arch=False,door_at=None)  # edge 2 L=12.3m floor0
panels(b,2,3,5.0,7.8,w=1.2,arch=False,door_at=None)  # edge 2 L=12.3m floor1
panels(b,3,7,0.6,3.6,w=2.0,arch=False,door_at=None)  # edge 3 L=28.0m floor0
panels(b,3,7,5.0,7.8,w=1.2,arch=False,door_at=None)  # edge 3 L=28.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for t in (0.2,0.5,0.8):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.65; y=a[1]+(c[1]-a[1])*t+n[1]*0.65; b.box('wall',x,y,4.4,8.5,2.6,1.3,yaw=yaw); b.box('glass',x+n[0]*0.45,y+n[1]*0.45,5.0,7.8,1.8,0.5,yaw=yaw); cone(b,x,y,1.7,8.5,9.3,mat='roof',n=4)
band(b,4.0,4.4,'trim',0.18); band(b,8.5,9.15,'trim',0.3)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 2st Italianate brick store east facade 3 projecting 2nd-floor bays paired sash, storefront diagonal entry, brick pilasters modillions, dentiled beltcourse, bracketed cornice pent roof, detached warehouse rear; photos principal east facade', 'Queue footprint 347m2 height 10.6 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 347m2/28x12.8m merges 2st store with detached 1913 warehouse across 10ft gap into one rectangle; modelled on footprint, needs rematch',mismatch='footprint-merged-store-warehouse',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
