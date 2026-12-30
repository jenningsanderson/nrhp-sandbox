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
 {'gersId':'48e8c067-e88b-4fb7-ad56-f7d945b54ac3','version':1,
  'outline':[[-122.6596636,45.4395619],[-122.6596409,45.4396215],[-122.6599667,45.4396829],[-122.6599908,45.4396193],[-122.6598303,45.4395892],[-122.6598338,45.4395798],[-122.6597957,45.4395725],[-122.659862,45.4393987],[-122.6598545,45.4393972],[-122.6598591,45.4393848],[-122.6597814,45.43937],[-122.6597765,45.4393833],[-122.6597682,45.4393818],[-122.6597317,45.4394777],[-122.6597215,45.4394757],[-122.6597002,45.4395313],[-122.6597175,45.4395345],[-122.659704,45.4395696],[-122.6596636,45.4395619]]},
]
footprints.use(FOOTPRINTS, name='McGraw, Donald and Ruth, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='01000935'; AZ=220; EAVE=6.8; TOTAL=9.8; FLOORS=2
# McGraw, Donald and Ruth, House, Portland -- bespoke manual sculpt, tranche24. Front outward az 285deg per nomination/photo; render az 220.
# Evidence: Sec7+photos: Colonial Revival 1932 L-plan 2st main +1.5st garage wing, lapped siding shutters, recessed pedimented portal Corinthian pilasters, large white brick chimney west, circular drive; photos long white shuttered facade
b=B(REF, wall=(0.92, 0.9, 0.85), roof=(0.38, 0.36, 0.34), trim=(0.96, 0.95, 0.92), accent=(0.25, 0.3, 0.28))
FRONT=front_edge(b,285)
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,hip=False); openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05); pediment_front(b,FRONT,3.6,4.7,width_frac=0.2,depth=0.9); columns_front(b,FRONT,2,3.6,depth=0.9,width_frac=0.18,r=0.22); chimneys(b,2,TOTAL+0.8,mat='trim')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): shutter panels were a continuous accent strip across portal; replaced with paired dark shutters flanking front windows, white chimney emphasis
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.14,0.30,0.70,0.86):
 for _s in (-0.85,0.85):
  _x,_y=_fp(_t+_s/_L,0.16); b.box('accent',_x,_y,3.9,5.9,0.55,0.12,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: Colonial Revival 1932 L-plan 2st main +1.5st garage wing, lapped siding shutters, recessed pedimented portal Corinthian pilasters, large white brick chimney west, circular drive; photos long white shuttered facade','Queue footprint 366m2 GERS 48e8c067-e88b-4fb7-ad56-f7d945b54ac3 front az 285deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
