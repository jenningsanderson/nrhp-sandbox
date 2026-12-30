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
 {'gersId':'c07e48de-3339-472d-a9c6-f8a4512d8a8e','version':2,
  'outline':[[-123.0815192,45.2218347],[-123.0814205,45.2218832],[-123.0815499,45.2220133],[-123.0816483,45.2219658],[-123.0815192,45.2218347]]},
]
footprints.use(FOOTPRINTS, name='Powell, Curtis W., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='87000404'; AZ=95  # independent-review render3 azimuth: principal front elevation (front edge outward ~55deg)
# Powell, Curtis W., House, Dayton — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1917 Bungalow 1st+attic 24x62ft, bellcast gable, shiplap lower stucco half-timber front gable, shed dormer NE, reentrant porch 3 Tuscan columns; photo half-timber gable porch
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=3.8; TOTAL=6.8; FLOORS=1; FRONT=1  # front edge outward azimuth ~55deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.6,depth=2.0,h=min(3.0,EAVE-0.4),cols=3)  # porch per Sec7/photo
halftimber_front(b,FRONT,EAVE*0.52,EAVE-0.15,studs=8)  # halftimber per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # broad shed dormer (schematic)  # dormerShed per Sec7/photo
# Independent review fix: render2 showed side elevation, half-timber front gable and reentrant porch invisible; azimuth corrected to front gable elevation, opening rows corrected to 1 main floor + attic
finish(b,EAVE,TOTAL,['Sec7: 1917 Bungalow 1st+attic 24x62ft, bellcast gable, shiplap lower stucco half-timber front gable, shed dormer NE, reentrant porch 3 Tuscan columns; photo half-timber gable porch', 'Queue footprint 166m2 height 5.915194988250732 score 68.7 front edge 1 (az 55)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
