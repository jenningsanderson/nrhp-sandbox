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
 {'gersId':'119b24b0-a019-454b-b7f3-22d65db0eba3','version':3,
  'outline':[[-122.887357,42.3248553],[-122.8872685,42.3248552],[-122.8872681,42.3249613],[-122.8873674,42.3249615],[-122.8873676,42.3248871],[-122.8873998,42.3248872],[-122.8873999,42.3248604],[-122.8874777,42.3248605],[-122.8874778,42.3248219],[-122.8874601,42.3248218],[-122.8874603,42.3247772],[-122.8872956,42.3247769],[-122.8872954,42.3248265],[-122.8873571,42.3248266],[-122.887357,42.3248553]]},
]
footprints.use(FOOTPRINTS, name='Liberty Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='78002292'; AZ=145; EAVE=14.5; TOTAL=15.4; FLOORS=4
# Liberty Building, Medford -- bespoke manual sculpt, tranche24. Front outward az 0deg per nomination/photo; render az 145.
# Evidence: Sec7+photos: 4st red-brick office, granite belt courses, flat-arched street windows, bracketed pressed-metal cornice projecting 3ft, granite coping, NE flagpole; photo dark brick corner block
b=B(REF, wall=(0.45, 0.25, 0.2), roof=(0.3, 0.28, 0.26), trim=(0.75, 0.7, 0.62), accent=(0.4, 0.38, 0.35))
FRONT=front_edge(b,0)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,7.0,7.35,'trim'); band(b,10.6,10.95,'trim'); band(b,14.1,14.5,'trim',off=0.28); openings(b,FRONT,4,EAVE,spacing=3.0,w=1.2,storefront=True)
# render2 fix after render1-vs-photo review:
band(b,3.5,3.85,'trim')
# independent review fix (render3): duplicated floating parapet crests (count1+count6) not in photo; removed both, added cornice band + NE flagpole. Held fragment confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,EAVE-0.65,EAVE-0.1,'trim',off=0.3); _x,_y=_fp(0.96,0); b.box('accent',_x,_y,EAVE,EAVE+3.4,0.14,0.14)

finish(b,EAVE,TOTAL,['Sec7+photos: 4st red-brick office, granite belt courses, flat-arched street windows, bracketed pressed-metal cornice projecting 3ft, granite coping, NE flagpole; photo dark brick corner block','Queue footprint 217m2 GERS 119b24b0-a019-454b-b7f3-22d65db0eba3 front az 0deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 217m2 vs nomination 47x140ft (611m2) four-story block; fragment only, needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 4.297916889190674; see evidence')
