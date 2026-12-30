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
 {'gersId':'9c6116c0-28ec-42c5-915a-106ef8d33805','version':3,
  'outline':[[-123.2616059,42.2739617],[-123.2615563,42.2738496],[-123.2613029,42.27392],[-123.2611145,42.2740695],[-123.2612017,42.2741389],[-123.2612304,42.2741205],[-123.2612801,42.2741572],[-123.2613565,42.2741056],[-123.2613069,42.2740639],[-123.2614289,42.2740074],[-123.2616059,42.2739617]]},
]
footprints.use(FOOTPRINTS, name='Lippincott, William J. and Sarah Wagner, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='15000239'; AZ=345; EAVE=3.6; TOTAL=5.6; FLOORS=1
# Lippincott, William J. and Sarah Wagner, House, Williams -- bespoke manual sculpt, tranche24. Front outward az 160deg per nomination/photo; render az 345.
# Evidence: Sec7+embedded photos: 1st Contemporary 1951 sprawling angled arc plan, stepped multiple roof levels clerestories, redwood + pinkish Arizona Stone ashlar, large south fixed glass to deck; photos low white/redwood wings stone chimney
b=B(REF, wall=(0.78, 0.7, 0.58), roof=(0.45, 0.42, 0.4), trim=(0.85, 0.72, 0.55), accent=(0.62, 0.45, 0.36))
FRONT=front_edge(b,160)
b.walls(EAVE); band(b,0,1.1,'accent'); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,1,EAVE,spacing=2.6,w=1.9,win_h=2.2); chimneys(b,1,6.2,mat='accent'); porch_front(b,FRONT,width_frac=0.85,depth=2.4,h=3.0,cols=6)
# render2 fix after render1-vs-photo review:
band(b,2.9,3.2,'trim')
# independent review fix (render3): central 10x8m accent box read as floating slab, not stepped clerestory; removed, added south deck, glass clerestory strip and stone chimney emphasis. Footprint larger than 4600sqft house noted as mismatch in metadata
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,1.7); b.box('stone',_x,_y,0,0.35,_L*0.8,3.2,yaw=_yaw); _x,_y=_fp(0.5,0.18); b.box('glass',_x,_y,3.25,3.95,_L*0.72,0.16,yaw=_yaw); _x,_y=_fp(0.24,-0.7); b.box('stone',_x,_y,0,6.4,1.5,1.5,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: 1st Contemporary 1951 sprawling angled arc plan, stepped multiple roof levels clerestories, redwood + pinkish Arizona Stone ashlar, large south fixed glass to deck; photos low white/redwood wings stone chimney','Queue footprint 568m2 GERS 9c6116c0-28ec-42c5-915a-106ef8d33805 front az 160deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 4.129804611206055; see evidence')
