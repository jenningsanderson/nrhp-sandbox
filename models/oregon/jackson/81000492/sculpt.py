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
REF='81000492'; AZ=85  # independent-review render3 azimuth: principal front elevation (front edge outward ~65deg)
# Bybee, Frank E., House, Jacksonville — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: c1900 Rural Gothic T-plan 1.5st arm16x36+stem12x24ft, steep gables, twin gable dormers NE, hip porch turned posts, white clapboard, attached 18x18ft ~45ft battered water tower hip roof; photo house+dormers tower behind
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.55, 0.53, 0.48),trim=(0.92, 0.9, 0.85),accent=(0.48, 0.22, 0.16))
EAVE=4.4; TOTAL=7.6; FLOORS=2; FRONT=15  # front edge outward azimuth ~65deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.7,depth=2.0,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
dormers_front(b,FRONT,2,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
water_tower(b,FRONT)  # watertower per Sec7/photo
# Independent review fix: DEMOTED publishable->held: footprint 229m2 vs T-plan arm 16x36ft + stem 12x24ft + porch (~86m2) plus 18x18ft water tower (~30m2); merges adjacent mass, needs rematch; azimuth corrected to NE front so twin dormers/porch/tower read
finish(b,EAVE,TOTAL,['Sec7: c1900 Rural Gothic T-plan 1.5st arm16x36+stem12x24ft, steep gables, twin gable dormers NE, hip porch turned posts, white clapboard, attached 18x18ft ~45ft battered water tower hip roof; photo house+dormers tower behind', 'Queue footprint 229m2 height 3.672102928161621 score 70.1 front edge 15 (az 65)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 229m2 vs nomination T-plan arm 16x36ft + stem 12x24ft + porch (~86m2) plus 18x18ft water tower (~30m2); oversize/merges adjacent mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
