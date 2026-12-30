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
 {'gersId':'a1e6f676-1544-45a3-aed0-4fddb7e83154','version':3,
  'outline':[[-122.882619,42.3240414],[-122.8826187,42.3240973],[-122.8826293,42.3240974],[-122.8826293,42.3241061],[-122.8826731,42.3241062],[-122.8826732,42.324096],[-122.8828282,42.3240964],[-122.8828293,42.3238461],[-122.8827511,42.3238459],[-122.8827228,42.3238459],[-122.8826208,42.3238456],[-122.8826204,42.3239347],[-122.8826452,42.3239347],[-122.8826452,42.3239498],[-122.8826449,42.3240222],[-122.8826448,42.3240415],[-122.882619,42.3240414]]},
]
footprints.use(FOOTPRINTS, name='Root--Banks House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='94000807'; AZ=145; EAVE=3.8; TOTAL=7.4; FLOORS=1
# Root--Banks House, Medford -- bespoke manual sculpt, tranche24. Front outward az 0deg per nomination/photo; render az 145.
# Evidence: Sec7+photos: 1st Arts&Crafts/Tudor 1915+1922 weatherboard+brick wood shake, half-timber gables swept thatch-like eaves raking cornices pendants, brick porch piers; photos low sprawling steep gables
b=B(REF, wall=(0.76, 0.68, 0.56), roof=(0.44, 0.36, 0.3), trim=(0.88, 0.82, 0.7), accent=(0.58, 0.36, 0.28))
FRONT=front_edge(b,0)
b.walls(EAVE); band(b,0,1.2,'accent'); b.gable_roof(EAVE,TOTAL,hip=False,axis=[1,0]); openings(b,FRONT,1,EAVE,spacing=3.0,w=1.1,win_h=1.6); porch_front(b,FRONT,width_frac=0.42,depth=2.2,h=3.0,cols=2); pediment_front(b,FRONT,3.2,5.2,width_frac=0.3,depth=2.2); chimneys(b,1,TOTAL+0.3,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,3.3,3.8,'trim',off=0.18)
# independent review fix (render3): half-timber gables + swept eaves not legible; added half-timber gable panel/studs + swept eave band. Held house+garage merged footprint confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.tri('trim',b.P(_fp(0.36,0.16),3.55),b.P(_fp(0.64,0.16),3.55),b.P(_fp(0.5,0.16),TOTAL)); band(b,3.05,3.4,'roof',off=0.42)
for _t in (0.42,0.5,0.58):
 _x,_y=_fp(_t,0.2); b.box('accent',_x,_y,3.55,4.7,0.2,0.14,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: 1st Arts&Crafts/Tudor 1915+1922 weatherboard+brick wood shake, half-timber gables swept thatch-like eaves raking cornices pendants, brick porch piers; photos low sprawling steep gables','Queue footprint 458m2 GERS a1e6f676-1544-45a3-aed0-4fddb7e83154 front az 0deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 458m2 for single-story house with separate garage/apartment; merges house+garage/addition mass, needs rematch',mismatch='footprint-merged-garage',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 5.834278583526611; see evidence')
