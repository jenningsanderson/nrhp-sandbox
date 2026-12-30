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
 {'gersId':'7532b1a5-db79-43c8-b690-5b292ba0a86a','version':1,
  'outline':[[-122.8484463,44.7048925],[-122.8487966,44.7048907],[-122.8487959,44.7048236],[-122.8484456,44.7048254],[-122.8484463,44.7048925]]},
]
footprints.use(FOOTPRINTS, name='Perry, E.C., Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='98000604'; AZ=-60
# Perry, E.C., Building, Scio — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st brick vernacular Italianate 23x86ft flat roof corbelled cornice, west 3 segmental 2nd bays display windows cast-iron pilasters cant entry awning transom band, south 6 segmental windows painted sign, concrete skim coat; photos west front + south
b=B(REF,wall=(0.74, 0.68, 0.6),roof=(0.38, 0.36, 0.34),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.3, 0.28))
EAVE=8.2; TOTAL=9.0; FRONT=1
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,12,0.6,3.8,w=1.6,arch=False,door_at=None)  # edge 0 L=27.7m floor0
panels(b,0,12,5.2,7.6,w=0.95,arch=True,door_at=None)  # edge 0 L=27.7m floor1
panels(b,1,3,0.6,3.8,w=1.6,arch=False,door_at=1)  # edge 1 L=7.4m floor0
panels(b,1,3,5.2,7.6,w=0.95,arch=True,door_at=None)  # edge 1 L=7.4m floor1
panels(b,2,12,0.6,3.8,w=1.6,arch=False,door_at=None)  # edge 2 L=27.7m floor0
panels(b,2,12,5.2,7.6,w=0.95,arch=True,door_at=None)  # edge 2 L=27.7m floor1
panels(b,3,3,0.6,3.8,w=1.6,arch=False,door_at=None)  # edge 3 L=7.4m floor0
panels(b,3,3,5.2,7.6,w=0.95,arch=True,door_at=None)  # edge 3 L=7.4m floor1
band(b,4.15,4.5,'trim',0.16); band(b,7.9,8.55,'trim',0.24)
b.porch(FRONT,width_frac=0.9,h=4.0,depth=1.6)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 2st brick vernacular Italianate 23x86ft flat roof corbelled cornice, west 3 segmental 2nd bays display windows cast-iron pilasters cant entry awning transom band, south 6 segmental windows painted sign, concrete skim coat; photos west front + south', 'Queue footprint 207m2 height None floors None score 99.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
