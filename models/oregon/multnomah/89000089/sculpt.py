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
 {'gersId':'e36fd578-f94f-4249-b133-c856b3dcbc82','version':1,
  'outline':[[-122.6367328,45.5169248],[-122.6367322,45.517024],[-122.6369029,45.5170245],[-122.6369036,45.5169253],[-122.6367328,45.5169248]]},
]
footprints.use(FOOTPRINTS, name='Gowanlock, Elizabeth B., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='89000089'; AZ=330  # independent-review render3 azimuth: principal front elevation (front edge outward ~180deg)
# Gowanlock, Elizabeth B., House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Craftsman/Colonial 2.5st ~40x60ft bellcast gable E-W cross gable NW, shed dormer south, shingle walls halftimber stucco gables, recessed south porch round columns pedimented entry, bays; photo gable porch dormer
b=B(REF,wall=(0.42, 0.36, 0.3),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=6.6; TOTAL=10.1; FLOORS=3; FRONT=3  # front edge outward azimuth ~180deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.75,depth=2.0,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # broad shed dormer (schematic)  # dormerShed per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: held confirmed: fragment footprint vs ~40x60ft house; half-timber band floated across shingle wall, removed (half-timber is gable ends only), azimuth to south front
finish(b,EAVE,TOTAL,['Sec7: Craftsman/Colonial 2.5st ~40x60ft bellcast gable E-W cross gable NW, shed dormer south, shingle walls halftimber stucco gables, recessed south porch round columns pedimented entry, bays; photo gable porch dormer', 'Queue footprint 147m2 height 10.1 score 67.2 front edge 3 (az 180)'],['Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting bays/volumes; only core part, needs rematch; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 147m2/11x13.3m fragment vs nomination ~40x60ft (12.2x18.3m,223m2) with projecting bays/volumes; only core part, needs rematch',mismatch='footprint-fragment',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
