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
 {'gersId':'30db8157-f530-41cc-95a7-594ab04c935d','version':1,
  'outline':[[-122.495556,45.5280729],[-122.4955718,45.5280804],[-122.4955708,45.5280909],[-122.4955448,45.5280897],[-122.4955286,45.5282637],[-122.4955547,45.5282649],[-122.4955536,45.528277],[-122.4955385,45.5282822],[-122.4955494,45.5282977],[-122.4955086,45.5283117],[-122.4955234,45.5283327],[-122.4954545,45.5283564],[-122.4954838,45.5283981],[-122.4955638,45.5283704],[-122.4955538,45.5283562],[-122.4957383,45.5282924],[-122.4957941,45.5282949],[-122.4958128,45.5280935],[-122.4957784,45.5280919],[-122.4956129,45.5280138],[-122.495556,45.5280729]]},
]
footprints.use(FOOTPRINTS, name='Louise Home Hospital and Residence Hall')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='87001556'; AZ=231; EAVE=8.2; TOTAL=11.4; FLOORS=3
# Louise Home Hospital and Residence Hall, Gresham -- bespoke manual sculpt, tranche24. Front outward az 274deg per nomination/photo; render az 231.
# Evidence: Sec7+photos: 2.5st brick Georgian Revival 1927 modified V/U wings at 45deg, hipped roof dormers, concrete basement, oriented west; aerial/photo brick hip mass regular sash
b=B(REF, wall=(0.58, 0.3, 0.24), roof=(0.32, 0.3, 0.3), trim=(0.9, 0.87, 0.8), accent=(0.45, 0.42, 0.4))
FRONT=front_edge(b,274)
b.walls(EAVE); band(b,0,0.9,'stone'); band(b,7.7,8.2,'trim'); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,3,EAVE,spacing=3.2,w=1.05); dormers_front(b,FRONT,3,EAVE,TOTAL); columns_front(b,FRONT,4,3.4,depth=1.5,width_frac=0.3); pediment_front(b,FRONT,3.95,5.0,width_frac=0.32,depth=1.7)
# render2 fix after render1-vs-photo review:
chimneys(b,2,TOTAL+0.4,mat='accent')
# independent review fix (render3): string course dividing stories and entrance steps/fanlight missing; added continuous string course, stone steps and arched fanlight panel (Sec7)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,3.55,3.85,'trim',off=0.16); _x,_y=_fp(0.5,2.3); b.box('stone',_x,_y,0,0.55,4.6,1.8,yaw=_yaw); panels(b,FRONT,1,3.35,4.05,w=1.3,arch=True)

finish(b,EAVE,TOTAL,['Sec7+photos: 2.5st brick Georgian Revival 1927 modified V/U wings at 45deg, hipped roof dormers, concrete basement, oriented west; aerial/photo brick hip mass regular sash','Queue footprint 639m2 GERS 30db8157-f530-41cc-95a7-594ab04c935d front az 274deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
