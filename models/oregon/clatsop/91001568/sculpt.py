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
 {'gersId':'b9109f7a-a1f2-4946-8d80-809a95970a35','version':2,
  'outline':[[-123.9306317,45.9892413],[-123.9308399,45.9892693],[-123.9308684,45.9891668],[-123.9306602,45.9891388],[-123.9306317,45.9892413]]},
]
footprints.use(FOOTPRINTS, name='Haller--Black House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='91001568'; AZ=139  # independent-review render3 azimuth: principal front elevation (front edge outward ~11deg)
# Haller--Black House, Seaside — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: c1925 Craftsman/Bungalow 2st rectangular wood shingle walls/roof steep gable deep eaves exposed rafters, prominent shed dormer front, recessed porch 3/4 facade, chimney ridge; photo steep shingle gable dormer
b=B(REF,wall=(0.60, 0.52, 0.44),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=5.8; TOTAL=10.2; FLOORS=2; FRONT=0  # front edge outward azimuth ~11deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.8,depth=2.5,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # broad shed dormer (schematic)  # dormerShed per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 blank rear roof, walls same colour as roof, shed dormer/recessed porch invisible; azimuth corrected to facade, wall shingles lightened, porch deepened
finish(b,EAVE,TOTAL,['Sec7: c1925 Craftsman/Bungalow 2st rectangular wood shingle walls/roof steep gable deep eaves exposed rafters, prominent shed dormer front, recessed porch 3/4 facade, chimney ridge; photo steep shingle gable dormer', 'Queue footprint 191m2 height 3.216280221939087 score 66.2 front edge 0 (az 11)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
