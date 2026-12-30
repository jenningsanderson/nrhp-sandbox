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
 {'gersId':'e958d961-8da3-4ab4-bc07-5a9cdecc29b0','version':2,
  'outline':[[-123.0575101,44.9667047],[-123.0575523,44.9667635],[-123.0576747,44.9667195],[-123.057756,44.9668325],[-123.0578702,44.9667915],[-123.057751,44.9666256],[-123.057687,44.9666486],[-123.0576762,44.9666335],[-123.0576174,44.9666547],[-123.0576239,44.9666637],[-123.0575101,44.9667047]]},
]
footprints.use(FOOTPRINTS, name='Harritt, Jesse and Julia, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='99000356'; AZ=267  # independent-review render3 azimuth: principal front elevation (front edge outward ~243deg)
# Harritt, Jesse and Julia, House, Salem — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: c1858 Classical Revival 2st frame horizontal siding, low-pitch pedimented gables, 6/6 sash, portico balustrade square columns, 1st rear/north additions; photo white portico house
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.6; TOTAL=9.0; FLOORS=2; FRONT=4  # front edge outward azimuth ~243deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
columns_front(b,FRONT,4,EAVE-0.3,depth=2.2,width_frac=0.42)  # columns per Sec7/photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5)  # pediment per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 showed rear elevation, portico with balustrade/square columns invisible; azimuth corrected to principal front, columns widened to portico scale
finish(b,EAVE,TOTAL,['Sec7: c1858 Classical Revival 2st frame horizontal siding, low-pitch pedimented gables, 6/6 sash, portico balustrade square columns, 1st rear/north additions; photo white portico house', 'Queue footprint 297m2 height 7.151385307312012 score 70.5 front edge 4 (az 243)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
