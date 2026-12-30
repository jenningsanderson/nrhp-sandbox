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
 {'gersId':'f8abac03-a7ef-4a9e-88a5-019a35717673','version':2,
  'outline':[[-122.2485495,45.5329983],[-122.248689,45.5329969],[-122.2486972,45.532817],[-122.2486118,45.5328126],[-122.248611,45.5327851],[-122.2485131,45.5327898],[-122.2485188,45.5328229],[-122.2484853,45.5328218],[-122.2484874,45.5328518],[-122.2484597,45.5328522],[-122.2484536,45.5329155],[-122.2485055,45.5329163],[-122.2485044,45.5329917],[-122.2484514,45.5329933],[-122.2484536,45.5330637],[-122.2485514,45.5330598],[-122.2485495,45.5329983]]},
]
footprints.use(FOOTPRINTS, name='View Point Inn')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='85000367'; AZ=238  # independent-review render3 azimuth: principal front elevation (front edge outward ~272deg)
# View Point Inn, Corbett — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1924 View Point Inn Arts/Tudor white shingle half-timber boards, main 62x30ft prominent gable bellcast, 3 west gabled dormers, 10ft verandah 5 bays, gabled wings, brick chimney pots; photo dormers/verandah halftimber
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.42, 0.36, 0.3),trim=(0.36, 0.26, 0.19),accent=(0.36, 0.26, 0.19))
EAVE=4.4; TOTAL=9.4; FLOORS=2; FRONT=1  # front edge outward azimuth ~272deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=3.0,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
dormers_front(b,FRONT,3,EAVE,TOTAL)  # dormers per Sec7/photo
halftimber_front(b,FRONT,EAVE*0.52,EAVE-0.15,studs=8)  # halftimber per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 showed rear/garage side, 3 west gabled dormers and 10ft verandah invisible; azimuth corrected to west primary facade, porch deepened to verandah scale
finish(b,EAVE,TOTAL,['Sec7: 1924 View Point Inn Arts/Tudor white shingle half-timber boards, main 62x30ft prominent gable bellcast, 3 west gabled dormers, 10ft verandah 5 bays, gabled wings, brick chimney pots; photo dormers/verandah halftimber', 'Queue footprint 409m2 height 5.97765588760376 score 68.2 front edge 1 (az 272)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
