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
 {'gersId':'7b66ec1d-b131-4b95-b5ca-da3094af83c4','version':2,
  'outline':[[-122.6883258,45.5353788],[-122.68817,45.5353811],[-122.6881772,45.5356108],[-122.6883329,45.5356084],[-122.6883258,45.5353788]]},
]
footprints.use(FOOTPRINTS, name='Peterson, J.H., Machine Shop')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='02001181'; AZ=146; EAVE=7.8; TOTAL=9.1; FLOORS=1
# Peterson, J.H., Machine Shop, Portland -- bespoke manual sculpt, tranche24. Front outward az 359deg per nomination/photo; render az 146.
# Evidence: Sec7+photos: brick machine shop 1913 40x85ft 1st c30ft front, Flemish bond red/clinker, symmetric two-stepped parapet round radial window, garage door paired 4/4 windows entry, low gable skylights sidewalls, two chimneys
b=B(REF, wall=(0.52, 0.28, 0.22), roof=(0.35, 0.33, 0.32), trim=(0.8, 0.74, 0.66), accent=(0.32, 0.24, 0.3))
FRONT=front_edge(b,359)
b.walls(EAVE); b.gable_roof(EAVE-0.7,TOTAL-0.4,hip=False); band(b,7.2,7.8,'accent',off=0.22); panels(b,FRONT,4,0.2,3.6,w=2.0); panels(b,FRONT,1,5.6,7.0,w=1.4,arch=True); crests(b,FRONT,EAVE,count=3); chimneys(b,2,TOTAL+0.3,mat='accent')
# render2 fix after render1-vs-photo review:
band(b,6.4,6.8,'trim',off=0.2)
# independent review fix (render3): duplicated crests read as crenellation; Sec7 two-stepped parapet + round radial window. Removed second crest row, added stepped centrepiece + round-window panel, skylight boxes
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,0.2); b.box('wall',_x,_y,EAVE,EAVE+1.15,4.6,0.55,yaw=_yaw); b.box('glass',_x,_y,5.55,7.05,1.5,0.2,yaw=_yaw)
for _t in (0.3,0.7):
 _x,_y=_fp(_t,-3.2); b.box('glass',_x,_y,TOTAL-0.55,TOTAL-0.15,2.4,1.8,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: brick machine shop 1913 40x85ft 1st c30ft front, Flemish bond red/clinker, symmetric two-stepped parapet round radial window, garage door paired 4/4 windows entry, low gable skylights sidewalls, two chimneys','Queue footprint 310m2 GERS 7b66ec1d-b131-4b95-b5ca-da3094af83c4 front az 359deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 8.1; see evidence')
