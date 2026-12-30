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
 {'gersId':'d432e023-160e-4885-8bb3-58a3d14c92ee','version':2,
  'outline':[[-123.460483,44.579666],[-123.460433,44.579759],[-123.460566,44.579795],[-123.46062,44.579695],[-123.460592,44.579688],[-123.460625,44.579626],[-123.460447,44.579578],[-123.460411,44.579646],[-123.460483,44.579666]]},
]
footprints.use(FOOTPRINTS, name='King, Charles, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='90000833'; AZ=129  # independent-review render3 azimuth: principal front elevation (front edge outward ~21deg)
# King, Charles, House, Philomath — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Gothic vernacular 2st T two sections first 16x28ft steep gable drop siding, addition kitchen/bedroom, hip porch east 9x6ft, 4/4 sash; photo modest 2st gable porch
b=B(REF,wall=(0.55, 0.53, 0.48),roof=(0.55, 0.53, 0.48),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=6.0; TOTAL=9.0; FLOORS=2; FRONT=1  # front edge outward azimuth ~21deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.5,depth=2.0,h=min(3.0,EAVE-0.4),cols=3)  # porch per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: held confirmed: oversize footprint vs T-plan sections; azimuth corrected toward east porch elevation
finish(b,EAVE,TOTAL,['Sec7: Gothic vernacular 2st T two sections first 16x28ft steep gable drop siding, addition kitchen/bedroom, hip porch east 9x6ft, 4/4 sash; photo modest 2st gable porch', 'Queue footprint 250m2 height 6.279912948608398 score 66.2 front edge 1 (az 21)'],['Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest 2st); oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest 2st); oversize/merges adjacent mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
