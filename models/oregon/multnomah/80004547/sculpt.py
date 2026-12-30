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
 {'gersId':'8ff32e40-213f-43ce-bb1f-846955a7993b','version':1,
  'outline':[[-122.6757243,45.4980372],[-122.6755181,45.4980372],[-122.6755181,45.498109],[-122.6757243,45.498109],[-122.6757243,45.4980372]]},
]
footprints.use(FOOTPRINTS, name='Smith, Milton W., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='80004547'; AZ=325; EAVE=7.2; TOTAL=10.6; FLOORS=3
# Smith, Milton W., House, Portland -- bespoke manual sculpt, tranche24. Front outward az 180deg per nomination/photo; render az 325.
# Evidence: Sec7+photos: Colonial Revival 1891-92 2.5st weatherboard hip roof wood shakes prominent dormers E/S/W, east 2st bay, long south verandah balcony round columns dentils, four chimneys; photos hip dormer verandah bay
b=B(REF, wall=(0.8, 0.76, 0.68), roof=(0.4, 0.36, 0.32), trim=(0.93, 0.9, 0.84), accent=(0.58, 0.34, 0.28))
FRONT=front_edge(b,180)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,3,EAVE,spacing=3.0,w=1.0); porch_front(b,FRONT,width_frac=0.95,depth=2.3,h=3.2,cols=6); band(b,3.3,3.55,'trim',off=0.3); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,2,TOTAL+0.6,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,EAVE-0.45,EAVE-0.15,'trim',off=0.16)  # render2 refinement: eave/cornice band from photo
# independent review fix (render3): east two-story bay missing, verandah balcony not legible; added bay + balcony rail. Held narrow-slice fragment confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
bay_front(b,FRONT,2,EAVE,side=0.82,size=3.0); _x,_y=_fp(0.5,2.25); b.box('trim',_x,_y,3.35,3.6,_L*0.92,0.12,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: Colonial Revival 1891-92 2.5st weatherboard hip roof wood shakes prominent dormers E/S/W, east 2st bay, long south verandah balcony round columns dentils, four chimneys; photos hip dormer verandah bay','Queue footprint 129m2 GERS 8ff32e40-213f-43ce-bb1f-846955a7993b front az 180deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 8.8; see evidence')
