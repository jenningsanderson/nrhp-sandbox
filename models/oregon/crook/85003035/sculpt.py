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
 {'gersId':'5a08c62d-2d7c-4c3d-bf59-c4fdc6686022','version':1,
  'outline':[[-120.8472597,44.3028179],[-120.8475768,44.302817],[-120.847575,44.3025042],[-120.8472579,44.3025051],[-120.8472597,44.3028179]]},
]
footprints.use(FOOTPRINTS, name='Old First National Bank of Prineville, and Foster and Hyde Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='85003035'; AZ=-150
# Old First National Bank of Prineville, and Foster and Hyde Store, Prineville — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1st quarry-faced basalt bank 30x80ft bowed corner entrance, semicircular/elliptical arched bays radiating voussoirs, cast-stone frieze modillion cornice parapet crest, adjoining brick Italianate store; photos north face Third St + west end
b=B(REF,wall=(0.42, 0.38, 0.36),roof=(0.36, 0.34, 0.32),trim=(0.82, 0.78, 0.7),accent=(0.25, 0.3, 0.28))
b.colors['brick']=(0.58, 0.4, 0.33)
EAVE=6.6; TOTAL=7.4; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,4,0.7,5.2,w=2.3,arch=True,door_at=2)  # edge 0 L=25.3m floor0
panels(b,1,6,0.7,5.2,w=2.3,arch=True,door_at=None)  # edge 1 L=34.6m floor0
panels(b,2,5,0.7,5.2,w=2.3,arch=True,door_at=None)  # edge 2 L=25.3m floor0
panels(b,3,6,0.7,5.2,w=2.3,arch=True,door_at=None)  # edge 3 L=34.6m floor0
band(b,5.7,6.25,'trim',0.24); band(b,6.55,7.15,'trim',0.3)
prism(b,bcx+11.8,bcy+16.2,2.6,0,7.6,mat='wall',n=12)
band(b,0,1.1,'brick',0.05)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 1st quarry-faced basalt bank 30x80ft bowed corner entrance, semicircular/elliptical arched bays radiating voussoirs, cast-stone frieze modillion cornice parapet crest, adjoining brick Italianate store; photos north face Third St + west end', 'Queue footprint 879m2 height None floors None score 99.9 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 879m2/25x34.7m oversize vs 50x80ft tax lot (372m2) bank+store; merges adjacent mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
