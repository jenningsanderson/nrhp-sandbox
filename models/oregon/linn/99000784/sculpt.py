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
 {'gersId':'b6c31e8a-c006-4c9a-a407-5b0243826419','version':4,
  'outline':[[-122.7417509,44.7519754],[-122.7419232,44.751976],[-122.7419249,44.7517452],[-122.7417527,44.7517446],[-122.7417509,44.7519754]]},
]
footprints.use(FOOTPRINTS, name='Ryan, Michael and Mary, Barn')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='99000784'; AZ=55; EAVE=5.2; TOTAL=9.6; FLOORS=2
# Ryan, Michael and Mary, Barn, Scio -- bespoke manual sculpt, tranche24. Front outward az 90deg per nomination/photo; render az 55.
# Evidence: Sec7+photos: Pennsylvania forebay barn 36x80ft lower 40x80 upper, gambrel metal roof flared eaves, red drop/metal siding white trim, west forebay overhang joists, east ramp roller doors, many 4-light lower windows; photos dark red gambrel light metal roof
b=B(REF, wall=(0.58, 0.24, 0.2), roof=(0.72, 0.72, 0.7), trim=(0.9, 0.88, 0.84), accent=(0.45, 0.3, 0.24))
FRONT=front_edge(b,90)
b.walls(EAVE); band(b,0,0.8,'stone'); band(b,4.7,5.2,'trim',off=0.35); b.gable_roof(EAVE,TOTAL,hip=False,axis=[0,1]); openings(b,FRONT,2,EAVE,spacing=3.2,w=0.8); panels(b,FRONT,2,0.2,3.8,w=2.6)
# render2 fix after render1-vs-photo review:
band(b,2.5,2.85,'trim',off=0.4)
# independent review fix (render3): shallow gable + trim band did not read Pennsylvania forebay gambrel barn; added gambrel shoulder planes, forebay overhang slab + white-trim roller doors
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _s in (-1,1):
 _x,_y=_fp(0.5,_s*2.4); b.box('roof',_x,_y,EAVE+0.55,EAVE+0.85,_L*0.88,3.6,yaw=_yaw)
_x,_y=_fp(0.5,1.15); b.box('wall',_x,_y,4.55,4.95,_L*0.9,2.3,yaw=_yaw); panels(b,FRONT,2,0.15,3.7,w=2.7,mat='trim')

finish(b,EAVE,TOTAL,['Sec7+photos: Pennsylvania forebay barn 36x80ft lower 40x80 upper, gambrel metal roof flared eaves, red drop/metal siding white trim, west forebay overhang joists, east ramp roller doors, many 4-light lower windows; photos dark red gambrel light metal roof','Queue footprint 350m2 GERS b6c31e8a-c006-4c9a-a407-5b0243826419 front az 90deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch='footprint 350m2 vs 40x80ft upper/forebay plate (297m2); eaves/forebay allowance, milkhouse not modelled',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
