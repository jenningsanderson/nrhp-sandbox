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
 {'gersId':'218c29b3-2d8a-4088-8a92-ef89780bfa53','version':2,
  'outline':[[-122.9723823,44.8432247],[-122.9724604,44.8432057],[-122.972388,44.843056],[-122.9724479,44.8430414],[-122.9724051,44.8429529],[-122.9723115,44.8429757],[-122.9723222,44.8429978],[-122.972237,44.8430185],[-122.9722691,44.8430849],[-122.9723099,44.843075],[-122.9723823,44.8432247]]},
]
footprints.use(FOOTPRINTS, name='Delaney--Edwards House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='04000729'; AZ=349  # independent-review render3 azimuth: principal front elevation (front edge outward ~161deg)
# Delaney--Edwards House, Salem — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1845 vernacular farmhouse 2st gable end south + lower parlor wing perpendicular, hip wrap porch square posts, kitchen/woodshed additions, weatherboard; photo white farmhouse+wing
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.0; TOTAL=9.0; FLOORS=2; FRONT=4  # front edge outward azimuth ~161deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.4,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 long rear mass hid 1845 gable-end farmhouse, lower parlor wing and hip wrap porch; azimuth to south front, porch widened/deepened as wrap porch
finish(b,EAVE,TOTAL,['Sec7: 1845 vernacular farmhouse 2st gable end south + lower parlor wing perpendicular, hip wrap porch square posts, kitchen/woodshed additions, weatherboard; photo white farmhouse+wing', 'Queue footprint 252m2 height 4.66447114944458 score 70.1 front edge 4 (az 161)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
