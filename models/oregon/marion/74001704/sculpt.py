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
 {'gersId':'bec7941e-6f72-4fcd-8da8-1e28d35f4717','version':2,
  'outline':[[-122.861041,45.147205],[-122.860934,45.147181],[-122.860881,45.147297],[-122.860987,45.147321],[-122.861041,45.147205]]},
]
footprints.use(FOOTPRINTS, name='Settlemier, Jesse H., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings, porch_front, columns_front, pediment_front, tower_corner, chimneys, dormers_front, crests, crenellate, balconies_front, awning_front, bay_front, flat_roof2, front_edge, barrel, dome
from _oregon_finish import finish
REF='74001704'; AZ=37; EAVE=6.8; TOTAL=11.2; FLOORS=2
# Settlemier, Jesse H., House, Woodburn -- bespoke manual sculpt, tranche24. Front outward az 108deg per nomination/photo; render az 37.
# Evidence: Sec7+photos: Late Queen Anne 1889 2st+attic central hip gabled N/E wings, NE rounded tower conical candle-snuffer roof two-story concentric porch balcony, porte-cochere, shingled skirt frieze; photos tower porch
b=B(REF, wall=(0.84, 0.8, 0.72), roof=(0.4, 0.36, 0.32), trim=(0.93, 0.9, 0.84), accent=(0.55, 0.42, 0.34))
FRONT=front_edge(b,108)
b.walls(EAVE); band(b,3.4,3.9,'accent'); b.gable_roof(EAVE,TOTAL-1.2,hip=True); openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0); tower_corner(b,FRONT,side=1,size=3.4,h=8.2,roof_h=3.4,octagon=True); porch_front(b,FRONT,width_frac=0.8,depth=2.2,h=3.1,cols=5); porch_front(b,FRONT,width_frac=0.8,depth=2.2,h=6.2,cols=5)
# render2 fix after render1-vs-photo review:
band(b,EAVE-0.45,EAVE-0.15,'trim',off=0.16)  # render2 refinement: eave/cornice band from photo
# independent review fix (render3): two porch roofs read as floating duplicates; kept evidenced two-story concentric porch but added balcony rail/posts linking levels + porte-cochere slab. Held fragment confirmed
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,2.15); b.box('trim',_x,_y,3.25,3.5,_L*0.78,0.12,yaw=_yaw)
for _t in (0.18,0.5,0.82):
 _x,_y=_fp(_t,2.05); b.box('trim',_x,_y,3.1,6.0,0.22,0.22)
_x,_y=_fp(0.88,2.4); b.box('roof',_x,_y,3.0,3.25,5.5,3.4,yaw=_yaw)

finish(b,EAVE,TOTAL,['Sec7+photos: Late Queen Anne 1889 2st+attic central hip gabled N/E wings, NE rounded tower conical candle-snuffer roof two-story concentric porch balcony, porte-cochere, shingled skirt frieze; photos tower porch','Queue footprint 119m2 GERS bec7941e-6f72-4fcd-8da8-1e28d35f4717 front az 108deg'],['Unseen/secondary elevations inferred plain from footprint; bay rhythm from nomination Sec7/photos on principal facade', 'Render iteration x2 in REVIEW; fine ornament as bands/blocks, no photo textures', 'Sculptor pass only; separate reviewer follows (no render3/independent review by sculptor)'],materials=None,held=True,held_reason='Footprint 119m2 too small for 2st+attic 11-room house with wings/tower/porte-cochere; fragment, needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/dimensions + photos, checked vs Overture height 5.067661285400391; see evidence')
