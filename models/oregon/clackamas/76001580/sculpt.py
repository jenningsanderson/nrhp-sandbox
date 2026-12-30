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
 {'gersId':'8de66d9c-c656-4325-8351-ee6bc04e258e','version':2,
  'outline':[[-122.5803369,45.1427799],[-122.580444,45.1428116],[-122.5805081,45.1427031],[-122.580309,45.1426442],[-122.5802615,45.1427246],[-122.5803535,45.1427518],[-122.5803369,45.1427799]]},
]
footprints.use(FOOTPRINTS, name='Vonder Ahe, Fred, House and Summer Kitchen')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='76001580'; AZ=302; EAVE=6.2; TOTAL=9.4; FLOORS=2
# Vonder Ahe, Fred, House and Summer Kitchen, Molalla -- bespoke manual sculpt, tranche24. Front outward az 203deg per nomination/photo; render az 302.
# Evidence: Sec7+photos: late Federal farmhouse 1869 full 2st five-bay plank 6/6 sash symmetrical blank middle upper, simple gable boxed cornice mid chimney blank ends, east kitchen ell south porch chamfered posts; summer kitchen separate not in footprint assumed
b=B(REF, wall=(0.9, 0.88, 0.82), roof=(0.48, 0.44, 0.4), trim=(0.94, 0.92, 0.88), accent=(0.58, 0.34, 0.28))
FRONT=front_edge(b,203)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False); panels(b,FRONT,5,0.9,2.7,w=1.0); porch_front(b,FRONT,width_frac=0.34,depth=1.5,h=2.9,cols=4); chimneys(b,1,TOTAL+0.7,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,6.0,6.2,'trim',off=0.22)
# independent review fix (render3): five upper windows included blank middle bay (Sec7 eight windows, middle upper blank, asymmetrical door); removed upper panel row, replaced with four upper windows leaving centre blank, offset door panel
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.14,0.32,0.68,0.86):
 _x,_y=_fp(_t,0.16); b.box('trim',_x,_y,3.8,5.6,1.2,0.14,yaw=_yaw); b.box('glass',_x,_y,3.9,5.5,1.0,0.16,yaw=_yaw)
_x,_y=_fp(0.42,0.18); b.box('door',_x,_y,0.05,2.55,1.05,0.16,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: late Federal farmhouse 1869 full 2st five-bay plank 6/6 sash symmetrical blank middle upper, simple gable boxed cornice mid chimney blank ends, east kitchen ell south porch chamfered posts; summer kitchen separate not in footprint assumed','Queue footprint 195m2 GERS 8de66d9c-c656-4325-8351-ee6bc04e258e front az 203deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 3.683729410171509; see evidence')
