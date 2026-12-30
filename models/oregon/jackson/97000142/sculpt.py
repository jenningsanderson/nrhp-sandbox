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
 {'gersId':'e1ddb935-180d-4781-88fc-41e59bb681d4','version':1,
  'outline':[[-122.7147641,42.1977538],[-122.7148093,42.1977658],[-122.7148083,42.1976828],[-122.7148047,42.1976596],[-122.7147149,42.1976312],[-122.7144027,42.1975322],[-122.7143534,42.1976194],[-122.714564,42.1976873],[-122.7147641,42.1977538]]},
]
footprints.use(FOOTPRINTS, name='Whittle Garage Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='97000142'; AZ=97
# Whittle Garage Building, Ashland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1st poured-concrete Western Falsefront garage 42x100ft, east 3-bay facade large bifold freight doors +2 plate windows transom band, 5-part stepped parapet, modified hip roof wood/fiberglass monitor ridge; photos east facade + interior
b=B(REF,wall=(0.74, 0.7, 0.64),roof=(0.38, 0.36, 0.34),trim=(0.88, 0.85, 0.8),accent=(0.25, 0.3, 0.28))
EAVE=4.7; TOTAL=6.4; FRONT=5
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=True)
panels(b,0,1,0.7,3.6,w=2.0,arch=False,door_at=None)  # edge 0 L=4.0m floor0
panels(b,1,3,0.7,3.6,w=2.0,arch=False,door_at=None)  # edge 1 L=9.2m floor0
panels(b,2,1,0.7,3.6,w=2.0,arch=False,door_at=None)  # edge 2 L=2.6m floor0
panels(b,3,2,0.7,3.6,w=2.0,arch=False,door_at=None)  # edge 3 L=8.0m floor0
panels(b,4,8,0.7,3.6,w=2.0,arch=False,door_at=None)  # edge 4 L=28.0m floor0
panels(b,5,3,0.7,3.6,w=2.0,arch=False,door_at=1)  # edge 5 L=10.5m floor0
panels(b,6,5,0.7,3.6,w=2.0,arch=False,door_at=None)  # edge 6 L=18.9m floor0
panels(b,7,5,0.7,3.6,w=2.0,arch=False,door_at=None)  # edge 7 L=18.1m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k,hh in enumerate((5.4,6.1,6.8,6.1,5.4)):
 t=0.1+0.2*k; x=a[0]+(c[0]-a[0])*t+n[0]*0.3; y=a[1]+(c[1]-a[1])*t+n[1]*0.3; b.box('wall',x,y,4.4,hh,2.1,0.4,yaw=yaw)
b.box('glass',bcx,bcy,5.6,6.9,20,2.2,yaw=-0.42)
b.chimney(-6,4,7.2)
# Independent review fix: modified-hip roof was a long slab detached from the stepped-parapet facade; rebuilt footprint-following hip, monitor retained.
finish(b,EAVE,TOTAL,['Nomination: 1st poured-concrete Western Falsefront garage 42x100ft, east 3-bay facade large bifold freight doors +2 plate windows transom band, 5-part stepped parapet, modified hip roof wood/fiberglass monitor ridge; photos east facade + interior', 'Queue footprint 413m2 height None floors None score 140.0 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
