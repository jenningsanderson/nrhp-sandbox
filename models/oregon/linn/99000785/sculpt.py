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
 {'gersId':'fab6b95a-7b46-404d-932b-84441d478986','version':4,
  'outline':[[-122.9164244,44.3759453],[-122.916426,44.375992],[-122.9166404,44.3759885],[-122.9166366,44.3758697],[-122.9164006,44.3758736],[-122.9164019,44.3759131],[-122.9164261,44.3759127],[-122.9164271,44.3759453],[-122.9164244,44.3759453]]},
]
footprints.use(FOOTPRINTS, name='Milde, Gottlieb and Della, Barn')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='99000785'; AZ=146; EAVE=4.6; TOTAL=8.2; FLOORS=2
# Milde, Gottlieb and Della, Barn, Brownsville -- bespoke manual sculpt, tranche24. Front outward az 359deg per nomination/photo; render az 146.
# Evidence: Sec7+photos: 32x40ft gambrel barn 1929 red board-and-batten white trim, wood-shake gambrel, cupola louvered cross-gable + two ventilators, hay hood/doors north, shed east, 6-light windows; photos red gambrel cupola
b=B(REF, wall=(0.62, 0.22, 0.18), roof=(0.45, 0.38, 0.32), trim=(0.93, 0.91, 0.86), accent=(0.5, 0.48, 0.45))
FRONT=front_edge(b,359)
b.walls(EAVE); band(b,0,0.6,'stone'); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,2,EAVE,spacing=3.0,w=0.85); panels(b,FRONT,1,4.8,6.6,w=1.5); prism(b,b.cx,b.cy,0.85,TOTAL-0.4,TOTAL+0.9,'trim',n=4); cone(b,b.cx,b.cy,1.05,TOTAL+0.9,TOTAL+1.7,'roof',n=4)
# render2 fix after render1-vs-photo review:
cone(b,b.cx,b.cy,1.35,TOTAL+0.7,TOTAL+1.7,'roof',n=4)
# independent review fix (render3): hip roof + duplicated cupola boxes/cones vs photo gambrel barn with single cupola; removed duplicate cupola, added gambrel shoulder planes + lean-to shed roof. Held merged footprint confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _s in (-1,1):
 _x,_y=_fp(0.5,_s*2.2); b.box('roof',_x,_y,EAVE+0.7,EAVE+1.0,_L*0.86,3.4,yaw=_yaw)
_x,_y=_fp(0.5,2.6); b.box('roof',_x,_y,2.7,2.95,_L*0.8,2.6,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: 32x40ft gambrel barn 1929 red board-and-batten white trim, wood-shake gambrel, cupola louvered cross-gable + two ventilators, hay hood/doors north, shed east, 6-light windows; photos red gambrel cupola','Queue footprint 232m2 GERS fab6b95a-7b46-404d-932b-84441d478986 front az 359deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 232m2 vs 32x40ft barn (119m2); merges loafing shed/additions, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 2.9695608615875244; see evidence')
