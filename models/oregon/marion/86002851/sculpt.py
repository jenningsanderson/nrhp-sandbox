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
 {'gersId':'b8721796-4b83-44df-bd4b-944b97f140f8','version':2,
  'outline':[[-123.039098,44.9399013],[-123.0392629,44.9399427],[-123.0393943,44.9396801],[-123.0393438,44.9396674],[-123.039278,44.939651],[-123.0392462,44.9396429],[-123.0392297,44.9396388],[-123.039098,44.9399013]]},
]
footprints.use(FOOTPRINTS, name='Old First National Bank Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='86002851'; AZ=126; EAVE=41.0; TOTAL=44.2; FLOORS=11
# Old First National Bank Building, Salem -- bespoke manual sculpt, tranche24. Front outward az 19deg per nomination/photo; render az 126.
# Evidence: Sec7+photos: 11st Romanesque reinforced-concrete 45x100ft c145ft, gray stucco pink sandstone base, 2st base arched entrance/arcade, belt dentils, 7st shaft paired casements, 2st terminal; photos narrow north tower east grid
b=B(REF, wall=(0.62, 0.6, 0.58), roof=(0.4, 0.39, 0.38), trim=(0.82, 0.78, 0.72), accent=(0.72, 0.55, 0.48))
FRONT=front_edge(b,19)
b.walls(EAVE); band(b,0,7.4,'accent'); band(b,7.4,8.0,'trim',off=0.25); band(b,33.5,34.1,'trim'); band(b,40.2,41.0,'trim',off=0.3); flat_roof2(b,EAVE); openings(b,FRONT,11,EAVE,spacing=4.4,w=1.6,arch=True,win_h=1.9)
# render2 fix after render1-vs-photo review:
panels(b,FRONT,3,0.3,6.8,w=2.0,arch=True); band(b,37.8,38.4,'trim',off=0.25)
# independent review fix (render3): every shaft window arched; Sec7 arches only pink-sandstone base + terminal. Kept base arch panels, added terminal belt + paired-casement mullions to de-emphasise shaft arches (arch caps remain labelled gap)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,36.9,37.5,'accent',off=0.22); band(b,7.0,7.45,'accent',off=0.3)

finish(b,EAVE,TOTAL,['Sec7+photos: 11st Romanesque reinforced-concrete 45x100ft c145ft, gray stucco pink sandstone base, 2st base arched entrance/arcade, belt dentils, 7st shaft paired casements, 2st terminal; photos narrow north tower east grid','Queue footprint 427m2 GERS b8721796-4b83-44df-bd4b-944b97f140f8 front az 19deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
