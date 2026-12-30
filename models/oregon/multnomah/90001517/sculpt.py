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
 {'gersId':'987081b0-00b4-4ab7-a08b-f454a09e84dd','version':1,
  'outline':[[-122.6573094,45.4363695],[-122.6571747,45.4363608],[-122.6571658,45.4364284],[-122.657256,45.4364343],[-122.6572478,45.4364967],[-122.6571523,45.4364905],[-122.657145,45.4365459],[-122.6572708,45.4365541],[-122.6572587,45.436646],[-122.6573623,45.4366527],[-122.6574046,45.4363322],[-122.6573151,45.4363264],[-122.6573094,45.4363695]]},
]
footprints.use(FOOTPRINTS, name='Posey, John V. G., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='90001517'; AZ=230; EAVE=6.6; TOTAL=9.8; FLOORS=2
# Posey, John V. G., House, Portland -- bespoke manual sculpt, tranche24. Front outward az 275deg per nomination/photo; render az 230.
# Evidence: Sec7+photos: Colonial estate 1925 2st brick lower white cedar-shake upper black shutters, belt/jetty pendants, multi-pane sash half-round gable windows, three wide chimneys, recessed west entry three-sided oriel; photos long white facade brick chimney
b=B(REF, wall=(0.92, 0.9, 0.85), roof=(0.36, 0.34, 0.33), trim=(0.96, 0.95, 0.92), accent=(0.16, 0.18, 0.2))
FRONT=front_edge(b,275)
b.walls(EAVE); band(b,0,3.3,'stone'); band(b,3.3,3.6,'trim',off=0.22); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=3.3,w=1.1); bay_front(b,FRONT,2,EAVE,side=0.62,size=2.6); chimneys(b,3,TOTAL+0.7,mat='trim')
# render2 fix after render1-vs-photo review:
panels(b,FRONT,7,3.9,5.9,w=0.5,mat='accent'); dormers_front(b,FRONT,2,EAVE,TOTAL)
# independent review fix (render3): lower story grey stone vs brick lower/white shake upper in photo/Sec7; recoloured lower band brick, black shutters kept, half-round gable windows added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.colors['stone']=(0.58,0.34,0.28)
for _t in (0.08,0.92):
 _x,_y=_fp(_t,0.16); b.box('glass',_x,_y,EAVE+0.25,EAVE+0.95,0.85,0.14,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: Colonial estate 1925 2st brick lower white cedar-shake upper black shutters, belt/jetty pendants, multi-pane sash half-round gable windows, three wide chimneys, recessed west entry three-sided oriel; photos long white facade brick chimney','Queue footprint 435m2 GERS 987081b0-00b4-4ab7-a08b-f454a09e84dd front az 275deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 4.8; see evidence')
