# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9de34990-b435-4e04-942a-85fa89d46e01','version':2,
  'outline':[[-124.0619767,44.6383092],[-124.0622978,44.6383045],[-124.0622935,44.6381537],[-124.0621272,44.6381561],[-124.0621286,44.6382055],[-124.0619738,44.6382077],[-124.0619767,44.6383092]]},
]
footprints.use(FOOTPRINTS, name='New Cliff House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='86002962'; AZ=56; EAVE=9.6; TOTAL=13.2; FLOORS=3
# New Cliff House, Newport -- bespoke manual sculpt, tranche24. Front outward az 89deg per nomination/photo; render az 56.
# Evidence: Sec7+photos: L-shaped cross-gabled Craftsman hotel 1913, 3st east 4st ocean west, shingle walls, intersecting gables one higher, balconies/fire escapes; photos tall shingled gable east, long north side
b=B(REF, wall=(0.55, 0.48, 0.42), roof=(0.36, 0.32, 0.28), trim=(0.85, 0.8, 0.72), accent=(0.45, 0.35, 0.28))
FRONT=front_edge(b,89)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,3,EAVE,spacing=3.0,w=1.0); balconies_front(b,FRONT,3,EAVE,count=2); dormers_front(b,FRONT,1,EAVE,TOTAL)
# render2 fix after render1-vs-photo review:
chimneys(b,1,TOTAL+0.4,mat='accent')
# independent review fix (render3): parapet crests not on steep shingle hotel; removed, added east cross-gable panel + balcony rails emphasis. Held confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.tri('wall',b.P(_fp(0.34,0.16),EAVE-0.2),b.P(_fp(0.66,0.16),EAVE-0.2),b.P(_fp(0.5,0.16),TOTAL+0.3)); balconies_front(b,FRONT,3,EAVE,count=2)

finish(b,EAVE,TOTAL,['Sec7+photos: L-shaped cross-gabled Craftsman hotel 1913, 3st east 4st ocean west, shingle walls, intersecting gables one higher, balconies/fire escapes; photos tall shingled gable east, long north side','Queue footprint 360m2 GERS 9de34990-b435-4e04-942a-85fa89d46e01 front az 89deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 360m2 vs c.80x30ft +10x27ft projection (c.250m2); merges auxiliary/addition mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
