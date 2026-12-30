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
 {'gersId':'fbfd75a7-e805-4795-a0f3-de8c2ab3048b','version':2,
  'outline':[[-122.6783597,45.5128197],[-122.6783641,45.5128116],[-122.6784462,45.5128335],[-122.6785156,45.512706],[-122.6787168,45.5123368],[-122.678635,45.5123149],[-122.678639,45.5123075],[-122.6784009,45.5122441],[-122.6783969,45.5122515],[-122.6780854,45.5121691],[-122.6780916,45.5121576],[-122.6779227,45.5121132],[-122.6779166,45.5121246],[-122.6778857,45.5121165],[-122.677824,45.5122293],[-122.6777372,45.5122073],[-122.6776603,45.5123443],[-122.6775927,45.5124872],[-122.6776794,45.5125092],[-122.6776164,45.5126133],[-122.6776475,45.5126214],[-122.6776437,45.5126287],[-122.6778111,45.5126728],[-122.677815,45.5126656],[-122.6781296,45.5127491],[-122.6781253,45.5127571],[-122.6783597,45.5128197]]},
]
footprints.use(FOOTPRINTS, name='Taylor, Peter, House and Haehlen, Gotlieb, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='84003091'; AZ=304; EAVE=7.0; TOTAL=10.4; FLOORS=2
# Taylor, Peter, House and Haehlen, Gotlieb, House, Portland -- bespoke manual sculpt, tranche24. Front outward az 201deg per nomination/photo; render az 304.
# Evidence: Sec7+photos: Taylor Italianate 1882 2st drop siding hip wide cornice polygonal bays round windows veranda + Haehlen Queen Anne 1888 1.5st adjacent south; photos two distinct west facades
b=B(REF, wall=(0.84, 0.8, 0.72), roof=(0.4, 0.36, 0.32), trim=(0.93, 0.9, 0.84), accent=(0.58, 0.34, 0.28))
FRONT=front_edge(b,201)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=True); porch_front(b,FRONT,width_frac=0.7,depth=2.1,h=3.0,cols=5); bay_front(b,FRONT,2,EAVE,side=0.28,size=2.8); chimneys(b,2,TOTAL+0.4,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): duplicated porch + three dormers on merged two-house block; removed both, added polygonal bay emphasis. Held merged block confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
bay_front(b,FRONT,2,EAVE,side=0.72,size=2.8)

finish(b,EAVE,TOTAL,['Sec7+photos: Taylor Italianate 1882 2st drop siding hip wide cornice polygonal bays round windows veranda + Haehlen Queen Anne 1888 1.5st adjacent south; photos two distinct west facades','Queue footprint 4399m2 GERS fbfd75a7-e805-4795-a0f3-de8c2ab3048b front az 201deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 4399m2/88x80m vs two houses (Taylor 26x46ft + Haehlen); merged block/adjacent buildings, needs rematch/split',mismatch='footprint-merged-block',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 19.2; see evidence')
