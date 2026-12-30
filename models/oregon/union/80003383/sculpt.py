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
 {'gersId':'8bb72f55-f8d2-4d75-838b-80a39b821066','version':2,
  'outline':[[-117.9175241,45.5656689],[-117.9175216,45.5658179],[-117.9179478,45.5658214],[-117.9179504,45.5656724],[-117.9175241,45.5656689]]},
]
footprints.use(FOOTPRINTS, name='Elgin City Hall and Opera House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='80003383'; AZ=54; EAVE=9.2; TOTAL=11.4; FLOORS=2
# Elgin City Hall and Opera House, Elgin -- bespoke manual sculpt, tranche24. Front outward az 91deg per nomination/photo; render az 54.
# Evidence: Sec7+photos: City Hall/Opera 1912 2st brick 50x100ft ashlar ground course, east three tripartite bays central recessed entry Ionic pilasters, entablature corbelled banding dentil cornice broken pediment crest, rear 3st flies + bell tower shed; photos east pediment brick
b=B(REF, wall=(0.6, 0.32, 0.26), roof=(0.42, 0.4, 0.38), trim=(0.86, 0.82, 0.74), accent=(0.55, 0.5, 0.46))
FRONT=front_edge(b,91)
b.walls(EAVE); band(b,0,2.4,'stone'); flat_roof2(b,EAVE); band(b,8.4,9.2,'trim',off=0.28); openings(b,FRONT,2,EAVE,spacing=3.8,w=1.7,arch=False,win_h=2.0); crests(b,FRONT,EAVE+0.35,count=1)
# render2 fix after render1-vs-photo review:
columns_front(b,FRONT,2,8.6,depth=1.1,width_frac=0.42,r=0.48); pediment_front(b,FRONT,EAVE+0.35,12.0,width_frac=0.5,depth=1.1)
# independent review fix (render3): portico duplicated at two scales + crest; removed smaller first columns/pediment, kept central broken-pediment portico, rear flies/bell tower labelled gap (footprint depth too shallow to site them without roof slab)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,1.25); b.box('stone',_x,_y,0,0.9,6.0,2.2,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: City Hall/Opera 1912 2st brick 50x100ft ashlar ground course, east three tripartite bays central recessed entry Ionic pilasters, entablature corbelled banding dentil cornice broken pediment crest, rear 3st flies + bell tower shed; photos east pediment brick','Queue footprint 553m2 GERS 8bb72f55-f8d2-4d75-838b-80a39b821066 front az 91deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch='footprint 553m2 vs 50x100ft main block (465m2) incl rear flies/shed; rear mass retained',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 10.014375686645508; see evidence')
