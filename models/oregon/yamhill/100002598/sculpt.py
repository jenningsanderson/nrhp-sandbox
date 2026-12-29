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
REF='100002598'; AZ=324; EAVE=5.4; TOTAL=11.0; FLOORS=2
# Wennerberg, John B., Barn, Carlton -- bespoke manual sculpt, tranche24. Front outward az 181deg per nomination/photo; render az 324.
# Evidence: Sec7+embedded photos: Dutch/New England barn c1895 54x52ft steep metal gable, red drop siding/shiplap shingle lower fieldstone foundation boxed eaves, end sliding doors hayloft doors peak/second level; photos red steep barn rusty metal roof
b=B(REF, wall=(0.6, 0.28, 0.22), roof=(0.68, 0.64, 0.58), trim=(0.88, 0.84, 0.76), accent=(0.5, 0.42, 0.36))
FRONT=front_edge(b,181)
b.walls(EAVE); band(b,0,0.8,'stone'); b.gable_roof(EAVE,TOTAL,hip=False,axis=[1,0]); panels(b,FRONT,3,0.2,3.6,w=2.2); panels(b,FRONT,1,6.2,8.4,w=1.6); openings(b,FRONT,1,EAVE,spacing=5.0,w=0.8,win_h=1.0,door=False)
# render2 fix after render1-vs-photo review:
band(b,5.15,5.4,'trim',off=0.22)
# independent review fix (render3): doors on long side vs end-opening Dutch barn; added gable-end sliding/hayloft door panels on front gable reading, boxed eave band. Held merged outbuilding/breezeway confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
panels(b,FRONT,1,0.15,3.8,w=2.8,mat='accent'); panels(b,FRONT,1,5.9,8.3,w=1.7,mat='accent'); band(b,EAVE-0.4,EAVE-0.05,'trim',off=0.3)

finish(b,EAVE,TOTAL,['Sec7+embedded photos: Dutch/New England barn c1895 54x52ft steep metal gable, red drop siding/shiplap shingle lower fieldstone foundation boxed eaves, end sliding doors hayloft doors peak/second level; photos red steep barn rusty metal roof','Queue footprint 387m2 GERS e9de7ae2-7cde-48f4-af5f-996bfaa2c59b front az 181deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)', 'Photos embedded in nomination Text PDF (separate Photos PDF absent/stub); exterior photo pages viewed'],materials=None,held=True,held_reason='Footprint 387m2 vs 54x52ft barn (261m2); merges former outbuilding/breezeway mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 4.774007320404053; see evidence')
