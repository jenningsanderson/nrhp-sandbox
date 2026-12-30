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
 {'gersId':'8604dfab-afb9-458e-ae1d-20e32a86c3e7','version':1,
  'outline':[[-122.6432978,45.5312512],[-122.6433015,45.5313195],[-122.6433685,45.5313192],[-122.6433684,45.5313058],[-122.6434463,45.5313054],[-122.6434453,45.5312062],[-122.6433764,45.5312065],[-122.6433762,45.5311929],[-122.6433002,45.5311933],[-122.6432978,45.5312512]]},
]
footprints.use(FOOTPRINTS, name='Reed--Wells House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='04000878'; AZ=150  # independent-review render3 azimuth: principal front elevation (front edge outward ~360deg)
# Reed--Wells House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1905 Queen Anne Vernacular, 2st ~30x34ft, clapboard + shingled gable ends, shallow-pitch gable, low sweep over front porch, shallow front bay + west bay; photo front gable/bay/porch
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.4; TOTAL=9.0; FLOORS=2; FRONT=3  # front edge outward azimuth ~360deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.62,depth=2.4,h=min(3.0,EAVE-0.4),cols=2)  # porch per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.30,size=3.4)  # bay per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
gablet(b,FRONT,t=0.5,w=2.6,h0=EAVE-0.5,h=TOTAL-0.2)  # gablet per Sec7/photo
# Independent review fix: front porch was a narrow strip and cut-away front bay read as flat windows; widened offset porch (cols/depth) and enlarged 2-storey front bay, render azimuth to north front
finish(b,EAVE,TOTAL,['Sec7: 1905 Queen Anne Vernacular, 2st ~30x34ft, clapboard + shingled gable ends, shallow-pitch gable, low sweep over front porch, shallow front bay + west bay; photo front gable/bay/porch', 'Queue footprint 143m2 height None score 71.1 front edge 3 (az 360)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
