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
 {'gersId':'afa6b52b-835c-46eb-8863-58a27e8d3cc2','version':2,
  'outline':[[-123.0651015,44.1369302],[-123.0651009,44.1368111],[-123.0649534,44.1368115],[-123.0649535,44.136825],[-123.0649255,44.1368251],[-123.0649259,44.1369126],[-123.0649596,44.1369125],[-123.0649598,44.1369528],[-123.0650883,44.1369525],[-123.0650881,44.1369303],[-123.0651015,44.1369302]]},
]
footprints.use(FOOTPRINTS, name='Mathews, Nelson and Margret, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='84003025'; AZ=145; EAVE=6.4; TOTAL=9.6; FLOORS=2
# Mathews, Nelson and Margret, House, Coburg -- bespoke manual sculpt, tranche24. Front outward az 0deg per nomination/photo; render az 145.
# Evidence: Sec7+photos: 2st Colonial/Craftsman L-plan c1905, cross gables cedar shingles flared eaves, two red-brick ridge chimneys, polygonal bay, wrap verandah truncated obelisk posts, clapboard, fronts Pearl north
b=B(REF, wall=(0.84, 0.8, 0.7), roof=(0.42, 0.36, 0.3), trim=(0.93, 0.9, 0.84), accent=(0.58, 0.3, 0.24))
FRONT=front_edge(b,0)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=3.0,w=1.0); porch_front(b,FRONT,width_frac=0.92,depth=2.2,h=3.0,cols=6); bay_front(b,FRONT,2,EAVE,side=0.22,size=2.7); chimneys(b,2,TOTAL+0.7,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): single dormer not in photo (cross gables instead); removed, added flared-eave band + verandah railing emphasis
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,EAVE-0.55,EAVE-0.18,'roof',off=0.34); _x,_y=_fp(0.5,2.15); b.box('trim',_x,_y,0.75,0.95,_L*0.9,0.1,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: 2st Colonial/Craftsman L-plan c1905, cross gables cedar shingles flared eaves, two red-brick ridge chimneys, polygonal bay, wrap verandah truncated obelisk posts, clapboard, fronts Pearl north','Queue footprint 202m2 GERS afa6b52b-835c-46eb-8863-58a27e8d3cc2 front az 0deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 5.225332260131836; see evidence')
