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
 {'gersId':'b0d6b5e3-00e7-4192-8901-30f48a172249','version':2,
  'outline':[[-122.6773266,45.5195747],[-122.677038,45.5201077],[-122.6771744,45.5201439],[-122.6774228,45.52021],[-122.6775016,45.5200644],[-122.6775679,45.519942],[-122.6777114,45.519677],[-122.6773266,45.5195747]]},
]
footprints.use(FOOTPRINTS, name='Lipman--Wolfe and Company Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='88001531'; AZ=214; EAVE=38.0; TOTAL=41.9; FLOORS=10
# Lipman--Wolfe and Company Building, Portland -- bespoke manual sculpt, tranche24. Front outward az 291deg per nomination/photo; render az 214.
# Evidence: Sec7+photos: 10st+mezzanine Commercial Style steel frame white glazed terra-cotta, 100x200ft lot fronts Washington/Alder/Fifth, regular bay grid storefront base cornice; photo NE corner white grid tower
b=B(REF, wall=(0.9, 0.87, 0.8), roof=(0.42, 0.4, 0.38), trim=(0.95, 0.93, 0.88), accent=(0.6, 0.55, 0.48))
FRONT=front_edge(b,291)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,7.6,8.1,'trim'); band(b,36.6,38.0,'trim',off=0.3); openings(b,FRONT,10,EAVE,spacing=4.2,w=1.7,storefront=True,win_h=1.9)
# render2 fix after render1-vs-photo review:
awning_front(b,FRONT,h=4.2)
# independent review fix (render3): floating parapet crests not evidenced on terra-cotta grid block; removed, added mechanical penthouse/elevator mass on bare flat roof (Sec7)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.box('trim',b.cx,b.cy,EAVE,TOTAL-0.4,15,10); b.box('accent',b.cx+7,b.cy,EAVE,TOTAL,5,6)

finish(b,EAVE,TOTAL,['Sec7+photos: 10st+mezzanine Commercial Style steel frame white glazed terra-cotta, 100x200ft lot fronts Washington/Alder/Fifth, regular bay grid storefront base cornice; photo NE corner white grid tower','Queue footprint 2036m2 GERS b0d6b5e3-00e7-4192-8901-30f48a172249 front az 291deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch='footprint 2036m2 somewhat larger than 100x200ft lot (1858m2); block mass retained, uniform height approximation',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 41.9; see evidence')
