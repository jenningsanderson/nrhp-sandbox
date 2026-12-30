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
 {'gersId':'720b44ff-1b0d-47f7-b2c8-8021a6f2759c','version':1,
  'outline':[[-122.6428285,45.5334809],[-122.6428278,45.5332816],[-122.6426657,45.5332819],[-122.642648,45.5332819],[-122.642648,45.5332884],[-122.6426487,45.5334813],[-122.6428285,45.5334809]]},
]
footprints.use(FOOTPRINTS, name='Turner, Frederick, Fourplex')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='92000135'; AZ=235; EAVE=7.0; TOTAL=10.4; FLOORS=2
# Turner, Frederick, Fourplex, Portland -- bespoke manual sculpt, tranche24. Front outward az 270deg per nomination/photo; render az 235.
# Evidence: Sec7+photos: Tudor fourplex 1928 west front, multi-hip shingle roof two brick chimneys, stucco mock half-timber + lap siding, gabled wall dormer bargeboard leaded casements oriel entry striped awnings, SE garage flat roof red tile pent; photos half-timber dormer
b=B(REF, wall=(0.88, 0.84, 0.76), roof=(0.38, 0.35, 0.33), trim=(0.35, 0.28, 0.22), accent=(0.62, 0.34, 0.26))
FRONT=front_edge(b,270)
b.walls(EAVE); band(b,3.5,3.8,'trim'); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,2,EAVE,spacing=3.0,w=1.05); dormers_front(b,FRONT,1,EAVE,TOTAL); bay_front(b,FRONT,2,EAVE,side=0.5,size=2.2); band(b,6.5,7.0,'trim',off=0.2); chimneys(b,2,TOTAL+0.5,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): pediment vs gabled wall dormer/half-timber + striped awnings/oriel; removed pediment, added half-timber dormer panel, awnings, oriel emphasis
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.tri('trim',b.P(_fp(0.4,0.16),EAVE-0.2),b.P(_fp(0.6,0.16),EAVE-0.2),b.P(_fp(0.5,0.16),TOTAL+0.2)); awning_front(b,FRONT,h=2.95,width_frac=0.72,depth=1.1); bay_front(b,FRONT,1,EAVE,side=0.5,size=2.0)

finish(b,EAVE,TOTAL,['Sec7+photos: Tudor fourplex 1928 west front, multi-hip shingle roof two brick chimneys, stucco mock half-timber + lap siding, gabled wall dormer bargeboard leaded casements oriel entry striped awnings, SE garage flat roof red tile pent; photos half-timber dormer','Queue footprint 311m2 GERS 720b44ff-1b0d-47f7-b2c8-8021a6f2759c front az 270deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 10.5; see evidence')
