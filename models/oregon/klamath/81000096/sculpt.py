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
REF='81000096'; AZ=106  # independent-review render3 azimuth: principal front elevation (front edge outward ~44deg)
# Crater Lake Lodge, Klamath Falls — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Crater Lake Lodge stone rubble ground floor lobby/lounge/dining + kitchen wing, shingle upper, steep 12/12 roof jerkinhead ends shed dormers 3rd/4th rows, 3 stone chimneys, annex wings 1922; photo long stone/shingle lodge dormers
b=B(REF,wall=(0.58, 0.50, 0.42),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=9.6; TOTAL=15.0; FLOORS=3; FRONT=8  # front edge outward azimuth ~44deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.0,arch=False,storefront=False,win_h=1.55)
band(b,0,3.4,'stone',0.20)  # rubble-stone ground floor  # stonebase per Sec7/photo
dormers_front(b,FRONT,6,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,3,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: brown slab hid stone ground floor, shingle upper walls and shed dormer rows; stone band raised to ground-floor height, wall shingles lightened vs roof, azimuth to south front
finish(b,EAVE,TOTAL,['Sec7: Crater Lake Lodge stone rubble ground floor lobby/lounge/dining + kitchen wing, shingle upper, steep 12/12 roof jerkinhead ends shed dormers 3rd/4th rows, 3 stone chimneys, annex wings 1922; photo long stone/shingle lodge dormers', 'Queue footprint 1386m2 height None score 66.4 front edge 8 (az 44)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
