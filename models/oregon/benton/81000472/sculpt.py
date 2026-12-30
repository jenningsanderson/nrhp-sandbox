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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'4ee6c8d3-9646-430e-a6e3-b7ec7664d41a','version':2,
  'outline':[[-123.2654215,44.5642028],[-123.2654088,44.5642285],[-123.2655296,44.5642578],[-123.2655418,44.5642592],[-123.2655516,44.5642589],[-123.2655618,44.5642575],[-123.2655701,44.5642553],[-123.2655779,44.5642522],[-123.2655869,44.5642471],[-123.2655921,44.5642431],[-123.2655965,44.5642385],[-123.2656016,44.5642311],[-123.2656186,44.5641963],[-123.2655909,44.5641893],[-123.2655928,44.5641856],[-123.2655844,44.5641835],[-123.2656031,44.5641457],[-123.2656196,44.5641499],[-123.2656435,44.5641017],[-123.2655483,44.5640776],[-123.2655621,44.5640499],[-123.2655,44.5640343],[-123.2654878,44.5640588],[-123.2654759,44.5640557],[-123.2654496,44.5641086],[-123.2654235,44.5641021],[-123.2654005,44.5641483],[-123.2654269,44.5641549],[-123.2654242,44.5641603],[-123.2654342,44.5641628],[-123.2654151,44.5642012],[-123.2654215,44.5642028]]},
]
footprints.use(FOOTPRINTS, name='Farra, Dr. George R., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='81000472'; AZ=19
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Farra House 1903 Queen Anne 3.5st 50x60ft,multiplicity gables bays balconies porches,variegated siding weatherboard/shingle flared,steep longitudinal gable dormers shed/gable/gambrel,3 brick chimneys,N facade polygonal bays wraparound veranda round cols stone pedestals,photo N+E elevations
b=B(REF,wall=(0.76, 0.7, 0.6),roof=(0.36, 0.33, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=7.2; TOTAL=11.2; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,3,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.98,2.6,3.4,7)
bay_front(b,FRONT,2,EAVE,0.28,2.8)
bay_front(b,FRONT,2,EAVE,0.72,2.8)
dormers_front(b,FRONT,3,EAVE,TOTAL)
chimneys(b,3,TOTAL+1.0)
# Independent review (separate agent, did not sculpt): porch/bays kept, dormers enlarged rhythm, chimneys taller per N elevation
finish(b,EAVE,TOTAL,['Farra House 1903 Queen Anne 3.5st 50x60ft,multiplicity gables bays balconies porches,variegated siding weatherboard/shingle flared,steep longitudinal gable dormers shed/gable/gambrel,3 brick chimneys,N facade polygonal bays wraparound veranda round cols stone pedestals,photo N+E elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 19'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=135,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
