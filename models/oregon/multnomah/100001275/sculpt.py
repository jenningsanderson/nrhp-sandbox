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
 {'gersId':'def663b8-687e-4f19-bfad-b3d6863ec530','version':2,
  'outline':[[-122.6017457,45.5158444],[-122.6017483,45.5159513],[-122.6018969,45.515948],[-122.6019013,45.5156274],[-122.601765,45.5156287],[-122.6017659,45.5156783],[-122.601268,45.5156829],[-122.6012703,45.5158067],[-122.6017703,45.515802],[-122.6017711,45.5158441],[-122.6017457,45.5158444]]},
]
footprints.use(FOOTPRINTS, name="Portland Sanitarium Nurses' Quarters")
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='100001275'; AZ=145; EAVE=11.4; TOTAL=12.6; FLOORS=3
# Portland Sanitarium Nurses' Quarters, Portland -- bespoke manual sculpt, tranche24. Front outward az 0deg per nomination/photo; render az 145.
# Evidence: Sec7+embedded photos: L-plan 1928 Classical Revival brick 3st 133x44ft +1946 International addition, entrance at L crux north, regular sash, flat roof; photos buff/red brick 3st entry stairs canopy
b=B(REF, wall=(0.66, 0.5, 0.4), roof=(0.42, 0.4, 0.38), trim=(0.88, 0.84, 0.76), accent=(0.55, 0.48, 0.42))
FRONT=front_edge(b,0)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,10.7,11.4,'trim',off=0.25); openings(b,FRONT,3,EAVE,spacing=3.4,w=1.15); columns_front(b,FRONT,2,3.8,depth=1.4,width_frac=0.16,r=0.24)
# render2 fix after render1-vs-photo review:
band(b,7.5,7.85,'trim')
# independent review fix (render3): pediment canopy floated over L-crux entrance; replaced with flat entrance canopy + steps, distinguished 1946 addition with plainer band
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,1.15); b.box('trim',_x,_y,3.75,4.05,5.2,2.4,yaw=_yaw); _x,_y=_fp(0.5,2.6); b.box('stone',_x,_y,0,0.5,4.8,1.6,yaw=_yaw); band(b,3.6,3.85,'accent',off=0.14)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: L-plan 1928 Classical Revival brick 3st 133x44ft +1946 International addition, entrance at L crux north, regular sash, flat roof; photos buff/red brick 3st entry stairs canopy','Queue footprint 921m2 GERS def663b8-687e-4f19-bfad-b3d6863ec530 front az 0deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 14.9; see evidence')
