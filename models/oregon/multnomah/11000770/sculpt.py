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
 {'gersId':'ce5fb55c-e036-410e-82f2-326a9368a3f9','version':1,
  'outline':[[-122.6804197,45.5175867],[-122.6805292,45.5173835],[-122.6803796,45.5173439],[-122.6801768,45.5172902],[-122.6797986,45.51719],[-122.6797055,45.5173627],[-122.6797504,45.5173746],[-122.6797366,45.5174002],[-122.6797241,45.5174233],[-122.6796802,45.5174117],[-122.6795184,45.5177117],[-122.6798956,45.5178115],[-122.6800984,45.5178652],[-122.6802481,45.5179049],[-122.6803536,45.5177093],[-122.6804197,45.5175867]]},
]
footprints.use(FOOTPRINTS, name='Portland Public Service Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='11000770'; AZ=214; EAVE=58.0; TOTAL=61.0; FLOORS=15
# Portland Public Service Building, Portland -- bespoke manual sculpt, tranche24. Front outward az 291deg per nomination/photo; render az 214.
# Evidence: Sec7+embedded photos: Postmodern Portland Building 1982 15st full 200x200ft block c200ft roof, green tile base off-white stucco mirrored glass terracotta tile sky-blue penthouse, garlands N/S giant pilasters/keystones E/W, Portlandia copper statue west entry pedestal; Overture 22fl/66m rejected
b=B(REF, wall=(0.88, 0.85, 0.78), roof=(0.35, 0.55, 0.65), trim=(0.72, 0.5, 0.38), accent=(0.2, 0.5, 0.38))
FRONT=front_edge(b,291)
b.walls(EAVE); band(b,0,7.5,'accent'); band(b,50,54,'trim'); flat_roof2(b,EAVE); b.box('roof',b.cx,b.cy,EAVE,EAVE+3.0,18,18); openings(b,FRONT,15,EAVE,spacing=4.6,w=1.5,win_h=1.6); columns_front(b,FRONT,4,52,depth=0.5,width_frac=0.8,r=0.7)
# render2 fix after render1-vs-photo review:
b.colors['copper']=(0.45,0.62,0.55); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2+n[0]*3.2,(a[1]+c[1])/2+n[1]*3.2; b.box('stone',mx,my,0,7.5,5.5,2.6); b.box('copper',mx,my,7.5,13.5,1.3,1.0); b.box('copper',mx,my,13.5,14.6,0.85,0.85); band(b,44,45.2,'trim')
# independent review fix (render3): whole flat roof sky-blue; Sec7 sky-blue only penthouse, main roof neutral. Recoloured roof neutral, penthouse sky-blue, removed floating crests, garland/keystone band emphasis
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
b.colors['roof']=(0.52,0.52,0.5); b.colors['sky']=(0.35,0.55,0.65); b.box('sky',b.cx,b.cy,EAVE,EAVE+3.2,18.4,18.4); band(b,45.5,46.7,'trim',off=0.3)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: Postmodern Portland Building 1982 15st full 200x200ft block c200ft roof, green tile base off-white stucco mirrored glass terracotta tile sky-blue penthouse, garlands N/S giant pilasters/keystones E/W, Portlandia copper statue west entry pedestal; Overture 22fl/66m rejected','Queue footprint 3753m2 GERS ce5fb55c-e036-410e-82f2-326a9368a3f9 front az 291deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 66.0; see evidence')
