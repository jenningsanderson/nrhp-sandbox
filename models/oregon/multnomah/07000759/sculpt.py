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
 {'gersId':'72a6eadd-ca28-417d-82be-ace75bffcb87','version':1,
  'outline':[[-122.6553993,45.5168541],[-122.6553965,45.5170962],[-122.6555872,45.5170973],[-122.6555931,45.5165815],[-122.655196,45.5165793],[-122.6551928,45.5168529],[-122.6553993,45.5168541]]},
]
footprints.use(FOOTPRINTS, name='Yale Union Laundry Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='07000759'; AZ=-60
# Yale Union Laundry Building, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st deep-red brick Italian Renaissance laundry +1927/1929 L additions, flat roofs half-story light monitor west, large arched ground windows paired narrow upper, cast-stone Egyptian Revival SW corner pilasters/entablature/parapet; embedded historic photo in Text (Photos PDF not digitized)
b=B(REF,wall=(0.52, 0.3, 0.25),roof=(0.36, 0.34, 0.32),trim=(0.84, 0.79, 0.69),accent=(0.25, 0.3, 0.28))
EAVE=9.4; TOTAL=10.8; FRONT=2
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,6,0.8,4.2,w=1.5,arch=True,door_at=None)  # edge 0 L=26.8m floor0
panels(b,0,6,5.6,8.4,w=0.95,arch=False,door_at=None)  # edge 0 L=26.8m floor1
panels(b,1,3,0.8,4.2,w=1.5,arch=True,door_at=None)  # edge 1 L=14.9m floor0
panels(b,1,3,5.6,8.4,w=0.95,arch=False,door_at=None)  # edge 1 L=14.9m floor1
panels(b,2,12,0.8,4.2,w=1.5,arch=True,door_at=6)  # edge 2 L=57.0m floor0
panels(b,2,12,5.6,8.4,w=0.95,arch=False,door_at=None)  # edge 2 L=57.0m floor1
panels(b,3,7,0.8,4.2,w=1.5,arch=True,door_at=None)  # edge 3 L=31.0m floor0
panels(b,3,7,5.6,8.4,w=0.95,arch=False,door_at=None)  # edge 3 L=31.0m floor1
panels(b,4,7,0.8,4.2,w=1.5,arch=True,door_at=None)  # edge 4 L=30.2m floor0
panels(b,4,7,5.6,8.4,w=0.95,arch=False,door_at=None)  # edge 4 L=30.2m floor1
panels(b,5,4,0.8,4.2,w=1.5,arch=True,door_at=None)  # edge 5 L=16.1m floor0
panels(b,5,4,5.6,8.4,w=0.95,arch=False,door_at=None)  # edge 5 L=16.1m floor1
band(b,4.6,5.0,'trim',0.18); band(b,9.0,9.65,'trim',0.28)
b.box('glass',bcx-8,bcy,9.4,11.2,4.5,34)
a,c=b.edges()[3]; n,L=b.outward(a,c)
for t in (0.06,0.2,0.34):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.3; y=a[1]+(c[1]-a[1])*t+n[1]*0.3; b.box('trim',x,y,0,9.6,0.7,0.55)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 2st deep-red brick Italian Renaissance laundry +1927/1929 L additions, flat roofs half-story light monitor west, large arched ground windows paired narrow upper, cast-stone Egyptian Revival SW corner pilasters/entablature/parapet; embedded historic photo in Text (Photos PDF not digitized)', 'Queue footprint 1344m2 height 13.7 floors None score 126.7 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
