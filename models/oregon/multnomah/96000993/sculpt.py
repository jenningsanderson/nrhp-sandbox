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
 {'gersId':'644de805-74ca-4b60-8afd-50df7db04558','version':1,
  'outline':[[-122.6796004,45.5197238],[-122.6799694,45.5198212],[-122.6800383,45.519693],[-122.6796693,45.5195957],[-122.6796004,45.5197238]]},
]
footprints.use(FOOTPRINTS, name='Liebes, H. and Company, Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='96000993'; AZ=34; EAVE=19.0; TOTAL=20.2; FLOORS=5
# Liebes, H. and Company, Building, Portland -- bespoke manual sculpt, tranche24. Front outward az 111deg per nomination/photo; render az 34.
# Evidence: Sec7+photos: 5st Chicago School, cream matte terra-cotta east Broadway facade 50x100ft, three 17ft bays, 2st base storefronts, pilasters, ribbed spandrels, Chicago tripartite windows, elaborate cornice scroll brackets cresting/antefixae; Overture h48.9 rejected
b=B(REF, wall=(0.88, 0.82, 0.7), roof=(0.45, 0.42, 0.38), trim=(0.94, 0.9, 0.8), accent=(0.55, 0.48, 0.38))
FRONT=front_edge(b,111)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,7.4,7.8,'trim'); band(b,18.2,19.0,'trim',off=0.3); openings(b,FRONT,5,EAVE,spacing=5.0,w=2.6,storefront=True,win_h=2.0); crests(b,FRONT,EAVE+0.35,count=7); columns_front(b,FRONT,4,18.2,depth=0.35,width_frac=0.96,r=0.28)
# render2 fix after render1-vs-photo review:
band(b,14.5,14.9,'trim')
# independent review fix (render3): two cresting rows at different heights floated above parapet; kept single evidenced antefixae row, removed duplicate, added Chicago-window mullion strips on three-bay front
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (1/6,2/6,3/6,4/6,5/6):
 _x,_y=_fp(_t,0.16); b.box('trim',_x,_y,8.0,18.0,0.32,0.16,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: 5st Chicago School, cream matte terra-cotta east Broadway facade 50x100ft, three 17ft bays, 2st base storefronts, pilasters, ribbed spandrels, Chicago tripartite windows, elaborate cornice scroll brackets cresting/antefixae; Overture h48.9 rejected','Queue footprint 469m2 GERS 644de805-74ca-4b60-8afd-50df7db04558 front az 111deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 48.9; see evidence')
