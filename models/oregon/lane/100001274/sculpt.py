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
from _oregon_builder import B, record, ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='100001274'; AZ=325; EAVE=4.4; TOTAL=10.2; FLOORS=1
# Triangle Lake Round Barn, Blachly -- bespoke manual sculpt, tranche24. Front outward az 180deg per nomination/photo; render az 325.
# Evidence: Sec7+embedded photos: round dairy barn 1946-49 72ft diameter concrete-block walls painted red in photos, conical aluminum roof extended overhang, ten perimeter openings, attached rectangular milk house, cupola missing post-2015 (historic form shown small)
b=B(REF, wall=(0.62, 0.26, 0.22), roof=(0.55, 0.55, 0.53), trim=(0.88, 0.85, 0.8), accent=(0.5, 0.48, 0.45))
FRONT=front_edge(b,180)
b.walls(EAVE); cone(b,b.cx-4,b.cy,10.5,EAVE,TOTAL,'roof',n=24); openings(b,FRONT,1,EAVE,spacing=4.0,w=1.4,win_h=1.8); prism(b,b.cx-4,b.cy,1.0,TOTAL-0.3,TOTAL+0.8,'trim',n=8); cone(b,b.cx-4,b.cy,1.25,TOTAL+0.8,TOTAL+1.6,'roof',n=8)
# render2 fix after render1-vs-photo review:
band(b,4.05,4.4,'trim',off=0.3)
# independent review fix (render3): cupola shown as current though missing post-2015, cone overhang/openings weak; kept historic cupola labelled in REVIEW/metadata, added eave overhang ring + perimeter opening panels
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
cone(b,b.cx-4,b.cy,11.15,EAVE-0.25,EAVE+0.45,'roof',n=24); panels(b,FRONT,6,0.7,3.3,w=1.35)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: round dairy barn 1946-49 72ft diameter concrete-block walls painted red in photos, conical aluminum roof extended overhang, ten perimeter openings, attached rectangular milk house, cupola missing post-2015 (historic form shown small)','Queue footprint 531m2 GERS 91e57ffe-dbe6-4eb4-99f2-10a53cf88fba front az 180deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=False,held_reason=None,mismatch='footprint includes round barn + attached milk house; noncontributing outbuildings not modelled separately',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
