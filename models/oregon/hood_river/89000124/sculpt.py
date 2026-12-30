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
 {'gersId':'cb941059-ea51-4e55-9338-e81da6fd77b2','version':2,
  'outline':[[-121.8843657,45.6742886],[-121.8844227,45.6742371],[-121.8843565,45.6742026],[-121.8843263,45.6742309],[-121.8842852,45.6742095],[-121.8841589,45.6743279],[-121.8841007,45.6743856],[-121.8841512,45.6744098],[-121.8841301,45.6744296],[-121.8841874,45.6744595],[-121.8842433,45.674407],[-121.8842785,45.6744253],[-121.8843049,45.6744006],[-121.8843212,45.674385],[-121.8842843,45.6743661],[-121.8843657,45.6742886]]},
]
footprints.use(FOOTPRINTS, name='Thompson, Clark, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='89000124'; AZ=198; EAVE=7.0; TOTAL=10.8; FLOORS=3
# Thompson, Clark, House, Cascade Locks -- bespoke manual sculpt, tranche24. Front outward az 307deg per nomination/photo; render az 198.
# Evidence: Sec7+photos: Shingle/Arts&Crafts Cragmont 1906 2.5st rectangular ground 3458sqft, shiplap lower shingle upper band, side gable front offset gambrel cross gable west hip extension, north porch 39ft brick piers, shed dormers brick chimneys
b=B(REF, wall=(0.62, 0.52, 0.42), roof=(0.4, 0.36, 0.32), trim=(0.88, 0.82, 0.72), accent=(0.58, 0.34, 0.28))
FRONT=front_edge(b,307)
b.walls(EAVE); band(b,3.4,3.7,'trim'); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,3,EAVE,spacing=3.2,w=1.05); porch_front(b,FRONT,width_frac=0.85,depth=2.4,h=3.2,cols=4); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,2,TOTAL+0.6,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): pediment vs offset gambrel cross gable front; removed pediment, added gambrel cross-gable panel + north porch brick piers
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.tri('wall',b.P(_fp(0.38,0.16),EAVE-0.2),b.P(_fp(0.62,0.16),EAVE-0.2),b.P(_fp(0.5,0.16),TOTAL+0.25)); _x,_y=_fp(0.5,0.2); b.box('roof',_x,_y,EAVE+0.8,EAVE+1.05,3.2,0.18,yaw=_yaw)
for _t in (0.14,0.86):
 _x,_y=_fp(_t,2.25); b.box('accent',_x,_y,0,3.2,0.55,0.55)

finish(b,EAVE,TOTAL,['Sec7+photos: Shingle/Arts&Crafts Cragmont 1906 2.5st rectangular ground 3458sqft, shiplap lower shingle upper band, side gable front offset gambrel cross gable west hip extension, north porch 39ft brick piers, shed dormers brick chimneys','Queue footprint 310m2 GERS cb941059-ea51-4e55-9338-e81da6fd77b2 front az 307deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 6.962922096252441; see evidence')
