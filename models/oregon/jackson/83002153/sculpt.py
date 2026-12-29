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
REF='83002153'; AZ=5  # independent-review render3 azimuth: principal front elevation (front edge outward ~145deg)
# Hafer, Edgar F., House, Medford — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1905 Colonial Revival 2.5st clapboard ~80x68ft, hip roof hipped dormer each slope, cross gable west, 2 massive stone chimneys; photo hip/dormers/portico
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=7.4; TOTAL=10.8; FLOORS=3; FRONT=20  # front edge outward azimuth ~145deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.0,arch=False,storefront=False,win_h=1.55)
columns_front(b,FRONT,4,EAVE-0.3,depth=1.7,width_frac=0.55)  # columns per Sec7/photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5)  # pediment per Sec7/photo
dormers_front(b,FRONT,2,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: held confirmed: 1287m2 complex vs 80x68ft house; azimuth corrected toward principal facade/portico
finish(b,EAVE,TOTAL,['Sec7: 1905 Colonial Revival 2.5st clapboard ~80x68ft, hip roof hipped dormer each slope, cross gable west, 2 massive stone chimneys; photo hip/dormers/portico', 'Queue footprint 1287m2 height None score 69.7 front edge 20 (az 145)'],['Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 1287m2/62x70m complex vs nomination ~80x68ft (24.4x20.7m,505m2) house; merges funeral-home additions/adjacent mass, needs rematch/split',mismatch='footprint-merged',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
