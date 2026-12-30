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
 {'gersId':'4960d266-e8e6-479b-98d2-80802d61625a','version':2,
  'outline':[[-122.9671716,44.3929523],[-122.9672707,44.3929547],[-122.9672726,44.3929145],[-122.967286,44.3929148],[-122.9672902,44.3928248],[-122.9671776,44.3928221],[-122.9671716,44.3929523]]},
]
footprints.use(FOOTPRINTS, name='Wigle, Jacob and Maranda K., Farmstead')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='92000131'; AZ=328  # independent-review render3 azimuth: principal front elevation (front edge outward ~182deg)
# Wigle, Jacob and Maranda K., Farmstead, Brownsville — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Queen Anne-Eastlake cross-gable, east 2st stair wing, full-width south porch pedimented sunburst, 6 turned supports, V-rustic siding, patterned shingle gable half-timber; photo porch/cross gable
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.0; TOTAL=9.2; FLOORS=2; FRONT=4  # front edge outward azimuth ~182deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.95,depth=2.0,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5)  # pediment per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
gablet(b,FRONT,t=0.78,w=3.2,h0=EAVE-0.5,h=TOTAL-0.2)  # gablet per Sec7/photo
# Independent review fix: cross-gable/east stair wing missing and porch pediment invisible in render2; added front gablet as cross-gable mass, porch pediment retained, azimuth to south front
finish(b,EAVE,TOTAL,['Sec7: Queen Anne-Eastlake cross-gable, east 2st stair wing, full-width south porch pedimented sunburst, 6 turned supports, V-rustic siding, patterned shingle gable half-timber; photo porch/cross gable', 'Queue footprint 125m2 height 3.68267822265625 score 70.8 front edge 4 (az 182)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
