# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'14e9a333-2378-47cf-86b5-2645b2c922f5','version':2,
  'outline':[[-122.8198836,42.3054275],[-122.8200483,42.305417],[-122.8200483,42.3052727],[-122.8198836,42.3052727],[-122.8198836,42.3054275]]},
]
footprints.use(FOOTPRINTS, name='Furry, Frederic E., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='80003324'; AZ=60  # independent-review render3 azimuth: principal front elevation (front edge outward ~90deg)
# Furry, Frederic E., House, Medford — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: farmhouse T-plan 1st 17x24ft block + kitchen ell + 1901-05 2st SE wing, clapboard shingled gables boxed eaves, screened front porch, tripartite window; photo 2st wing + ell
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.0; TOTAL=8.8; FLOORS=2; FRONT=3  # front edge outward azimuth ~90deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.65,depth=2.4,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 plain long rear mass hid 2-storey SE wing, screened front porch and tripartite window; azimuth corrected to east/south front, porch deepened, invented bay removed (bay replaced by flush tripartite window)
finish(b,EAVE,TOTAL,['Sec7: farmhouse T-plan 1st 17x24ft block + kitchen ell + 1901-05 2st SE wing, clapboard shingled gables boxed eaves, screened front porch, tripartite window; photo 2st wing + ell', 'Queue footprint 225m2 height 4.708948135375977 score 67.1 front edge 3 (az 90)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
