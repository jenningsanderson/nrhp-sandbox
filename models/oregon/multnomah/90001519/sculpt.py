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
 {'gersId':'b8ba2099-fdbc-4606-ac7a-1d1906d61575','version':1,
  'outline':[[-122.7101922,45.5311337],[-122.7102055,45.5311394],[-122.7102466,45.5310904],[-122.7102327,45.5310838],[-122.7102589,45.5310535],[-122.7100082,45.5309523],[-122.7099976,45.5309658],[-122.7099763,45.5309561],[-122.709965,45.5309664],[-122.7099358,45.5309551],[-122.7098907,45.5310041],[-122.7098368,45.530979],[-122.7098013,45.5310237],[-122.7098667,45.5310587],[-122.7098631,45.5310675],[-122.7099062,45.5310841],[-122.7099099,45.5310776],[-122.7099271,45.5310847],[-122.7099576,45.5310451],[-122.7100062,45.5310684],[-122.7100261,45.5310447],[-122.7101071,45.5310775],[-122.7100883,45.5310981],[-122.7101891,45.5311388],[-122.7101922,45.5311337]]},
]
footprints.use(FOOTPRINTS, name='Taylor, Fred E., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='90001519'; AZ=300  # independent-review render3 azimuth: principal front elevation (front edge outward ~210deg)
# Taylor, Fred E., House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1918 Arts/English Cottage 2.5st stucco half-timber shingles irregular plan, hip+clipped gable south front, 5-sided bay north oriel east, exterior chimney east; photo stucco hip/gable
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.8; TOTAL=10.4; FLOORS=2; FRONT=4  # front edge outward azimuth ~210deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
gablet(b,FRONT,t=0.5,w=1.9,h0=EAVE-0.2,h=TOTAL-0.6)  # gablet per Sec7/photo
# Independent review fix: render2 sprawling low mass with 3 rows hid steep hip/clipped-gable south front and exterior chimney; opening rows corrected to 2, half-timber band removed from stucco front (half-timber is gable/upper detail), gablet shrunk, azimuth to south front
finish(b,EAVE,TOTAL,['Sec7: 1918 Arts/English Cottage 2.5st stucco half-timber shingles irregular plan, hip+clipped gable south front, 5-sided bay north oriel east, exterior chimney east; photo stucco hip/gable', 'Queue footprint 343m2 height 5.9 score 66.9 front edge 4 (az 210)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
