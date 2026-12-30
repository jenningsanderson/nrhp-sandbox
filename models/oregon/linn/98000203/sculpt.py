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
 {'gersId':'bdf0c102-bdc3-47ff-a9bb-b3851251ba6a','version':2,
  'outline':[[-122.906642,44.541099],[-122.906645,44.541171],[-122.90671,44.541169],[-122.906711,44.541187],[-122.906858,44.541184],[-122.906854,44.541094],[-122.906642,44.541099]]},
]
footprints.use(FOOTPRINTS, name='Ralston, John and Lottie, Cottage')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='98000203'; AZ=237; EAVE=5.4; TOTAL=9.2; FLOORS=2
# Ralston, John and Lottie, Cottage, Lebanon -- bespoke manual sculpt, tranche24. Front outward az 268deg per nomination/photo; render az 237.
# Evidence: Sec7+photos: Queen Anne/Stick cottage high foundation varied siding octagonal shingles, hip roof three cross gables recessed dormer, kitchen wing chimney, west veranda wrap north turned posts flat roof deck stickwork gables; photos porch cross gables
b=B(REF, wall=(0.8, 0.74, 0.64), roof=(0.42, 0.36, 0.3), trim=(0.6, 0.42, 0.32), accent=(0.58, 0.3, 0.24))
FRONT=front_edge(b,268)
b.walls(EAVE); band(b,0,1.0,'stone'); band(b,4.9,5.4,'accent'); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0); porch_front(b,FRONT,width_frac=0.9,depth=2.2,h=3.1,cols=6); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL+0.5,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): false pediment over hip/cross-gable cottage; removed, added cross-gable stickwork panel + flat veranda deck rail
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.tri('wall',b.P(_fp(0.36,0.16),EAVE-0.2),b.P(_fp(0.64,0.16),EAVE-0.2),b.P(_fp(0.5,0.16),TOTAL+0.25)); _x,_y=_fp(0.5,0.2); b.box('trim',_x,_y,EAVE+0.55,EAVE+0.8,2.6,0.14,yaw=_yaw); _x,_y=_fp(0.5,2.15); b.box('trim',_x,_y,3.05,3.25,_L*0.88,0.12,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: Queen Anne/Stick cottage high foundation varied siding octagonal shingles, hip roof three cross gables recessed dormer, kitchen wing chimney, west veranda wrap north turned posts flat roof deck stickwork gables; photos porch cross gables','Queue footprint 158m2 GERS bdf0c102-bdc3-47ff-a9bb-b3851251ba6a front az 268deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 3.7783491611480713; see evidence')
