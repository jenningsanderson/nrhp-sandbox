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
 {'gersId':'b501c54c-91ee-40fc-9d38-effd56ebe5fb','version':1,
  'outline':[[-123.0415122,45.4434224],[-123.0414933,45.4435405],[-123.0415796,45.4435473],[-123.0415984,45.4434292],[-123.0415122,45.4434224]]},
]
footprints.use(FOOTPRINTS, name='Waggener, JS and Melinda, Farmstead')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='03000693'; AZ=319; EAVE=4.4; TOTAL=7.6; FLOORS=2
# Waggener, JS and Melinda, Farmstead, Cornelius -- bespoke manual sculpt, tranche24. Front outward az 186deg per nomination/photo; render az 319.
# Evidence: Sec7+photos: farmstead house c1885+1912 1.5st T gable c30x50ft shiplap tin/shingle exposed rafters knee braces, two porches box/tapered columns, 1/1 lower sash; photos farm buildings/barn
b=B(REF, wall=(0.8, 0.74, 0.64), roof=(0.5, 0.48, 0.46), trim=(0.9, 0.87, 0.8), accent=(0.58, 0.34, 0.28))
FRONT=front_edge(b,186)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False,axis=[1,0]); openings(b,FRONT,2,EAVE,spacing=2.8,w=0.95); porch_front(b,FRONT,width_frac=0.8,depth=2.0,h=2.8,cols=4); chimneys(b,1,TOTAL+0.4,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,4.15,4.4,'trim',off=0.2)
# independent review fix (render3): T-plan/porches/knee braces not legible on house fragment; added second porch + knee-brace/eave band. Held ten-feature ensemble fragment confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
porch_front(b,FRONT,width_frac=0.42,depth=1.9,h=2.75,cols=3); band(b,2.65,2.95,'roof',off=0.4)

finish(b,EAVE,TOTAL,['Sec7+photos: farmstead house c1885+1912 1.5st T gable c30x50ft shiplap tin/shingle exposed rafters knee braces, two porches box/tapered columns, 1/1 lower sash; photos farm buildings/barn','Queue footprint 90m2 GERS b501c54c-91ee-40fc-9d38-effd56ebe5fb front az 186deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Ten-feature farmstead ensemble; footprint 90m2 is house fragment only, needs multi-packet/rematch',mismatch='footprint-ensemble-fragment',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 6.5; see evidence')
