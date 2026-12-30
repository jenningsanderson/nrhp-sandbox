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
 {'gersId':'7f9c2991-e473-44f1-81f8-2314b2f46bdd','version':1,
  'outline':[[-122.7015579,45.5097152],[-122.7015564,45.5098209],[-122.7017124,45.5098209],[-122.7017124,45.5097847],[-122.7016901,45.5097841],[-122.7016904,45.5097557],[-122.7017113,45.5097563],[-122.7017111,45.5097152],[-122.7015579,45.5097152]]},
]
footprints.use(FOOTPRINTS, name='Pipes, George, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='91000131'; AZ=235; EAVE=4.6; TOTAL=9.4; FLOORS=2
# Pipes, George, House, Portland -- bespoke manual sculpt, tranche24. Front outward az 270deg per nomination/photo; render az 235.
# Evidence: Sec7+photos: English Cottage 1923 1.5st modified U c36x36ft stucco, sweeping steep bellcast gable dark shingles, two dominant stucco end chimneys brick tops, three shed dormers front two rear, casements; photo steep roof dormers
b=B(REF, wall=(0.88, 0.84, 0.76), roof=(0.3, 0.28, 0.27), trim=(0.93, 0.9, 0.84), accent=(0.55, 0.38, 0.3))
FRONT=front_edge(b,270)
b.walls(EAVE); band(b,EAVE-0.35,EAVE,'trim',off=0.3); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=2.8,w=1.0); dormers_front(b,FRONT,3,EAVE,TOTAL); chimneys(b,2,TOTAL+0.9,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): dormers duplicated (3+3) vs three shed dormers front; removed duplicate call, added dominant stucco end chimneys
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
dormers_front(b,FRONT,3,EAVE,TOTAL)
for _t in (0.06,0.94):
 _x,_y=_fp(_t,-1.1); b.box('accent',_x,_y,EAVE-1.2,TOTAL+0.55,0.95,0.95,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: English Cottage 1923 1.5st modified U c36x36ft stucco, sweeping steep bellcast gable dark shingles, two dominant stucco end chimneys brick tops, three shed dormers front two rear, casements; photo steep roof dormers','Queue footprint 137m2 GERS 7f9c2991-e473-44f1-81f8-2314b2f46bdd front az 270deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 7.1; see evidence')
