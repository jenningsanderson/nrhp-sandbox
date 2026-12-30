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
 {'gersId':'b19f6742-a4b4-4a14-b141-1025493b52a2','version':2,
  'outline':[[-123.2263599,44.8493293],[-123.2263581,44.8493787],[-123.2263957,44.8493794],[-123.226395,44.8493984],[-123.2265129,44.8494005],[-123.2265148,44.8493492],[-123.2265496,44.8493498],[-123.2265528,44.8492624],[-123.2264215,44.84926],[-123.2264189,44.8493303],[-123.2263599,44.8493293]]},
]
footprints.use(FOOTPRINTS, name='Sherman, Eleanor, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='89000054'; AZ=233; EAVE=6.4; TOTAL=9.8; FLOORS=2
# Sherman, Eleanor, House, Monmouth -- bespoke manual sculpt, tranche24. Front outward az 272deg per nomination/photo; render az 233.
# Evidence: Sec7+photos: Queen Anne/Eastlake 2st hip core gabled pavilions W/N/E beveled ground, kitchen ell south, north wrap veranda diagonal gables spindle frieze, drop siding tall 1/1 sash, brick chimney; historic west photo
b=B(REF, wall=(0.82, 0.78, 0.68), roof=(0.42, 0.38, 0.34), trim=(0.92, 0.9, 0.84), accent=(0.58, 0.32, 0.26))
FRONT=front_edge(b,272)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,2,EAVE,spacing=2.9,w=0.95); porch_front(b,FRONT,width_frac=0.85,depth=2.1,h=3.0,cols=5); chimneys(b,1,TOTAL+0.5,mat='accent')
# render2 fix after render1-vs-photo review:
pediment_front(b,FRONT,3.2,5.0,width_frac=0.34,depth=2.1)
# independent review fix (render3): single dormer + porch pediment obscured gabled pavilions/diagonal veranda gables; removed dormer, added pavilion gable panels
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.22,0.78):
 _w=2.0/_L; b.tri('wall',b.P(_fp(_t-_w,0.16),EAVE-0.2),b.P(_fp(_t+_w,0.16),EAVE-0.2),b.P(_fp(_t,0.16),TOTAL+0.2))

finish(b,EAVE,TOTAL,['Sec7+photos: Queen Anne/Eastlake 2st hip core gabled pavilions W/N/E beveled ground, kitchen ell south, north wrap veranda diagonal gables spindle frieze, drop siding tall 1/1 sash, brick chimney; historic west photo','Queue footprint 174m2 GERS b19f6742-a4b4-4a14-b141-1025493b52a2 front az 272deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 6.004386901855469; see evidence')
