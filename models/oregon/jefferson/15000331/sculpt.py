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
 {'gersId':'b15a412c-40e2-4be5-803a-8dd8aef805bb','version':1,
  'outline':[[-121.1494382,44.6659527],[-121.1494819,44.6659527],[-121.1494809,44.665533],[-121.1494373,44.665533],[-121.1494374,44.6655664],[-121.1491205,44.6655668],[-121.1491206,44.6656154],[-121.149067,44.6656155],[-121.1490677,44.6658607],[-121.1491273,44.6658606],[-121.1491275,44.6659149],[-121.1494382,44.6659145],[-121.1494382,44.6659527]]},
]
footprints.use(FOOTPRINTS, name='Madras Army Air Field North Hanger')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='15000331'; AZ=235; EAVE=6.4; TOTAL=10.8; FLOORS=1
# Madras Army Air Field North Hanger, Madras -- bespoke manual sculpt, tranche24. Front outward az 270deg per nomination/photo; render az 235.
# Evidence: Sec7+embedded photos: 1943 B-17 hangar wood frame asbestos siding, bowstring arched standing-seam roof, west two sets five telescoping glazed doors corner pier pockets, N/S vertical window bands, rear projection; photos pale arched hangar glazed west doors
b=B(REF, wall=(0.82, 0.8, 0.74), roof=(0.62, 0.63, 0.62), trim=(0.9, 0.9, 0.86), accent=(0.55, 0.3, 0.24))
FRONT=front_edge(b,270)
b.walls(EAVE); barrel(b,EAVE,TOTAL); panels(b,FRONT,10,0.2,5.6,w=3.4); band(b,5.7,6.1,'trim')
# render2 fix after render1-vs-photo review:
panels(b,front_edge(b,0),8,1.2,5.2,w=1.6); panels(b,front_edge(b,180),8,1.2,5.2,w=1.6)
# independent review fix (render3): chimney on bowstring hangar not evidenced; removed, added corner door-pocket piers + telescoping-door mullions on west glazed front (photo)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.03,0.97):
 _x,_y=_fp(_t,0.25); b.box('wall',_x,_y,0,EAVE+0.7,1.6,0.9,yaw=_yaw)
for _k in range(1,10):
 _x,_y=_fp(_k/10,0.18); b.box('trim',_x,_y,0.2,5.6,0.24,0.16,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: 1943 B-17 hangar wood frame asbestos siding, bowstring arched standing-seam roof, west two sets five telescoping glazed doors corner pier pockets, N/S vertical window bands, rear projection; photos pale arched hangar glazed west doors','Queue footprint 1246m2 GERS b15a412c-40e2-4be5-803a-8dd8aef805bb front az 270deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
