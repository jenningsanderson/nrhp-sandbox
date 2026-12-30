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
 {'gersId':'b6024aa7-026d-4d74-a3ca-d9baf8072f07','version':4,
  'outline':[[-122.8162377,42.2730394],[-122.8161268,42.2730987],[-122.8162224,42.2731967],[-122.8163334,42.2731373],[-122.8162377,42.2730394]]},
]
footprints.use(FOOTPRINTS, name='McManus, Patrick F., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='78002293'; AZ=96  # independent-review render3 azimuth: principal front elevation (front edge outward ~54deg)
# McManus, Patrick F., House, Phoenix — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1853-55 Classical Revival 1.5st square plan gable rear slope extended over 1st rear addition, full porch 6 square columns shallow hip frieze, cornice returns, brick chimney ridge; photo porch columns gable
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=4.0; TOTAL=7.0; FLOORS=1; FRONT=1  # front edge outward azimuth ~54deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.6,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 rear elevation, full porch with 6 square columns invisible; azimuth corrected to front porch elevation, porch deepened, opening rows corrected to 1 main floor + attic
finish(b,EAVE,TOTAL,['Sec7: 1853-55 Classical Revival 1.5st square plan gable rear slope extended over 1st rear addition, full porch 6 square columns shallow hip frieze, cornice returns, brick chimney ridge; photo porch columns gable', 'Queue footprint 151m2 height 5.14759635925293 score 66.0 front edge 1 (az 54)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
