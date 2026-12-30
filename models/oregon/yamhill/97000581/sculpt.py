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
 {'gersId':'c56fc462-82dd-43bc-a692-aea32f052e51','version':2,
  'outline':[[-122.967841,45.30406],[-122.9680932,45.3040599],[-122.9680931,45.3039359],[-122.967967,45.3039359],[-122.967841,45.3039359],[-122.967841,45.30406]]},
]
footprints.use(FOOTPRINTS, name='Minthorn Hall')
from _t10_helpers import *
from _oregon_finish import finish
REF='97000581'; AZ=180
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Minthorn Hall 1887/1892/1939 2st 40x60ft shingle,hip roof widow's walk originally,dormers,paired front windows,photo S elevation central pedimented portico 2 cols,shingle siding,hip roof,5-bay sides
b=B(REF,wall=(0.78, 0.74, 0.66),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=7.4; TOTAL=9.2; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
columns_front(b,FRONT,2,3.8,2.0,0.3)
pediment_front(b,FRONT,4.2,5.4,0.32,2.0)
dormers_front(b,FRONT,2,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): portico enlarged to photo scale, widow's-walk rail box on hip
b.box('trim',b.cx,b.cy,9.0,9.45,4.5,2.2)
finish(b,EAVE,TOTAL,["Minthorn Hall 1887/1892/1939 2st 40x60ft shingle,hip roof widow's walk originally,dormers,paired front windows,photo S elevation central pedimented portico 2 cols,shingle siding,hip roof,5-bay sides",'Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=330,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
