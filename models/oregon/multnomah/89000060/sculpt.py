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
REF='89000060'; AZ=42  # independent-review render3 azimuth: principal front elevation (front edge outward ~108deg)
# Rosenfeld, Dr. James, House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1922 English Cottage 2.5st L-plan roughcast stucco, steep hip/gable jerkinhead simulated thatch, dormers half-timber, prominent chimneys, Tudor arch entry; elevation drawing steep gables
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.8; TOTAL=11.0; FLOORS=2; FRONT=10  # front edge outward azimuth ~108deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
dormers_front(b,FRONT,2,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
halftimber_front(b,FRONT,EAVE*0.52,EAVE-0.15,studs=8)  # halftimber per Sec7/photo
arch_front(b,FRONT,t=0.5,w=2.6,h0=0.2,h1=min(EAVE-0.3,4.6))  # arch per Sec7/photo
# Independent review fix: render2 showed plain rear with 3 window rows; steep hip/gable front, half-timber dormer and Tudor arch were far side, azimuth to east front and opening rows corrected to 2 main floors
finish(b,EAVE,TOTAL,['Sec7: 1922 English Cottage 2.5st L-plan roughcast stucco, steep hip/gable jerkinhead simulated thatch, dormers half-timber, prominent chimneys, Tudor arch entry; elevation drawing steep gables', 'Queue footprint 244m2 height 9.2 score 70.4 front edge 10 (az 108)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
