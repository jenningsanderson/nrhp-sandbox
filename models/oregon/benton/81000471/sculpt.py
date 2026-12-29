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
REF='81000471'; AZ=310  # independent-review render3 azimuth: principal front elevation (front edge outward ~200deg)
# Bosworth, Dr. Ralph Lyman, House, Corvallis — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1922 English Cottage 2st brick/stucco 41x30ft, hip + cross gable east, 14x18ft solarium segmental-arched multipane, red composition shingles, tapered chimney clay pots; photo white stucco/solarium
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.48, 0.22, 0.16),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=6.2; TOTAL=8.8; FLOORS=2; FRONT=5  # front edge outward azimuth ~200deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
solarium(b,FRONT)  # solarium per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
gablet(b,FRONT,t=0.5,w=2.6,h0=EAVE-0.5,h=TOTAL-0.2)  # gablet per Sec7/photo
arch_front(b,FRONT,t=0.5,w=1.5,h0=0.2,h1=3.1)  # arch per Sec7/photo
# Independent review fix: solarium sat centre-front like a garage and blank arch panel dominated entry; solarium shifted to east end (side=front-right edge), arch panel shrunk to segmental entry, azimuth to south front
finish(b,EAVE,TOTAL,['Sec7: 1922 English Cottage 2st brick/stucco 41x30ft, hip + cross gable east, 14x18ft solarium segmental-arched multipane, red composition shingles, tapered chimney clay pots; photo white stucco/solarium', 'Queue footprint 209m2 height 4.4290289878845215 score 70.6 front edge 5 (az 200)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
