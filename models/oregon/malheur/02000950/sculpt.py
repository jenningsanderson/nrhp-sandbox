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
 {'gersId':'c259be33-f877-4f72-afb7-f2f868b765e1','version':1,
  'outline':[[-117.2400156,43.9821898],[-117.2400185,43.9819997],[-117.2398185,43.9819981],[-117.2398145,43.9822597],[-117.2399857,43.982261],[-117.2399868,43.9821896],[-117.2400156,43.9821898]]},
]
footprints.use(FOOTPRINTS, name='Vale Drug Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='02000950'; AZ=35
# Vale Drug Store, Vale — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st Commercial 28x94ft, cream/red tuff stone 1st, red brick 2nd, belt course, brick entablature parapet flat roof, corner arched entry, south 2 display+3 upper, west 6 upper; photos historic+ext
b=B(REF,wall=(0.78, 0.68, 0.52),roof=(0.35, 0.33, 0.3),trim=(0.85, 0.78, 0.65),accent=(0.25, 0.3, 0.28))
b.colors['brick']=(0.56, 0.31, 0.23)
EAVE=7.4; TOTAL=8.0; FRONT=1
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,7,0.6,3.3,w=1.9,arch=False,door_at=None)  # edge 0 L=21.0m floor0
panels(b,0,7,4.7,6.7,w=1.0,arch=False,door_at=None)  # edge 0 L=21.0m floor1
panels(b,1,3,0.6,3.3,w=1.9,arch=False,door_at=0)  # edge 1 L=16.0m floor0
panels(b,1,3,4.7,6.7,w=1.0,arch=False,door_at=None)  # edge 1 L=16.0m floor1
panels(b,2,9,0.6,3.3,w=1.9,arch=False,door_at=None)  # edge 2 L=28.9m floor0
panels(b,2,9,4.7,6.7,w=1.0,arch=False,door_at=None)  # edge 2 L=28.9m floor1
panels(b,3,4,0.6,3.3,w=1.9,arch=False,door_at=None)  # edge 3 L=13.7m floor0
panels(b,3,4,4.7,6.7,w=1.0,arch=False,door_at=None)  # edge 3 L=13.7m floor1
panels(b,4,2,0.6,3.3,w=1.9,arch=False,door_at=None)  # edge 4 L=7.9m floor0
panels(b,4,2,4.7,6.7,w=1.0,arch=False,door_at=None)  # edge 4 L=7.9m floor1
band(b,3.75,7.35,'brick',0.06)
band(b,6.85,7.55,'brick',0.22)
band(b,3.55,3.85,'trim',0.14)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 2st Commercial 28x94ft, cream/red tuff stone 1st, red brick 2nd, belt course, brick entablature parapet flat roof, corner arched entry, south 2 display+3 upper, west 6 upper; photos historic+ext', 'Queue footprint 450m2 height None floors None score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 450m2/16x29m merges 28x94ft (245m2) 2st store with 1st north/east additions and adjacent mass; modelled on footprint, needs rematch',mismatch='footprint-merged-additions',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
