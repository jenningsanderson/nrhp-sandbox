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
REF='74001675'; AZ=40  # independent-review render3 azimuth: principal front elevation (front edge outward ~110deg)
# Dibble, Horace L., House, Molalla — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1859 saltbox 2st east front 1st rear lean-to, lapped siding, large brick chimney west slope, box cornice returns; photo saltbox form
b=B(REF,wall=(0.55, 0.53, 0.48),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=5.6; TOTAL=8.2; FLOORS=2; FRONT=4  # front edge outward azimuth ~110deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
saltbox_roof(b,EAVE,TOTAL)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
porch_front(b,FRONT,width_frac=0.3,depth=1.8,h=min(3.0,EAVE-0.4),cols=2)  # porch per Sec7/photo
# Independent review fix: held confirmed: long merged footprint vs saltbox farmhouse; azimuth corrected to east front, invented porch narrowed to small front porch in photo
finish(b,EAVE,TOTAL,['Sec7: 1859 saltbox 2st east front 1st rear lean-to, lapped siding, large brick chimney west slope, box cornice returns; photo saltbox form', 'Queue footprint 201m2 height 4.495112419128418 score 66.1 front edge 4 (az 110)'],['Footprint 201m2/24.7m long vs nomination saltbox farmhouse (photo modest 2st/1st lean-to); oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 201m2/24.7m long vs nomination saltbox farmhouse (photo modest 2st/1st lean-to); oversize/merges adjacent mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
