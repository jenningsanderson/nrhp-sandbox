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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='87000333'; AZ=192  # independent-review render3 azimuth: principal front elevation (front edge outward ~318deg)
# Cain House, Dayton — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: T-plan 1st 26x32ft, tongue-groove siding, gable wood shingles boxed eaves, hip-roof front porch 4 turned posts, 3 bays; photo small cottage porch
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=3.4; TOTAL=5.6; FLOORS=1; FRONT=1  # front edge outward azimuth ~318deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.55,depth=2.2,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
# Independent review fix: held confirmed: footprint long merged mass vs 26x32ft T-plan cottage in photo; azimuth corrected to front porch elevation, porch widened
finish(b,EAVE,TOTAL,['Sec7: T-plan 1st 26x32ft, tongue-groove siding, gable wood shingles boxed eaves, hip-roof front porch 4 turned posts, 3 bays; photo small cottage porch', 'Queue footprint 207m2 height 4.70179557800293 score 70.8 front edge 1 (az 318)'],['Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
