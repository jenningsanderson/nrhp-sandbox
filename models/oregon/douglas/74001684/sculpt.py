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
 {'gersId':'f5631cca-baf4-4169-b5cf-2164e67e2fd3','version':2,
  'outline':[[-123.345702,43.2121017],[-123.3457637,43.2120225],[-123.3456202,43.2119688],[-123.3455598,43.2120538],[-123.345702,43.2121017]]},
]
footprints.use(FOOTPRINTS, name='Floed, Creed, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='74001684'; AZ=303  # independent-review render3 azimuth: principal front elevation (front edge outward ~207deg)
# Floed, Creed, House, Roseburg — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1853-54 2st central hall, 2-storey south piazza Classic Revival carpenter detail, medium gable slope continues flatter over piazza, 6/6 sash, rear 1st wing; photo piazza
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.2; TOTAL=8.6; FLOORS=2; FRONT=1  # front edge outward azimuth ~207deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
piazza(b,FRONT,h=EAVE-0.1)  # piazza per Sec7/photo
# Independent review fix: two-storey piazza read as flat decks on side elevation; azimuth corrected to south-east front so piazza posts/decks and gable slope over piazza read
finish(b,EAVE,TOTAL,['Sec7: 1853-54 2st central hall, 2-storey south piazza Classic Revival carpenter detail, medium gable slope continues flatter over piazza, 6/6 sash, rear 1st wing; photo piazza', 'Queue footprint 134m2 height 3.8817734718322754 score 69.0 front edge 1 (az 207)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
