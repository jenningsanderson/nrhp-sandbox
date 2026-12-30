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
 {'gersId':'3cb32198-0d40-4590-aca6-9aa1adb4e710','version':3,
  'outline':[[-123.9384196,44.6250742],[-123.9384227,44.6249379],[-123.9382859,44.6249364],[-123.9382829,44.6250726],[-123.9384196,44.6250742]]},
]
footprints.use(FOOTPRINTS, name='Pacific Spruce Saw Mill Tenant Houses')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='99000602'; AZ=324; EAVE=3.4; TOTAL=6.0; FLOORS=1
# Pacific Spruce Saw Mill Tenant Houses, Toledo -- bespoke manual sculpt, tranche24. Front outward az 181deg per nomination/photo; render az 324.
# Evidence: Sec7+photos: four c1920 cottages facing south, shiplap siding cornerboards, Arts&Crafts gable brackets, 6/1 windows, raised porches/stoops, c500sqft each; photo row of small gabled cottages
b=B(REF, wall=(0.82, 0.78, 0.68), roof=(0.42, 0.38, 0.34), trim=(0.92, 0.9, 0.84), accent=(0.5, 0.42, 0.34))
FRONT=front_edge(b,181)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,1,EAVE,spacing=2.8,w=1.0,win_h=1.5); porch_front(b,FRONT,width_frac=0.5,depth=1.7,h=2.7,cols=3); chimneys(b,1,TOTAL+0.4,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): false pediment over cottage porch/front slope; removed, added raised porch steps + gable bracket panel. Held four-cottage ensemble fragment confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,2.2); b.box('stone',_x,_y,0,0.6,3.4,1.4,yaw=_yaw); b.tri('trim',b.P(_fp(0.42,0.16),EAVE-0.15),b.P(_fp(0.58,0.16),EAVE-0.15),b.P(_fp(0.5,0.16),TOTAL))

finish(b,EAVE,TOTAL,['Sec7+photos: four c1920 cottages facing south, shiplap siding cornerboards, Arts&Crafts gable brackets, 6/1 windows, raised porches/stoops, c500sqft each; photo row of small gabled cottages','Queue footprint 164m2 GERS 3cb32198-0d40-4590-aca6-9aa1adb4e710 front az 181deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Four-cottage ensemble; footprint is one cottage fragment only, needs multi-packet/rematch',mismatch='footprint-ensemble-fragment',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 4.713305950164795; see evidence')
