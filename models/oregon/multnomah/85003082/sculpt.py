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
 {'gersId':'6f19622d-5617-4040-a566-d1daa2564a0c','version':1,
  'outline':[[-122.6752522,45.5169842],[-122.6751953,45.5170886],[-122.675539,45.5171807],[-122.6755745,45.5171156],[-122.6755959,45.5170763],[-122.6752522,45.5169842]]},
]
footprints.use(FOOTPRINTS, name='Powers, Ira F., Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='85003082'; AZ=214; EAVE=22.5; TOTAL=24.0; FLOORS=6
# Powers, Ira F., Building, Portland -- bespoke manual sculpt, tranche24. Front outward az 291deg per nomination/photo; render az 214.
# Evidence: Sec7+photos: 6st Commercial Style buff pressed-brick piers on brick base, five bays N/W tripartite windows, plate-glass storefronts 45deg NW corner entrance; photo Director's Building buff grid awning
b=B(REF, wall=(0.78, 0.66, 0.52), roof=(0.42, 0.4, 0.38), trim=(0.88, 0.82, 0.72), accent=(0.6, 0.48, 0.4))
FRONT=front_edge(b,291)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,4.2,4.7,'trim'); band(b,21.7,22.5,'trim',off=0.28); openings(b,FRONT,6,EAVE,spacing=4.0,w=2.0,storefront=True,win_h=1.9); awning_front(b,FRONT,h=3.8)
# render2 fix after render1-vs-photo review:
# independent review fix (render3): parapet crests + duplicated storefront panels not evidenced; removed both, added 45-degree corner entrance panel emphasis. Held fragment confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.97,0.35); b.box('glass',_x,_y,0.2,3.9,2.4,0.5,yaw=_yaw+0.785)

finish(b,EAVE,TOTAL,["Sec7+photos: 6st Commercial Style buff pressed-brick piers on brick base, five bays N/W tripartite windows, plate-glass storefronts 45deg NW corner entrance; photo Director's Building buff grid awning",'Queue footprint 357m2 GERS 6f19622d-5617-4040-a566-d1daa2564a0c front az 291deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 357m2 vs 100x100ft parcel building (929m2); fragment only, needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 12.7; see evidence')
