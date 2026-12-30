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
 {'gersId':'8636c7d6-9793-4f3b-84ae-509ab0ddf923','version':2,
  'outline':[[-121.3193748,44.0577966],[-121.319289,44.0578718],[-121.3194367,44.0579589],[-121.3195226,44.0578838],[-121.3193748,44.0577966]]},
]
footprints.use(FOOTPRINTS, name='Moore, Robert D., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='99000603'; AZ=111  # independent-review render3 azimuth: principal front elevation (front edge outward ~39deg)
# Moore, Robert D., House, Bend — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1921 American Foursquare Colonial Revival 2st clapboard, hip roof hip dormers E+N, boxed eaves, gabled entry cornice returns 2 square columns, bay window; photo foursquare/dormer
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=6.4; TOTAL=8.8; FLOORS=2; FRONT=1  # front edge outward azimuth ~39deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
dormers_front(b,FRONT,2,EAVE,TOTAL)  # dormers per Sec7/photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5)  # pediment per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
# Independent review fix: DEMOTED publishable->held: footprint rectangle ~15.3x10.8m (50x35ft,165m2) contradicts Sec7 38x26.5ft (11.6x8.1m,94m2) foursquare even allowing sunroom/side porch/bay; merges adjacent mass, needs rematch; azimuth corrected to north main facade, entry pediment retained
finish(b,EAVE,TOTAL,['Sec7: 1921 American Foursquare Colonial Revival 2st clapboard, hip roof hip dormers E+N, boxed eaves, gabled entry cornice returns 2 square columns, bay window; photo foursquare/dormer', 'Queue footprint 165m2 height 6.238262176513672 score 69.6 front edge 1 (az 39)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint ~15.3x10.8m (50x35ft,165m2) vs nomination 38x26.5ft (11.6x8.1m,94m2) foursquare; oversize/merges adjacent mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
