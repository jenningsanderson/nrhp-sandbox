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
 {'gersId':'1ddd3b5c-fa58-4276-ad4d-7f35ff527c70','version':1,
  'outline':[[-123.831585,46.1865113],[-123.831732,46.1865128],[-123.8317335,46.1864423],[-123.8315865,46.1864408],[-123.831585,46.1865113]]},
]
footprints.use(FOOTPRINTS, name='Warren Investment Company Housing Group')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='86001223'; AZ=234; EAVE=6.6; TOTAL=9.4; FLOORS=2
# Warren Investment Company Housing Group, Astoria -- bespoke manual sculpt, tranche24. Front outward az 271deg per nomination/photo; render az 234.
# Evidence: Sec7+photos: three identical 2st balloon-frame houses c1897 west 11th, clapboard low hip roofs, recessed NW porches Doric columns pedestals bullseye windows, 2st slant bays, corbelled chimneys 1/1 sash; photo row of three
b=B(REF, wall=(0.82, 0.78, 0.7), roof=(0.42, 0.38, 0.34), trim=(0.93, 0.9, 0.84), accent=(0.58, 0.34, 0.28))
FRONT=front_edge(b,271)
b.walls(EAVE); band(b,0,0.8,'stone'); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,2,EAVE,spacing=2.8,w=0.95); porch_front(b,FRONT,width_frac=0.45,depth=1.9,h=2.9,cols=3); bay_front(b,FRONT,2,EAVE,side=0.68,size=2.5); chimneys(b,1,TOTAL+0.5,mat='accent')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): false pediment on low-hip house; removed, added slant-bay + bullseye window + recessed porch emphasis. Held one-of-three fragment confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
bay_front(b,FRONT,2,EAVE,side=0.3,size=2.5); _x,_y=_fp(0.5,0.18); b.box('glass',_x,_y,EAVE+0.3,EAVE+1.0,0.8,0.14,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: three identical 2st balloon-frame houses c1897 west 11th, clapboard low hip roofs, recessed NW porches Doric columns pedestals bullseye windows, 2st slant bays, corbelled chimneys 1/1 sash; photo row of three','Queue footprint 89m2 GERS 1ddd3b5c-fa58-4276-ad4d-7f35ff527c70 front az 271deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Three-house ensemble; footprint 89m2 is one house fragment, needs multi-packet/rematch',mismatch='footprint-ensemble-fragment',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
