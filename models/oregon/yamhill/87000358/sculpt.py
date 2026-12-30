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
 {'gersId':'f3507a48-caec-483c-855c-9609725c22a5','version':2,
  'outline':[[-123.0806029,45.2209373],[-123.0805095,45.2208585],[-123.080388,45.2209307],[-123.0804815,45.2210085],[-123.0806029,45.2209373]]},
]
footprints.use(FOOTPRINTS, name='Gabriel--Filer House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='87000358'; AZ=190  # independent-review render3 azimuth: principal front elevation (front edge outward ~320deg)
# Gabriel--Filer House, Dayton — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1916 Bungalow 1.5st rectangular 38x30ft 3 bays, beveled siding, gable exposed raftertails, gable dormer south cresting, front porch 4 truncated posts enclosed; photo gable dormer porch
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=4.2; TOTAL=7.4; FLOORS=2; FRONT=3  # front edge outward azimuth ~320deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.4,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # dormers per Sec7/photo
# Independent review fix: render2 blank rear roof, gable dormer and enclosed front porch invisible; azimuth corrected to south front facade
finish(b,EAVE,TOTAL,['Sec7: 1916 Bungalow 1.5st rectangular 38x30ft 3 bays, beveled siding, gable exposed raftertails, gable dormer south cresting, front porch 4 truncated posts enclosed; photo gable dormer porch', 'Queue footprint 141m2 height 4.632869243621826 score 66.8 front edge 3 (az 320)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
