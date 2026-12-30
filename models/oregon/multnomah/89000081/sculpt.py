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
 {'gersId':'dee2ab83-6a31-41a6-8e65-2e0c8553ee09','version':1,
  'outline':[[-122.629186,45.5173512],[-122.6293833,45.5173519],[-122.6293838,45.5172786],[-122.6291865,45.517278],[-122.629186,45.5173512]]},
]
footprints.use(FOOTPRINTS, name='Mohle, Wilhelmina, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='89000081'; AZ=150  # independent-review render3 azimuth: principal front elevation (front edge outward ~0deg)
# Mohle, Wilhelmina, House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Queen Anne 2.5st hip + 3 cross gables over 2st polygonal bays, wrap porch NW flat roof balustrade, shiplap/shingle bands fishscale, Palladian gable windows; photo hip gables bays porch
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=7.0; TOTAL=11.4; FLOORS=2; FRONT=0  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.8,depth=2.4,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
gablet(b,FRONT,t=0.5,w=1.9,h0=EAVE-0.2,h=TOTAL-0.6)  # gablet per Sec7/photo
band(b,EAVE*0.48,EAVE*0.48+0.35,'trim',0.13)  # belt per Sec7/photo
# Independent review fix: 3 window rows and blank gablet hid 2.5-storey hip/cross-gable bays and wrap porch; rows corrected to 2, gablet shrunk, porch widened
finish(b,EAVE,TOTAL,['Sec7: Queen Anne 2.5st hip + 3 cross gables over 2st polygonal bays, wrap porch NW flat roof balustrade, shiplap/shingle bands fishscale, Palladian gable windows; photo hip gables bays porch', 'Queue footprint 125m2 height 12.0 score 66.6 front edge 0 (az 0)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
