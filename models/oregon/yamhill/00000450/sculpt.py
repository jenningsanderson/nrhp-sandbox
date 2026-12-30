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
 {'gersId':'ef22fd4e-ea97-4fce-889e-53d0127a2bc8','version':3,
  'outline':[[-122.9729502,45.2999067],[-122.9729466,45.3001912],[-122.9735719,45.300195],[-122.9735754,45.2999106],[-122.9729502,45.2999067]]},
]
footprints.use(FOOTPRINTS, name='Union Block')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='00000450'; AZ=145; EAVE=8.2; TOTAL=9.4; FLOORS=2
# Union Block, Newberg -- bespoke manual sculpt, tranche24. Front outward az 0deg per nomination/photo; render az 145.
# Evidence: Sec7+photos: 2st Classical Revival masonry 1907 115x85ft light-buff brick dark quoins belt keystone lintels, flat roof low parapet wide sea-foam cornice modillions, north three commercial bays balcony French doors; photos buff corner block
b=B(REF, wall=(0.82, 0.72, 0.56), roof=(0.42, 0.4, 0.38), trim=(0.45, 0.62, 0.55), accent=(0.6, 0.48, 0.38))
FRONT=front_edge(b,0)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,4.0,4.4,'accent'); band(b,7.5,8.2,'trim',off=0.3); openings(b,FRONT,2,EAVE,spacing=4.2,w=1.6,storefront=True,win_h=1.9); balconies_front(b,FRONT,2,EAVE,count=1)
# render2 fix after render1-vs-photo review:
# independent review fix (render3): crests + full-height columns/entablature not on Classical Revival block; removed both, sea-foam cornice + north balcony kept/emphasised. Held merged adjacent mass confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,7.9,8.55,'trim',off=0.38); balconies_front(b,FRONT,2,EAVE,count=3)

finish(b,EAVE,TOTAL,['Sec7+photos: 2st Classical Revival masonry 1907 115x85ft light-buff brick dark quoins belt keystone lintels, flat roof low parapet wide sea-foam cornice modillions, north three commercial bays balcony French doors; photos buff corner block','Queue footprint 1549m2 GERS ef22fd4e-ea97-4fce-889e-53d0127a2bc8 front az 0deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 1549m2 vs 115x85ft block +20x70ft warehouse (c1038m2); merges adjacent mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 7.134799003601074; see evidence')
