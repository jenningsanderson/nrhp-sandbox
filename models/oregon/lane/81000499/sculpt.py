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
 {'gersId':'752130ff-316a-4d6e-899f-ccf1952f501e','version':1,
  'outline':[[-124.1071095,43.9664618],[-124.1070329,43.9664631],[-124.1070405,43.9667026],[-124.1071172,43.9667013],[-124.1071095,43.9664618]]},
]
footprints.use(FOOTPRINTS, name='Kyle, William, and Sons, Building')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='81000499'; AZ=331  # independent-review render3 azimuth: principal front elevation (front edge outward ~179deg)
# Kyle, William, and Sons, Building, Florence — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1901 mercantile 2st main 90x40ft + 1st shed warehouse 90x20ft west, gable/shed false fronts Italianate bracketed cornice, drop siding, shopfronts recessed entries; photo false front storefront
b=B(REF,wall=(0.76, 0.68, 0.54),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=7.0; TOTAL=9.2; FLOORS=2; FRONT=0  # render2 fix: principal front is short edge, features were on long side  # front edge outward azimuth ~179deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=True,win_h=1.55)
false_front(b,FRONT,EAVE,TOTAL)  # falsefront per Sec7/photo
awning_front(b,FRONT,h=3.2)  # awning per Sec7/photo
# Independent review fix: held confirmed: fragment footprint vs 90x40ft main + 90x20ft warehouse; azimuth corrected to south false-front storefront elevation
finish(b,EAVE,TOTAL,['Sec7: 1901 mercantile 2st main 90x40ft + 1st shed warehouse 90x20ft west, gable/shed false fronts Italianate bracketed cornice, drop siding, shopfronts recessed entries; photo false front storefront', 'Queue footprint 164m2 height None score 68.0 front edge 0 (az 179)'],['Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2 total); only part of building, needs rematch; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2 total); only part of building, needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
