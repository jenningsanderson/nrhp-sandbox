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
 {'gersId':'92244992-8254-49a8-9f9c-2751e98a124a','version':1,
  'outline':[[-122.6634066,45.5408416],[-122.6635954,45.5408416],[-122.6635954,45.5405771],[-122.6635954,45.540523],[-122.6634066,45.540523],[-122.6634066,45.5408416]]},
]
footprints.use(FOOTPRINTS, name='Hiberian Hall')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='05000826'; AZ=150  # independent-review render3 azimuth: principal front elevation (front edge outward ~0deg)
# Hiberian Hall, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1914 Hibernian Hall Mission 2st rectangular hollow tile/stucco, distinctive front parapet, auditorium main/ballroom basement; photo Mission parapet arched windows entry
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=9.0; TOTAL=10.6; FLOORS=2; FRONT=0  # render2 fix: principal front is short edge, features were on long side  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.0,arch=True,storefront=False,win_h=1.55)
mission_parapet(b,FRONT,EAVE,TOTAL+0.7)  # mission per Sec7/photo
arch_front(b,FRONT,t=0.5,w=3.2,h0=0.2,h1=5.2)  # arch per Sec7/photo
# Independent review fix: Mission parapet read as low crenellation and front arch was marginal; parapet peak raised, arch enlarged to central portal, azimuth to north front
finish(b,EAVE,TOTAL,['Sec7: 1914 Hibernian Hall Mission 2st rectangular hollow tile/stucco, distinctive front parapet, auditorium main/ballroom basement; photo Mission parapet arched windows entry', 'Queue footprint 522m2 height 9.9 score 67.7 front edge 0 (az 0)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
