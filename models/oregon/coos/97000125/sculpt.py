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
 {'gersId':'07c8a12d-0ca1-4bb3-922e-bfec1f15efcd','version':4,
  'outline':[[-124.2156361,43.3678231],[-124.2159741,43.3678244],[-124.2159758,43.3675915],[-124.2156379,43.3675901],[-124.2156361,43.3678231]]},
]
footprints.use(FOOTPRINTS, name='Marshfield City Hall')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='97000125'; AZ=145; EAVE=10.6; TOTAL=12.2; FLOORS=2
# Marshfield City Hall, Coos Bay -- bespoke manual sculpt, tranche24. Front outward az 0deg per nomination/photo; render az 145.
# Evidence: Sec7+photos: 2st Classical Revival concrete/stucco on daylight basement c.95ft square, north Central Ave front, high podium 2st pilaster colonnade entablature attic parapet triangular gables cartouches, central portico paired colossal columns broad stair
b=B(REF, wall=(0.86, 0.82, 0.74), roof=(0.45, 0.43, 0.4), trim=(0.93, 0.9, 0.84), accent=(0.55, 0.5, 0.44))
FRONT=front_edge(b,0)
b.walls(EAVE); band(b,0,2.2,'stone'); flat_roof2(b,EAVE); band(b,9.8,10.6,'trim',off=0.28); openings(b,FRONT,2,EAVE,spacing=3.6,w=1.25,win_h=2.0); columns_front(b,FRONT,4,8.6,depth=1.9,width_frac=0.42,r=0.42); pediment_front(b,FRONT,EAVE+0.35,12.2,width_frac=0.42,depth=1.9)
# render2 fix after render1-vs-photo review:
crenellate(b,FRONT,EAVE+0.35,count=16)
# independent review fix (render3): crests+crenellation duplicated and pediment oversized vs low triangular/battlemented attic parapet; removed crests, single battlement row, broad entrance stair on podium
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,2.9); b.box('stone',_x,_y,0,1.15,8.5,2.6,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: 2st Classical Revival concrete/stucco on daylight basement c.95ft square, north Central Ave front, high podium 2st pilaster colonnade entablature attic parapet triangular gables cartouches, central portico paired colossal columns broad stair','Queue footprint 709m2 GERS 07c8a12d-0ca1-4bb3-922e-bfec1f15efcd front az 0deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 6.025929927825928; see evidence')
