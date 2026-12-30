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
 {'gersId':'78738b31-b8ea-4e57-a56a-619e5ac6f65d','version':2,
  'outline':[[-121.1931066,45.6026148],[-121.1932181,45.6024872],[-121.1930756,45.6024262],[-121.192964,45.6025538],[-121.1931066,45.6026148]]},
]
footprints.use(FOOTPRINTS, name='Bennett-Williams House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='86000291'; AZ=119  # independent-review render3 azimuth: principal front elevation (front edge outward ~31deg)
# Bennett-Williams House, The Dalles — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1899 Queen Anne ~2.5st 50ft tall 38x53ft, intersecting gable/hip cedar shingles, NW corner turret open 2nd porch faceted roof finial, veranda north, shiplap/fishscale; aerial/photo massing
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=7.6; TOTAL=13.5; FLOORS=2; FRONT=3  # front edge outward azimuth ~31deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
tower_corner(b,FRONT,side=-1,size=3.4,h=EAVE+2.2,roof_h=3.0,octagon=True)  # tower per Sec7/photo
porch_front(b,FRONT,width_frac=0.95,depth=2.5,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5)  # pediment per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: 3 full window rows overstated 2.5-storey house and NW turret/veranda were marginal; opening rows corrected to 2, porch widened, azimuth to north front
finish(b,EAVE,TOTAL,['Sec7: 1899 Queen Anne ~2.5st 50ft tall 38x53ft, intersecting gable/hip cedar shingles, NW corner turret open 2nd porch faceted roof finial, veranda north, shiplap/fishscale; aerial/photo massing', 'Queue footprint 217m2 height 6.404164791107178 score 69.0 front edge 3 (az 31)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
