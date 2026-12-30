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
 {'gersId':'16710187-62b4-47d6-bb96-f517ca1e1b99','version':2,
  'outline':[[-123.3245136,42.4424818],[-123.3244095,42.4424523],[-123.3243539,42.4425593],[-123.324458,42.4425888],[-123.3245136,42.4424818]]},
]
footprints.use(FOOTPRINTS, name='Cornell, Albert B. and Mary, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='02001279'; AZ=129  # independent-review render3 azimuth: principal front elevation (front edge outward ~21deg)
# Cornell, Albert B. and Mary, House, Grants Pass — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1925 Mission Revival 30x46ft stucco parapets all roofline nearly flat roof, arched stepped front parapet, covered entry porch arched openings stepped parapet, stucco chimney east; photo Mission parapet arched porch
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.55, 0.53, 0.48),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=4.4; TOTAL=5.4; FLOORS=1; FRONT=2  # render2 fix: principal front is short edge, features were on long side  # front edge outward azimuth ~21deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
mission_parapet(b,FRONT,EAVE,TOTAL)  # mission per Sec7/photo
arched_porch(b,FRONT,h=3.3,w_frac=0.38)  # archedporch per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 rear/side, stepped Mission parapet and arched entry porch invisible; azimuth corrected to north front, arched porch widened
finish(b,EAVE,TOTAL,['Sec7: 1925 Mission Revival 30x46ft stucco parapets all roofline nearly flat roof, arched stepped front parapet, covered entry porch arched openings stepped parapet, stucco chimney east; photo Mission parapet arched porch', 'Queue footprint 117m2 height 6.360806465148926 score 66.8 front edge 2 (az 21)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
