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
 {'gersId':'d2d09496-a72d-4c68-bd70-b83102a4967e','version':1,
  'outline':[[-122.8787579,42.3254668],[-122.8787717,42.3254812],[-122.8788598,42.3254351],[-122.8788415,42.3254159],[-122.8790165,42.3253243],[-122.8789367,42.3252403],[-122.8789283,42.3252447],[-122.8788995,42.3252144],[-122.8788564,42.325237],[-122.8788835,42.3252656],[-122.8787728,42.3253236],[-122.8787669,42.3253174],[-122.8787357,42.3252846],[-122.8787907,42.3252558],[-122.8788149,42.3252432],[-122.8787525,42.3251775],[-122.8786195,42.3252471],[-122.8786163,42.3252437],[-122.8784507,42.3250696],[-122.8784875,42.3250503],[-122.8785072,42.3250711],[-122.8785924,42.3250265],[-122.8785721,42.3250051],[-122.8785968,42.3249921],[-122.8785496,42.3249424],[-122.8785667,42.3249335],[-122.8785692,42.3249223],[-122.8785546,42.3249069],[-122.878469,42.3248964],[-122.8784539,42.3248805],[-122.8784375,42.3248632],[-122.8784331,42.3248585],[-122.878396,42.3248779],[-122.8783666,42.324847],[-122.8783642,42.3248445],[-122.8783517,42.324851],[-122.8783074,42.3248742],[-122.8783374,42.3249058],[-122.8782608,42.3249459],[-122.8782881,42.3249747],[-122.8782764,42.3249808],[-122.8783731,42.3250825],[-122.8783578,42.3250905],[-122.8785288,42.3252705],[-122.878729,42.325481],[-122.8787295,42.3254816],[-122.8787579,42.3254668]]},
]
footprints.use(FOOTPRINTS, name='Hafer, Edgar F., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='83002153'; AZ=5  # independent-review render3 azimuth: principal front elevation (front edge outward ~145deg)
# Hafer, Edgar F., House, Medford — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1905 Colonial Revival 2.5st clapboard ~80x68ft, hip roof hipped dormer each slope, cross gable west, 2 massive stone chimneys; photo hip/dormers/portico
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=7.4; TOTAL=10.8; FLOORS=3; FRONT=20  # front edge outward azimuth ~145deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.0,arch=False,storefront=False,win_h=1.55)
columns_front(b,FRONT,4,EAVE-0.3,depth=1.7,width_frac=0.55)  # columns per Sec7/photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5)  # pediment per Sec7/photo
dormers_front(b,FRONT,2,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: held confirmed: 1287m2 complex vs 80x68ft house; azimuth corrected toward principal facade/portico
finish(b,EAVE,TOTAL,['Sec7: 1905 Colonial Revival 2.5st clapboard ~80x68ft, hip roof hipped dormer each slope, cross gable west, 2 massive stone chimneys; photo hip/dormers/portico', 'Queue footprint 1287m2 height None score 69.7 front edge 20 (az 145)'],['Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split',mismatch='footprint-merged',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
