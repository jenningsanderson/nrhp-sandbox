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
 {'gersId':'70a80fe8-a538-48bf-846b-633ef57e15a0','version':1,
  'outline':[[-123.092625,44.0487035],[-123.0926231,44.0485109],[-123.0920133,44.0485102],[-123.092016,44.0487162],[-123.0926058,44.0487152],[-123.092625,44.0487035]]},
]
footprints.use(FOOTPRINTS, name='Schaefers Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_finish import finish
REF='79003735'; AZ=145; EAVE=8.6; TOTAL=9.8; FLOORS=2
# Schaefers Building, Eugene -- bespoke manual sculpt, tranche24. Front outward az 360deg per nomination/photo; render az 145.
# Evidence: Sec7+photos: 2st commercial c80x160ft bevel NW corner, pale yellow-orange pressed brick piers 11 north/5 west bays, chevrons cast-concrete arched bands tripartite windows, broken zigzag parapet, stepped-arch storefronts
b=B(REF, wall=(0.82, 0.66, 0.44), roof=(0.42, 0.4, 0.38), trim=(0.88, 0.82, 0.7), accent=(0.58, 0.4, 0.28))
FRONT=front_edge(b,360)
b.walls(EAVE); flat_roof2(b,EAVE); band(b,4.1,4.5,'trim'); openings(b,FRONT,2,EAVE,spacing=4.2,w=2.0,storefront=True,arch=True,win_h=1.9); crenellate(b,FRONT,EAVE+0.35,count=22)
# render2 fix after render1-vs-photo review:
# independent review fix (render3): crests+crenellation+full-height columns with entablature triple-counted broken zigzag parapet/piers; removed crests, kept single crenellated parapet, pier strips instead of columns
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _k in range(12):
 _x,_y=_fp(( _k+0.5)/12,0.16); b.box('accent',_x,_y,0,EAVE,0.55,0.18,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: 2st commercial c80x160ft bevel NW corner, pale yellow-orange pressed brick piers 11 north/5 west bays, chevrons cast-concrete arched bands tripartite windows, broken zigzag parapet, stepped-arch storefronts','Queue footprint 1111m2 GERS 70a80fe8-a538-48bf-846b-633ef57e15a0 front az 360deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height None; see evidence')
