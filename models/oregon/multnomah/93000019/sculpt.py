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
REF='93000019'; AZ=49; EAVE=7.0; TOTAL=10.6; FLOORS=2
# Wilcox, Theodore B., Country Estate, Portland -- bespoke manual sculpt, tranche24. Front outward az 96deg per nomination/photo; render az 49.
# Evidence: Sec7+photos: Colonial Revival country estate 1915-17 165ft long gray cedar shakes white pilaster corners dentil cornice triglyph frieze, intersecting gables hipped service wing, pedimented dormers blue shutters 8/8+8/12 sash, loggia segmental arches Doric columns porte-cochere broken pediments
b=B(REF, wall=(0.62, 0.62, 0.6), roof=(0.4, 0.38, 0.36), trim=(0.93, 0.92, 0.9), accent=(0.3, 0.42, 0.62))
FRONT=front_edge(b,96)
b.walls(EAVE); band(b,6.45,7.0,'trim',off=0.24); b.gable_roof(EAVE,TOTAL,hip=True); openings(b,FRONT,2,EAVE,spacing=3.6,w=1.15); dormers_front(b,FRONT,4,EAVE,TOTAL); columns_front(b,FRONT,6,3.4,depth=1.8,width_frac=0.55,r=0.3); pediment_front(b,FRONT,3.95,5.4,width_frac=0.24,depth=1.9); chimneys(b,3,TOTAL+0.6,mat='stone')
# render2 fix after render1-vs-photo review:
# independent review fix (render3): blue shutter strip + columns/pediment obscured loggia segmental arches/porte-cochere; replaced strip with paired blue shutters, added loggia arch panels
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.12,0.26,0.74,0.88):
 for _s in (-0.9,0.9):
  _x,_y=_fp(_t+_s/_L,0.16); b.box('accent',_x,_y,3.9,5.9,0.55,0.12,yaw=_yaw)
panels(b,FRONT,5,0.25,3.1,w=1.7,arch=True)

finish(b,EAVE,TOTAL,['Sec7+photos: Colonial Revival country estate 1915-17 165ft long gray cedar shakes white pilaster corners dentil cornice triglyph frieze, intersecting gables hipped service wing, pedimented dormers blue shutters 8/8+8/12 sash, loggia segmental arches Doric columns porte-cochere broken pediments','Queue footprint 601m2 GERS 8d7f8ce4-5d61-4788-abfc-a4e066b981e8 front az 96deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 6.459523677825928; see evidence')
