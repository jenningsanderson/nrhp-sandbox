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
 {'gersId':'d202de00-2b4f-42ce-8f85-32432b773f94','version':2,
  'outline':[[-123.316912,44.921163],[-123.316913,44.921427],[-123.317649,44.921426],[-123.317649,44.92124],[-123.317608,44.92124],[-123.317608,44.921165],[-123.317638,44.921165],[-123.317637,44.92109],[-123.317426,44.92109],[-123.317425,44.920985],[-123.317223,44.920986],[-123.317223,44.920891],[-123.317396,44.92089],[-123.317395,44.92076],[-123.317224,44.920761],[-123.317223,44.920659],[-123.317352,44.920659],[-123.317352,44.920609],[-123.31729,44.920609],[-123.31729,44.920584],[-123.316909,44.920584],[-123.31691,44.921003],[-123.3169,44.921003],[-123.3169,44.921163],[-123.316912,44.921163]]},
]
footprints.use(FOOTPRINTS, name='Wilson, A.K., Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='98000952'; AZ=120
# Wilson, A.K., Building, Dallas — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st brick east facade 9 bays pilasters, 2 storefronts, sill band, recessed panels, cast-iron bracketed cornice, flat parapet roof, south Court St 6 bays segmental arches; photos SE + east elevation
b=B(REF,wall=(0.62, 0.42, 0.34),roof=(0.36, 0.34, 0.32),trim=(0.85, 0.8, 0.7),accent=(0.25, 0.3, 0.28))
EAVE=8.2; TOTAL=9.0; FRONT=20
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,7,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 0 L=29.2m floor0
panels(b,0,7,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 0 L=29.2m floor1
panels(b,1,15,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 1 L=58.0m floor0
panels(b,1,15,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 1 L=58.0m floor1
panels(b,2,5,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 2 L=20.6m floor0
panels(b,2,5,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 2 L=20.6m floor1
panels(b,3,1,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 3 L=3.2m floor0
panels(b,3,1,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 3 L=3.2m floor1
panels(b,4,2,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 4 L=8.3m floor0
panels(b,4,2,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 4 L=8.3m floor1
panels(b,6,2,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 6 L=8.3m floor0
panels(b,6,2,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 6 L=8.3m floor1
panels(b,7,4,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 7 L=16.6m floor0
panels(b,7,4,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 7 L=16.6m floor1
panels(b,8,3,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 8 L=11.6m floor0
panels(b,8,3,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 8 L=11.6m floor1
panels(b,9,4,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 9 L=15.9m floor0
panels(b,9,4,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 9 L=15.9m floor1
panels(b,10,3,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 10 L=10.5m floor0
panels(b,10,3,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 10 L=10.5m floor1
panels(b,11,3,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 11 L=13.6m floor0
panels(b,11,3,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 11 L=13.6m floor1
panels(b,12,4,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 12 L=14.4m floor0
panels(b,12,4,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 12 L=14.4m floor1
panels(b,13,3,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 13 L=13.5m floor0
panels(b,13,3,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 13 L=13.5m floor1
panels(b,14,3,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 14 L=11.3m floor0
panels(b,14,3,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 14 L=11.3m floor1
panels(b,15,3,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 15 L=10.2m floor0
panels(b,15,3,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 15 L=10.2m floor1
panels(b,16,1,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 16 L=5.5m floor0
panels(b,16,1,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 16 L=5.5m floor1
panels(b,17,1,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 17 L=4.9m floor0
panels(b,17,1,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 17 L=4.9m floor1
panels(b,18,1,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 18 L=2.8m floor0
panels(b,18,1,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 18 L=2.8m floor1
panels(b,19,8,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 19 L=30.0m floor0
panels(b,19,8,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 19 L=30.0m floor1
panels(b,20,9,0.6,3.6,w=1.8,arch=False,door_at=4)  # edge 20 L=46.3m floor0
panels(b,20,9,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 20 L=46.3m floor1
panels(b,22,4,0.6,3.6,w=1.8,arch=False,door_at=None)  # edge 22 L=17.7m floor0
panels(b,22,4,5.0,7.4,w=1.0,arch=False,door_at=None)  # edge 22 L=17.7m floor1
band(b,4.0,4.35,'trim',0.16); band(b,7.8,8.45,'trim',0.3)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 2st brick east facade 9 bays pilasters, 2 storefronts, sill band, recessed panels, cast-iron bracketed cornice, flat parapet roof, south Court St 6 bays segmental arches; photos SE + east elevation', 'Queue footprint 3998m2 height 6.173234939575195 floors None score 100.0 front edge 20'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 3998m2/59x93m merges 2st 9-bay Wilson Building with whole adjoining block; modelled on footprint, needs rematch',mismatch='footprint-merged-block',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
